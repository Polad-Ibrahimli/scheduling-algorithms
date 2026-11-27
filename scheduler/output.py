"""Writes a timeline + metrics to an output file.

Sample from the assignment (GroupName_FCRS.txt):

    time 0: running process: 1
    time 1: running process: 1
    time 2: running process: 2

    Avarage waiting time: 0.5
    Avarage turnaround time: 1.5
    Avarage cpu usage : 100.00 %
"""
from __future__ import annotations

from scheduler.models import Metrics, Timeline

def output_filename(group_name: str, algorithm_code: str) -> str:
    return f"{group_name}_{algorithm_code}.txt"


def format_results(timeline: Timeline, metrics: Metrics) -> str:
    text=""
    for i in range(len(timeline)):
        if not timeline[i]:
            text+=f"time {i}: idle\n"
        else:
            text+=f"time {i}: running process: {timeline[i]}\n"
    
    text+="\n"

    text+=f"Average waiting time: {metrics.avg_waiting_time}\nAverage turnaround time: {metrics.avg_turnaround_time}\nAverage cpu usage: {metrics.cpu_usage_percent:.2f} %\n"

    return text
        
def write_results(path: str, timeline: Timeline, metrics: Metrics) -> None:
    with open(path,"w") as f:
        f.write(format_results(timeline,metrics))
    

