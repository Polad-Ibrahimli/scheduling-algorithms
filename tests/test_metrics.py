import unittest

from scheduler.metrics import compute_metrics
from tests import cases


class MetricsTest(unittest.TestCase):
    def test_assignment_sample(self):
        m = compute_metrics(cases.SAMPLE, [1, 1, 2])
        self.assertAlmostEqual(m.avg_waiting_time, 0.5)
        # P1 finishes at 2 (TAT 2), P2 finishes at 3 (TAT 2) -> 2.0.
        # NOTE: the assignment PDF shows 1.5 here, which does not match
        # waiting + burst. See "Open questions" in README.md.
        self.assertAlmostEqual(m.avg_turnaround_time, 2.0)
        self.assertAlmostEqual(m.cpu_usage_percent, 100.0)

    def test_idle_time_lowers_cpu_usage(self):
        m = compute_metrics(cases.IDLE_GAP, [1, None, None, 2, 2])
        self.assertAlmostEqual(m.avg_waiting_time, 0.0)
        self.assertAlmostEqual(m.avg_turnaround_time, 1.5)
        self.assertAlmostEqual(m.cpu_usage_percent, 60.0)

    def test_mixed_fcfs_timeline(self):
        # completion: P1=5, P2=8, P3=9 -> TAT 5,7,7 ; waiting 0,4,6
        m = compute_metrics(cases.MIXED, [1, 1, 1, 1, 1, 2, 2, 2, 3])
        self.assertAlmostEqual(m.avg_turnaround_time, 19 / 3)
        self.assertAlmostEqual(m.avg_waiting_time, 10 / 3)

    def test_empty(self):
        m = compute_metrics((), [])
        self.assertEqual((m.avg_waiting_time, m.avg_turnaround_time, m.cpu_usage_percent), (0, 0, 0))


if __name__ == "__main__":
    unittest.main()
