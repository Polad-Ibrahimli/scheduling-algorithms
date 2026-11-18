import unittest

from scheduler.algorithms import srtf
from tests import cases


class SRTFTest(unittest.TestCase):
    def test_assignment_sample(self):
        self.assertEqual(srtf.schedule(cases.SAMPLE), [1, 1, 2])

    def test_idle_gap(self):
        self.assertEqual(srtf.schedule(cases.IDLE_GAP), [1, None, None, 2, 2])

    def test_mixed_preempts_for_shorter_job(self):
        # t1: P2(rem 3) < P1(rem 4) -> preempt; t2: P3(rem 1) shortest
        self.assertEqual(srtf.schedule(cases.MIXED), [1, 2, 3, 2, 2, 1, 1, 1, 1])

    # TODO: tie on remaining time, many processes arriving at once


if __name__ == "__main__":
    unittest.main()
