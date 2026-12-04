"""Project-wide constants. Change values here, not in individual modules."""

# The assignment names the output files "GroupName_<ALGO>.txt".
# Replace "GroupName" with the team name once it is decided.
GROUP_NAME = "The Div(a)s"

# Input file the program reads from the current working directory.
INPUT_FILE = "processes.txt"

# The assignment does not specify a Round Robin time quantum, so we pick one
# and document it in README.md. Can be overridden with --quantum.
DEFAULT_QUANTUM = 2

# Output file codes exactly as written in the assignment.
# NOTE: the assignment spells First-Come-First-Served as "FCRS" (not "FCFS").
# We keep "FCRS" so the file names match what the instructor expects.
FCFS_CODE = "FCFS"
SRTF_CODE = "SRTF"
RR_CODE = "RR"
