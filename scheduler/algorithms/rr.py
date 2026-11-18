"""Round Robin (preemptive, fixed time quantum).

OWNER: ____________   (see TASKS.md)
"""

from __future__ import annotations

from typing import Sequence

from scheduler.config import DEFAULT_QUANTUM
from scheduler.models import Process, Timeline


def schedule(processes: Sequence[Process], quantum: int = DEFAULT_QUANTUM) -> Timeline:
    """Return the Round Robin timeline.

    Rules:
      - Ready queue is FIFO (use collections.deque).
      - At each time step, first enqueue processes whose arrival_time == t
        (ties: smaller pid first).
      - The process at the front runs for up to `quantum` time units.
      - If it finishes, it leaves. If its quantum expires and it still has work,
        it goes to the BACK of the queue. Convention: processes that arrive at
        the same time step the quantum expires are enqueued BEFORE the
        preempted process.
      - If the queue is empty, the step is idle (None).

    Example (assignment sample, quantum=2): P1(arr 0, burst 2), P2(arr 1, burst 1) -> [1, 1, 2]

    TODO: implement. Tests are in tests/test_rr.py.
    """
    if quantum <= 0:
        raise ValueError("quantum must be a positive integer")
    raise NotImplementedError("Round Robin")
