"""Shared input sets used by several test files. Add new cases here."""

from scheduler.models import Process

# Sample from the assignment PDF.
SAMPLE = (
    Process(1, 0, 2),
    Process(2, 1, 1),
)

# CPU is idle between processes (t = 1, 2).
IDLE_GAP = (
    Process(1, 0, 1),
    Process(2, 3, 2),
)

# Gives a different timeline for each algorithm - good for catching bugs.
MIXED = (
    Process(1, 0, 5),
    Process(2, 1, 3),
    Process(3, 2, 1),
)
