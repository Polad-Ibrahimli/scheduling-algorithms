"""Shared data types. Every module codes against these, so change them only as a team."""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional


@dataclass(frozen=True)
class Process:
    """One row of processes.txt. Immutable so no algorithm can corrupt the input
    used by the next algorithm; keep any mutable state (remaining time, etc.)
    in your own local dict/list inside the algorithm."""

    pid: int
    arrival_time: int
    burst_time: int  # "running_time" in processes.txt


# The result of every scheduling algorithm.
# timeline[t] is the pid that ran during time unit t, or None if the CPU was idle.
# Example for the assignment sample under FCFS: [1, 1, 2]
Timeline = List[Optional[int]]


@dataclass(frozen=True)
class Metrics:
    avg_waiting_time: float
    avg_turnaround_time: float
    cpu_usage_percent: float  # 0.0 - 100.0
