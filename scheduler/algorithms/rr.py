"""Round Robin (preemptive, fixed time quantum)."""

from __future__ import annotations

from collections import deque
from typing import Sequence

from scheduler.config import DEFAULT_QUANTUM
from scheduler.models import Process, Timeline

def schedule(processes: Sequence[Process], quantum: int = DEFAULT_QUANTUM) -> Timeline:
    """Return the Round Robin timeline (one pid or None per time unit)."""
    if quantum <= 0:
        raise ValueError("quantum must be a positive integer")

    remaining = {p.pid: p.burst_time for p in processes}

    by_arrival = sorted(processes, key=lambda p: (p.arrival_time, p.pid))

    queue = deque()   
    timeline = []
    current = None   
    used = 0          
    t = 0

    while any(r > 0 for r in remaining.values()):
        for p in by_arrival:
            if p.arrival_time == t:
                queue.append(p.pid)

        if current is not None and (remaining[current] == 0 or used == quantum):
            if remaining[current] > 0:
                queue.append(current)  
            current = None

        if current is None and queue:
            current = queue.popleft()
            used = 0
        timeline.append(current)
        if current is not None:
            remaining[current] -= 1
            used += 1
        t += 1
    return timeline