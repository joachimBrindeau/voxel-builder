# wpdev ops appendix

Use [MCP discovery and routing](command-surface.md#wpdev-mcp-vs-cli) for site,
remote, database and backup operations. This appendix describes operational
side effects; the command examples are not an execution sequence.

## Site and connection safety

- Discover the workspace and target through the command surface. Local site keys
  are lowercase/hyphenated; local URLs use `https://<site>.test`. Do not infer a
  remote from a local name or assume a database prefix from either.
- A site’s generated `.mcp.json` can contain credentials. Diagnose connections
  with redacted MCP inventory and the workspace’s `docs/agents/mcp-workflow.md`.
  Keep generated config and credentials out of diagnostics, output, and handoffs.
- `wpdev work <site>` may create a site and generate client config; it is not a
  discovery operation. Link/unlink changes shared-code availability. Destroying
  a site removes its database; treat removal as separate destructive work.

## WP-CLI passthrough

For a separately approved, audited WP-CLI operation, use the site-scoped
`wpdev wp <site> <subcommand>` form from the workspace root. Relative `cd` into
site directories is brittle because shell cwd persists. The passthrough is not
an owner or a generic fallback.

## Database operations

```bash
wpdev db:export <site> [--output file.sql]
wpdev db:import <site> file.sql [--replace-url https://prod.example]
wpdev db:reset <site> --force
wpdev db:encoding <site> [--fix --yes]
wpdev db:hierarchy <site> [--type page] [--audit]
```

Exports handle GTID with `--set-gtid-purged=OFF`. Import/pull paths strip PHP warning noise that can corrupt SQL streams.

## Backup operations

```bash
wpdev backup:create <site>
wpdev backup:remote <remote>
wpdev backup:list [remote-or-site]
wpdev backup:restore <site> backups/<name>/<file>.sql.gz [--replace-url https://prod.example]
wpdev backup:delete <name> <file> --yes
```

Remote backups use SSH + `mysqldump`, not `wp db export`, because some hosts disable PHP `exec()`. Empty backup files are rejected.

## Remote operations

```bash
wpdev remote:add <name> --host=<host> --user=<user> --port=<port> --path=<wp_path> --url=<url>
wpdev remote:sync:pull <name> --db --uploads --local-site=<site>
wpdev remote:sync:push <name> --plugins --themes --mu-plugins --yes
wpdev remote:sync:push <name> --dry-run
```

Push is destructive. It creates a safety backup first, then confirms unless `--force`/`--yes` is passed. Prefer scoped pushes (`--plugins`, `--themes`, `--mu-plugins`) over full DB pushes unless explicitly required.

## Remote deploy and rebuild

Preview the exact push scope and record a usable remote backup and recovery path
before an authorized apply. Verify the push’s reported post-deploy effects:
Elementor CSS, object cache, transients, rewrite rules, LiteSpeed, OPcache, and
Cloudflare where configured. If a required effect is missing, resolve the exact
capability through the command surface rather than layering manual flushes.

For rebuild/purge use [Write + verify](command-surface.md#write--verify). A row
reindex is not [index schema recreation](command-surface.md#cpt-introspection).

## Diagnostics

```bash
wpdev doctor
wpdev debug:on <site>
wpdev debug:tail <site>
wpdev debug:off <site>
wpdev audit <site> [--scope technical|a11y|wordpress|db-content|elementor|density|performance]
wpdev perf <site> [--json]
wpdev quality <plugin> [--tool=phpstan|phpcs|phpmd|insights]
```

Run narrow checks first. For plugin PHP changes, prefer `wpdev quality <plugin> --tool=<tool>`.

**A red gate is not automatically yours.** `--profile=architecture` (and the
`oxlint-architecture` tool the pre-commit hook runs on staged files) enforces
per-file limits — `max-lines` 300, `max-lines-per-function` 50, `complexity` 10
— that many existing files already exceed. Touching such a file makes the gate
report failures you did not cause. Compare the actual findings and counts against
a baseline before classifying them:

```bash
npx oxlint --config .oxlintrc-architecture.json <your changed files>   # after
mkdir -p base-tmp && git show HEAD:<path> > base-tmp/<file>            # per file
npx oxlint --config .oxlintrc-architecture.json base-tmp/              # before
```

Equal counts alone do not prove the same findings. Report which violations already
existed, fix newly introduced findings, and leave the gate red when it fails.

## Remote gotchas

- SSH multiplexing (`ControlMaster=auto`, `ControlPersist=60`) avoids server rate-limit failures on rapid SSH calls.
- Hostinger commonly uses SSH port `65002`; o2switch often requires cPanel SSH IP whitelisting.
- rsync push uses delete semantics; stale remote files disappear.
- File sync excludes `.git`, `node_modules`, `vendor`, `.env*`, logs, tests, lockfiles, and known dev-only plugins.
- URL replacement must handle JSON-escaped Elementor URLs (`https:\/\/...`) after normal `wp search-replace`.
- A database push must prove serialization-safe replacement for HTTPS, HTTP, and the bare local domain. Require a zero-leftover dry run across all tables from the sync owner; an incomplete replacement blocks acceptance.

## PHP output-buffer gotcha

In output-buffer callbacks, never return raw `preg_replace()` output without a fallback. `preg_replace()` returns `null` on regex error; returning null from `ob_start()` can cache an empty page.

```php
$result = preg_replace($pattern, $replacement, $html);
return $result ?? $html;
```

Variable-length lookbehinds such as `(?<!aria-label[^>]*)` are invalid in PHP PCRE.
