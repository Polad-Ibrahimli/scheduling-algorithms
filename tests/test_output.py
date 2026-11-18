import unittest

from scheduler.models import Metrics
from scheduler.output import format_results, output_filename


class OutputTest(unittest.TestCase):
    def test_filename(self):
        self.assertEqual(output_filename("GroupName", "FCRS"), "GroupName_FCRS.txt")

    def test_format_matches_assignment_layout(self):
        text = format_results([1, None, 2], Metrics(0.5, 1.5, 66.666))
        self.assertEqual(
            text,
            "time 0: running process: 1\n"
            "time 1: idle\n"
            "time 2: running process: 2\n"
            "\n"
            "Avarage waiting time: 0.5\n"
            "Avarage turnaround time: 1.5\n"
            "Avarage cpu usage : 66.67 %\n",
        )


if __name__ == "__main__":
    unittest.main()
