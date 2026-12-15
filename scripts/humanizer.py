#!/usr/bin/env python3
"""Read-only n8n Humanizer gate. Never print copy, session data or API errors."""

import argparse
import hashlib
import importlib
import json
from pathlib import Path


BINDINGS = ('itemKey', 'site', 'field', 'format', 'contentType', 'registre', 'keywords', 'sourceHash')


class Blocked(ValueError):
    """Safe diagnostic without queue data."""


def require(ok, reason):
    if not ok:
        raise Blocked(reason)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, 'duplicate key')
        result[key] = value
    return result


def digest(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def verify(plan, candidate, rows):
    expected = unique((field['itemKey'], field) for field in plan)
    actual = unique((row['itemKey'], row) for row in rows)
    require(expected and expected.keys() == candidate.keys() == actual.keys(), 'coverage mismatch')
    receipts = []
    for key, field in expected.items():
        row = actual[key]
        require(all(isinstance(field[k], str) and field[k].strip() and field[k] == row[k]
                    for k in BINDINGS), 'field binding mismatch')
        post_id = field.get('postId')
        require((post_id is None or type(post_id) is int) and type(row.get('postId')) is type(post_id)
                and row.get('postId') == post_id, 'record mismatch')
        require(field['format'] in ('texte', 'html', 'faq_json'), 'unsupported format')
        require(row['source'].strip() and digest(row['source']) == field['sourceHash'], 'stale source')
        require(row['status'] in ('validated', 'unchanged') and row['checkMessage'].startswith('ok '),
                'incomplete or failed check')
        require(type(row['id']) is int and row['id'] > 0 and row['runId'].strip()
                and row['sessionId'].strip(), 'missing execution evidence')
        require(json.loads(row['issues_object']) == [], 'unresolved issues')
        text = candidate[key]
        require(text.strip() and text == row['result'], 'unprocessed or edited output')
        if row['status'] == 'unchanged':
            require(text == row['source'], 'unchanged result differs')
        receipts.append(dict(keyHash=digest(key), id=row['id'], runId=row['runId'], status=row['status'],
                             sourceHash=field['sourceHash'], resultHash=digest(text)))
    require(len({r['id'] for r in receipts}) == len(receipts), 'duplicate row')
    return receipts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project')
    parser.add_argument('queue')
    parser.add_argument('plan', type=Path)
    parser.add_argument('candidate', type=Path)
    args = parser.parse_args()
    try:
        plan, candidate = [json.loads(p.read_bytes(), object_pairs_hook=unique)
                           for p in (args.plan, args.candidate)]
        require(isinstance(plan, list) and 1 <= len(plan) <= 100, 'invalid batch')
        filters = [{'columnName': 'itemKey', 'condition': 'eq', 'value': f['itemKey']} for f in plan]
        response = importlib.import_module('n8n_mcp').call('get_data_table_rows', {
            'projectId': args.project, 'dataTableId': args.queue, 'limit': 100,
            'filter': {'type': 'or', 'filters': filters}})
        require(response['count'] == len(response['rows']) == len(plan), 'partial or duplicate rows')
        receipts = verify(plan, candidate, response['rows'])
    except Blocked as error:
        parser.exit(1, f'BLOCKED: {error}\n')
    except Exception as error:
        parser.exit(1, f'BLOCKED: n8n Humanizer evidence failed ({type(error).__name__})\n')
    print(json.dumps(receipts))


if __name__ == '__main__':
    main()
