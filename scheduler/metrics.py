"""Statistics shared by all three algorithms.

Because every algorithm returns the same kind of Timeline, the metrics are
computed ONCE here, from the timeline alone. Algorithm authors do not need to
compute any statistics themselves.

OWNER: ____________   (see TASKS.md)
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
    raise NotImplementedError("compute_metrics")
