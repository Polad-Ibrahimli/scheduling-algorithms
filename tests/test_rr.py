import unittest

from scheduler.algorithms import rr
from tests import cases


class RoundRobinTest(unittest.TestCase):
    def test_assignment_sample(self):
        self.assertEqual(rr.schedule(cases.SAMPLE, quantum=2), [1, 1, 2])

    def test_idle_gap(self):
        self.assertEqual(rr.schedule(cases.IDLE_GAP, quantum=2), [1, None, None, 2, 2])

    def test_mixed_quantum_2(self):
        # t2: P3 arrives and is queued BEFORE preempted P1 -> queue [P2, P3, P1]
        self.assertEqual(rr.schedule(cases.MIXED, quantum=2), [1, 1, 2, 2, 3, 1, 1, 2, 1])

    def test_rejects_bad_quantum(self):
        with self.assertRaises(ValueError):
            rr.schedule(cases.SAMPLE, quantum=0)

    # TODO: quantum=1, quantum larger than every burst (should equal FCFS)


if __name__ == "__main__":
    unittest.main()
