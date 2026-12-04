
from __future__ import annotations
from dataclasses import dataclass
from typing import List, Optional


@dataclass(frozen=True)
class Process:
    pid: int
    arrival_time: int
    burst_time: int  # running_time

Timeline = List[Optional[int]]

@dataclass(frozen=True)
class Metrics:
    avg_waiting_time: float
    avg_turnaround_time: float
    cpu_usage_percent: float  # 0.0 - 100.0
