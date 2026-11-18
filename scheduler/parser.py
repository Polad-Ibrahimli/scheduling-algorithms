"""Reads processes.txt into a list of Process objects.

OWNER: Polad   (see TASKS.md)
"""

from __future__ import annotations

from typing import List

from scheduler.models import Process


def parse_processes(path: str) -> List[Process]:
    """Read the input file and return one Process per data row.

    Input format from the assignment:

        process_id, arrival_time, running_time
        1, 0, 2
        2, 1, 1

    TODO: implement. Tests are in tests/test_parser.py.
    """
    raise NotImplementedError("parse_processes")
