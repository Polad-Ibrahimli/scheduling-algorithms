"""Scheduling algorithms.

Contract (all three modules must follow it):
  - Input:  a sequence of Process objects (do NOT mutate them; they are frozen).
  - Output: a Timeline, i.e. a list where index t is the pid that ran during
            time unit t, or None if the CPU was idle.
  - Simulate in discrete time steps starting at t = 0 and stop when every
    process has finished. Do not add trailing idle steps.
  - Do not compute statistics or write files here; metrics.py and output.py do that.
"""
