"""Entry point: python main.py

OWNER: Polad   (see TASKS.md)

What it must do (from the assignment):
  1. Read processes.txt from the current working directory (scheduler.parser).
  2. Run each algorithm: scheduler.algorithms.fcfs / srtf / rr.
     Each returns a Timeline (see scheduler/models.py).
  3. Compute statistics for each timeline (scheduler.metrics.compute_metrics).
  4. Write one output file per algorithm (scheduler.output), named with
     config.GROUP_NAME and config.FCFS_CODE / SRTF_CODE / RR_CODE.
"""

from __future__ import annotations

import sys


def main() -> int:
    # TODO: implement.
    raise NotImplementedError("main")


if __name__ == "__main__":
    sys.exit(main())
