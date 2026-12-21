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
