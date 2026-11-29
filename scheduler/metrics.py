"""Statistics shared by all three algorithms.

Because every algorithm returns the same kind of Timeline, the metrics are
computed ONCE here, from the timeline alone. Algorithm authors do not need to
compute any statistics themselves.

OWNER: Dinara   (see TASKS.md)
"""

from __future__ import annotations

from typing import Sequence

from scheduler.models import Metrics, Process, Timeline


def compute_metrics(processes: Sequence[Process], timeline: Timeline) -> Metrics:
    """Compute average waiting time, average turnaround time and CPU usage.

    Definitions (agreed by the team, documented in README.md):
      completion_time(p) = (last t where timeline[t] == p.pid) + 1
      turnaround(p)      = completion_time(p) - p.arrival_time
      waiting(p)         = turnaround(p) - p.burst_time
      cpu_usage          = (number of non-idle time units) / len(timeline) * 100

    Edge cases to handle:
      - empty process list / empty timeline  -> return all zeros
      - idle units before the first arrival count toward len(timeline)

    TODO: implement. Tests are in tests/test_metrics.py.
    """
    
    if not processes or not timeline:
        return Metrics(0.0, 0.0, 0.0)

    completion_times = {}

    for t, pid in enumerate(timeline):
        if pid is not None:
            completion_times[pid] = t + 1

    total_waiting_time = 0
    total_turnaround_time = 0

    for process in processes:
        completion_time = completion_times[process.pid]

        turnaround_time = completion_time - process.arrival_time
        waiting_time = turnaround_time - process.burst_time

        total_turnaround_time += turnaround_time
        total_waiting_time += waiting_time

    avg_waiting_time = total_waiting_time / len(processes)
    avg_turnaround_time = total_turnaround_time / len(processes)

    busy_time = sum(1 for pid in timeline if pid is not None)
    cpu_usage = busy_time / len(timeline) * 100

    return Metrics(
        avg_waiting_time,
        avg_turnaround_time,
        cpu_usage
    )

