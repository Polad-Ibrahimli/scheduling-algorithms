import os
import tempfile
import unittest

from scheduler.models import Process
from scheduler.parser import parse_processes


class ParserTest(unittest.TestCase):
    def _write(self, text: str) -> str:
        fd, path = tempfile.mkstemp(suffix=".txt")
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
        self.addCleanup(os.remove, path)
        return path

    def test_assignment_sample(self):
        path = self._write("process_id, arrival_time, running_time\n1, 0, 2\n2, 1, 1\n")
        self.assertEqual(parse_processes(path), [Process(1, 0, 2), Process(2, 1, 1)])

    def test_without_header_and_with_blank_lines(self):
        path = self._write("\n1,0,2\n\n2 , 1 , 1\n")
        self.assertEqual(parse_processes(path), [Process(1, 0, 2), Process(2, 1, 1)])

    def test_rejects_bad_rows(self):
        for bad in ("1, 0\n", "1, x, 2\n", "1, 0, 0\n", "1, -1, 2\n", "1, 0, 2\n1, 1, 1\n"):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    parse_processes(self._write(bad))


if __name__ == "__main__":
    unittest.main()
