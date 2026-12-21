import copy
import unittest
from scripts import reproduce as r


class Snapshot(unittest.TestCase):
    def setUp(self):
        self.rows = r.load()

    def bad(self, row=0, **changes):
        sample = copy.deepcopy(self.rows)
        sample[row].update(changes)
        with self.assertRaises(ValueError):
            r.report(sample)

    def test_summary(self):
        m = r.report(self.rows)
        self.assertEqual((m['mtp'], m['dflash'], m['empty_pairs']), (151.75, 146.0, 11))
        self.assertEqual((m['first'], m['changed'], m['saved_pct']), (3.375, 1.208, 64.2))

    def test_missing_pair(self):
        with self.assertRaises(ValueError):
            r.report(self.rows[1:])

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            r.report(self.rows + self.rows[:1])

    def test_warmup(self):
        self.bad(case_id='warm')

    def test_unknown_not_zero(self):
        self.bad(cached_tokens='0')

    def test_empty_cap_not_success(self):
        self.bad(finish='stop')

    def test_bad_clock(self):
        self.bad(first_s='100')

    def test_bad_sample(self):
        self.bad(output_tokens='-1')

    def test_nonfinite(self):
        self.bad(wall_s='nan')

    def test_missing_follow_cache(self):
        i = next(i for i, v in enumerate(self.rows) if v['condition'] == 'changed')
        self.bad(i, cached_tokens='')

    def test_latency_groups(self):
        m = r.report(self.rows)
        self.assertEqual(m['latency_ms']['short']['first'], 173.02)
        self.assertEqual(m['latency_ms']['prefix']['again'], 73.48)
        self.assertEqual(m['latency_ms']['prefix']['reduction_pct'], 94.1)
        self.assertEqual(m['korean_s']['again'], [0.06354, 0.880815, 1.79944])
        self.assertEqual(m['dflash_faster'], 7)
        self.assertEqual(m['editing_median_s'], 2.273)

    def test_missing_visible_prose(self):
        i = next(i for i, x in enumerate(self.rows)
                 if x['case_id'] == 'korean0' and x['condition'] == 'again')
        self.bad(i, visible_s='')

    def test_mislabelled_input(self):
        i = next(i for i, x in enumerate(self.rows) if x['case_id'] == 'short0' and x['condition'] == 'first')
        self.bad(i, input_tokens='100')

    def test_chart_values_follow_rows(self):
        m = r.report(self.rows)
        self.assertEqual(m, r.report(self.rows[::-1]))
        self.assertIn('0.8808', r.chart(m, 'visible-text', 'ko'))
        self.assertIn('94.1%', r.chart(m, 'first-token', 'en'))
        for x in self.rows:
            if x['case_id'] == 'prefix0' and x['condition'] == 'first':
                x['first_s'] = '1.20000'
        self.assertNotEqual(r.chart(m, 'first-token', 'ko'),
                            r.chart(r.report(self.rows), 'first-token', 'ko'))
