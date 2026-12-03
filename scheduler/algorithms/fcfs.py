from __future__ import annotations

from typing import Sequence

from scheduler.models import Process,Timeline


def schedule(processes:Sequence[Process])->Timeline:
    
    timeline=[]
    ready_queue=[]
    current_process=None
    remaining_time={}

    time=0
    completed=0

    for process in processes:
        remaining_time[process.pid]=process.burst_time

    while completed<len(processes):

        for process in processes:
            if process.arrival_time==time:
                ready_queue.append(process)

        if current_process is None and ready_queue:
            ready_queue.sort(key=lambda p:(p.arrival_time,p.pid))
            current_process=ready_queue.pop(0)

        if current_process is None:
            timeline.append(None)
        else:
            timeline.append(current_process.pid)
            remaining_time[current_process.pid]-=1

            if remaining_time[current_process.pid]==0:
                completed+=1
                current_process=None

        time+=1

    return timeline
