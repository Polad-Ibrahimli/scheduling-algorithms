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
    
    timeline = []
    ready_queue = []
    current_process = None
    remaining_time = {}

    time = 0
    completed = 0

    for process in processes:
        remaining_time[process.pid] = process.burst_time

    while completed < len(processes):

        for process in processes:
            if process.arrival_time == time:
                ready_queue.append(process)

        if current_process is None and ready_queue:
            ready_queue.sort(key=lambda p: (p.arrival_time, p.pid))
            current_process = ready_queue.pop(0)

        if current_process is None:
            timeline.append(None)
        else:
            timeline.append(current_process.pid)
            remaining_time[current_process.pid] -= 1

            if remaining_time[current_process.pid] == 0:
                completed += 1
                current_process = None

        time += 1

    return timeline
