#!/usr/bin/env python3
"""Offline regression tests for the mandatory n8n field check."""

import hashlib
import unittest

from humanizer import verify


class HumanizerTest(unittest.TestCase):
    def setUp(self):
        self.key = 'pilot:planned:cta'
        self.source = 'Voir les tarifs'
        self.plan = dict(itemKey=self.key, site='example', field='cta', format='texte',
                         contentType='page', registre='fr', keywords='[]',
                         sourceHash=hashlib.sha256(self.source.encode()).hexdigest())
        self.row = dict(self.plan, id=1, runId='42', sessionId='session', status='validated',
                        source=self.source, result='Consulter les tarifs', issues_object='[]',
                        checkMessage='ok 3->3 words')

    def check(self, rows, text='Consulter les tarifs'):
        return verify([self.plan], {self.key: text}, rows)

    def test_short_fields(self):
        self.check([self.row])
        self.check([dict(self.row, status='unchanged', result=self.source)], self.source)

    def test_missing_duplicate_or_edited(self):
        for rows in ([], [self.row, self.row], [dict(self.row, itemKey='other')]):
            with self.assertRaises(ValueError):
                self.check(rows)
        with self.assertRaises(ValueError):
            self.check([self.row], self.source)
        with self.assertRaises(ValueError):
            verify([], {}, [])

    def test_whole_batch(self):
        other = dict(self.plan, itemKey='pilot:planned:alt', field='alt')
        rows = [self.row, dict(self.row, **other)]
        texts = {row['itemKey']: row['result'] for row in rows}
        with self.assertRaises(ValueError):
            verify([self.plan, other], texts, rows)
        rows[1]['id'] = 2
        self.assertEqual(len(verify([self.plan, other], texts, rows[::-1])), 2)
        del texts[other['itemKey']]
        with self.assertRaises(ValueError):
            verify([self.plan, other], texts, rows)

    def test_bad_receipts(self):
        cases: list[tuple[str, object]] = [('status', s) for s in ('pending', 'processing', 'review', 'error', 'superseded', 'unchanged')]
        cases += [('source', 'edited'), ('sourceHash', '0'*64), ('field', 'title'), ('site', 'other'),
                  ('format', 'html'), ('issues_object', '["verify"]'), ('runId', ''), ('sessionId', ''),
                  ('checkMessage', 'failed'), ('id', True)]
        for field, value in cases:
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                self.check([dict(self.row, **{field: value})])


if __name__ == '__main__':
    unittest.main()
