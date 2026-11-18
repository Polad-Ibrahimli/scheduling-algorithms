"""Writes a timeline + metrics to an output file.

OWNER: Polad   (see TASKS.md)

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
    """Return the output file name, e.g. "GroupName_FCRS.txt".

    TODO: implement. Tests are in tests/test_output.py.
    """
    raise NotImplementedError("output_filename")


def format_results(timeline: Timeline, metrics: Metrics) -> str:
    """Return the full text of one output file (timeline lines + statistics).

    TODO: implement. Tests are in tests/test_output.py.
    """
    raise NotImplementedError("format_results")


def write_results(path: str, timeline: Timeline, metrics: Metrics) -> None:
    """Write format_results(...) to the file at `path`.

    TODO: implement.
    """
    raise NotImplementedError("write_results")
