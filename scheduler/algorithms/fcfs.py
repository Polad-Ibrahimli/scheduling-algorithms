"""First-Come-First-Served (non-preemptive).

OWNER: ____________   (see TASKS.md)
"""

from __future__ import annotations

from typing import Sequence

from scheduler.models import Process, Timeline


def schedule(processes: Sequence[Process]) -> Timeline:
    """Return the FCFS timeline.

    Rules:
      - At each time step, first add processes whose arrival_time == t to the ready queue.
      - If the CPU is free, pick the process that arrived earliest.
        Tie (same arrival time): smaller pid first.
      - Non-preemptive: once a process starts, it runs until it finishes.
      - If nothing is ready, the step is idle (None).

    Example (assignment sample): P1(arr 0, burst 2), P2(arr 1, burst 1) -> [1, 1, 2]

    TODO: implement. Tests are in tests/test_fcfs.py.
    """
    raise NotImplementedError("FCFS")
