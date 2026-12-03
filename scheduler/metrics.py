from __future__ import annotations

from typing import Sequence

from scheduler.models import Metrics,Process,Timeline


def compute_metrics(processes:Sequence[Process],timeline:Timeline)->Metrics:
    
    if not processes or not timeline:
        return Metrics(0.0,0.0,0.0)

    completion_times={}

    for t,pid in enumerate(timeline):
        if pid is not None:
            completion_times[pid]=t+1

    total_waiting_time=0
    total_turnaround_time=0
    for process in processes:
        completion_time=completion_times[process.pid]

        turnaround_time=completion_time-process.arrival_time
        waiting_time=turnaround_time-process.burst_time

        total_turnaround_time+=turnaround_time
        total_waiting_time+=waiting_time

    avg_waiting_time=total_waiting_time/len(processes)
    avg_turnaround_time=total_turnaround_time/len(processes)

    busy_time=sum(1 for pid in timeline if pid is not None)
    cpu_usage=busy_time/len(timeline)*100

    return Metrics(
        avg_waiting_time,
        avg_turnaround_time,
        cpu_usage
    )

