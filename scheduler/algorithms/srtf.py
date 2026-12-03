from __future__ import annotations

from typing import Sequence

from scheduler.models import Process, Timeline

def schedule(processes: Sequence[Process]) -> Timeline:
  remaining = {p.pid: p.burst_time for p in processes}
  timeline = []
  current_pid = None
  current_time = 0

  while any(time > 0 for time in remaining.values()):
    ready = [p for p in processes if p.arrival_time <= current_time and remaining[p.pid] > 0]
    if not ready:
        timeline.append(None)
        current_pid = None
        current_time += 1
        continue
    selected = min(ready, key=lambda p: (remaining[p.pid], 0 if p.pid == current_pid else 1,  p.arrival_time, p.pid))
    timeline.append(selected.pid)
    remaining[selected.pid] -= 1
    current_pid = selected.pid
    current_time += 1
  return timeline
