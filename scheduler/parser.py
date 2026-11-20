"""Reads processes.txt into a list of Process objects.

OWNER: Polad   (see TASKS.md)
"""

from __future__ import annotations

from typing import List

from scheduler.models import Process


def parse_processes(path: str) -> List[Process]:

    """Read processes.txt and return a list of Process objects. 
       Raises ValueError on bad input."""
    
    processes=[]
    seen_ids=set()
    with open(path) as f:
        first_line=True
        for line_no,line in enumerate(f,start=1):
            if line.strip()=="":
                continue
            if first_line:
                first_line=False
                if not line.strip()[0].isdigit(): #then it is a header file with text,no error just skip it
                    continue
            
            properties=line.strip().split(",")

            if len(properties)!=3:
                raise ValueError(f"Line: {line_no}: Invalid process encountered! Property count not 3...")
            try:
                pid=int(properties[0])
                arrival_time=int(properties[1])
                running_time=int(properties[2])
            except ValueError as e:
                raise ValueError(f"Line: {line_no}: {e}") from e

            if arrival_time<0:
                raise ValueError(f"Line: {line_no}: Invalid arrival time! Arrival time should not be negative...")
            elif running_time<=0:
                raise ValueError(f"Line: {line_no}: Invalid running time! Running time should be positive...")
            if not pid>0:
                raise ValueError(f"Line: {line_no}: Process id should be positive")
            elif pid in seen_ids:
                raise ValueError(f"Line: {line_no}: Duplicate process id encountered...")

            seen_ids.add(pid)
            processes.append(Process(pid,arrival_time,running_time))

    return processes

if __name__=="__main__":
    print(parse_processes("processes.txt"))

