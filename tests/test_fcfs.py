import unittest

from scheduler.algorithms import fcfs
from tests import cases


class FCFSTest(unittest.TestCase):
    def test_assignment_sample(self):
        self.assertEqual(fcfs.schedule(cases.SAMPLE), [1, 1, 2])

    def test_idle_gap(self):
        self.assertEqual(fcfs.schedule(cases.IDLE_GAP), [1, None, None, 2, 2])

    def test_mixed(self):
        self.assertEqual(fcfs.schedule(cases.MIXED), [1, 1, 1, 1, 1, 2, 2, 2, 3])

    # TODO: same arrival time (tie -> smaller pid), first arrival > 0, single process


if __name__ == "__main__":
    unittest.main()
