"""Shortest Remaining Time First (preemptive SJF).

OWNER: ____________   (see TASKS.md)
"""

from __future__ import annotations

from typing import Sequence

from scheduler.models import Process, Timeline


def schedule(processes: Sequence[Process]) -> Timeline:
    """Return the SRTF timeline.

    Rules:
      - At each time step, first add processes whose arrival_time == t to the ready set.
      - Run the ready process with the smallest REMAINING time for one time unit.
      - Preemptive: the choice is re-made every time unit, so a newly arrived
        shorter process takes the CPU immediately.
      - Tie-breaking (same remaining time), in order:
          1. keep the process that is currently running (avoids a needless switch)
          2. earlier arrival_time
          3. smaller pid
      - If nothing is ready, the step is idle (None).

    Tip: keep remaining times in a local dict {pid: remaining}; Process is immutable.

    Example (assignment sample): P1(arr 0, burst 2), P2(arr 1, burst 1) -> [1, 1, 2]
      (at t=1 both have remaining 1, so P1 keeps the CPU by rule 1)

    TODO: implement. Tests are in tests/test_srtf.py.
    """
    raise NotImplementedError("SRTF")
