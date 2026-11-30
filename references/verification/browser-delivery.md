# Browser delivery verification: edge, styles and uploads

Use when a deployed page is stale or public assets are missing or expired. Keep delivery evidence separate from the [browser protocol](browser.md) and its render verdict.

## Verify against the origin and the edge separately

A site behind a CDN has two answers for every URL, and they disagree for as long
as the edge TTL allows. Origin-side purges — LiteSpeed, object cache, transients,
OPcache, Elementor CSS — do not evict the CDN. `wpdev purge <site> --remote` now
includes a `cloudflare-edge` step, but it no-ops silently when the site has no
zone id or API token, so confirm the label appears in the purge output rather
than assuming the edge was dropped.

When a page still shows content you know you fixed, separate the two before
diagnosing anything else: refetch with a unique query string (`?cb=$RANDOM`) to
read the origin, and compare against the plain URL. Matching results mean the
defect is real; differing results mean you are looking at a stale edge, and
`age:` plus `cf-cache-status:` on the plain response will confirm it. Fixing
data and re-verifying through a cached edge produces a false failure that can
send you rewriting correct code.

## Generated stylesheet verification

After cache purge/rebuild, extract every same-site `/wp-content/litespeed/css/*.css` URL
from the rendered HTML and fetch each with a bounded timeout. Require HTTP 200 and a
non-empty body. Use per-URL timeouts and print one final failure table; do not let a warm
loop spin indefinitely. A missing generated stylesheet makes visual evidence unreliable
even when Elementor schema lint passes.

If a later re-fetch of a previously captured optimizer asset returns 404, retain its
capture time and response separately, then reopen the canonical page and extract its
currently referenced assets. Check those URLs and repeat the affected browser workflow
before classifying a current defect: a content-addressed cache URL can expire after the
original capture. Fresh success does not erase the historical failure or explain its
cause; distinguish an expired reference from a missing asset still referenced publicly.

## Upload parity verification

**Derive the media set from the database, not from rendered pages.** Rendered HTML only
proves the images one page happened to reference; it cannot show what a deploy omitted.
The authoritative set is the attachment closure: every `_wp_attached_file` value plus every
`sizes[*].file` derivative inside `_wp_attachment_metadata`, resolved against the metadata
`file` directory. Compare that closure against a `find`-based manifest of the deploy source
and of production. Any closure entry missing from production is a blocking defect, however
green the pages look.

**The deploy source is the tree the local web server writes to, which is usually not the
git worktree.** When a site runs on a materialized runtime, the web server mounts only that
runtime, so every upload WordPress creates over HTTP lands there while the worktree keeps
only files committed or written by CLI tooling. Neither tree is a superset. Prove which one
serves before trusting it: fetch a file over local HTTP and compare its hash against the
same relative path in each candidate tree, or inspect the server's mount/document root.
Never infer the served root from a vhost config file inside the worktree — a materialized
runtime has its own copy of that config, and the worktree copy is inert.

Converge the trees before deploying: back up the files unique to each, copy them into the
tree that serves, then re-derive the closure and require zero missing entries. Where the
same relative path holds different bytes in each tree, resolve by ownership — query which
attachment ID the live post actually references (`_thumbnail_id`, post content, Voxel
fields) and keep that file; the other is an orphan from a superseded import.

After sync, re-inventory production and require: zero closure entries missing, and zero
size mismatches against the served tree. Then verify over HTTPS. Note that a `HEAD` request
is not a substitute for `GET` — some CDN-injected assets (for example Cloudflare's
`/cdn-cgi/scripts/.../email-decode.min.js`) reject `HEAD` with a 404 while serving `GET`
normally, so confirm any static-asset 404 with a `GET` and a `Referer` header before
treating it as a defect.

In the browser, scroll lazy-loaded images into view and wait before testing them. Require
`img.complete === true && img.naturalWidth > 0`; visible alt text with `naturalWidth === 0`
is a broken-image failure even when the page itself returns HTTP 200 and has no console error.
