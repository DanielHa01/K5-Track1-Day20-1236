"""Run: python3 -m unittest discover -s work/dashboard -p 'test_*.py'."""
import unittest

import build_dashboard as dashboard


class MetricRulesTest(unittest.TestCase):
    def test_replayed_and_clipped_segments_count_once(self):
        self.assertEqual(dashboard.coverage([(0, 40), (20, 65), (65, 90), (85, 110)], 100), 100)
        self.assertEqual(dashboard.coverage([(-5, 10), (90, 120)], 100), 20)
        self.assertEqual(dashboard.coverage([(0, 20), (80, 100)], 100), 40)
        self.assertEqual(dashboard.coverage([], 100), 0)
        self.assertIsNone(dashboard.coverage([(0, 20)], None))

    def test_completion_does_not_follow_ended_or_seek_position(self):
        self.assertFalse(dashboard.is_complete([(95, 100)], 100))
        self.assertTrue(dashboard.is_complete([(0, 40), (40, 80)], 100))
        self.assertFalse(dashboard.is_complete([(0, 100)], None))

    def test_return_window_excludes_same_day_and_censored_cohorts(self):
        from datetime import date
        days = {'a': {date(2026, 11, 17), date(2026, 11, 24)},
                'b': {date(2026, 11, 18), date(2026, 11, 25)},
                'c': {date(2026, 11, 17), date(2026, 11, 18)}}
        self.assertEqual(dashboard.retention(days, date(2026, 11, 30)), (1, 2))


if __name__ == '__main__':
    unittest.main()
