# CPU Scheduling Simulator

Principles of Operating Systems, Fall 2026, BHOS University
Instructor: Mr. Ramil Valiyev
Team **The Div(a)s**: Polad, Dinara, Nilay, Sevda

## 1. What it does

The program simulates how one CPU is shared between several processes. It reads a list of
processes from `processes.txt`, runs three scheduling algorithms on the same input, and writes
one report per algorithm:

| Algorithm | Type | Rule |
|---|---|---|
| FCFS (First-Come, First-Served) | non-preemptive | the process that arrived first runs until it finishes |
| SRTF (Shortest Remaining Time First) | preemptive | at every time unit, the ready process with the least time left runs |
| RR (Round Robin) | preemptive | each process runs for at most one time quantum (2 units), then goes to the back of the queue |

Each report shows which process was on the CPU at every time unit, the average waiting time,
the average turnaround time and the CPU usage.

## 2. How to run

Requirements: Python 3.8 or newer. No external libraries are needed.

Run the commands from the project folder (the folder that contains `main.py`):

```
python main.py
```

The program reads `processes.txt` from the current folder and writes three files:

```
The Div(a)s_FCFS.txt
The Div(a)s_SRTF.txt
The Div(a)s_RR.txt
```

If the input file is missing or invalid, the program prints the error and exits with code 1.

Run the tests:

```
python -m unittest
```

The `-m` flag runs `unittest` as a module from the project folder, so the imports
`from scheduler...` work in every test file.

## 3. Input format

`processes.txt` is a comma-separated text file with one process per line. The file in this
repository is the sample from the assignment:

```
process_id, arrival_time, running_time
1, 0, 2
2, 1, 1
```

The program works with any number of processes in this format.

- The first line is a header. It is skipped if it does not start with a digit, so a file
  without a header also works.
- Empty lines are ignored. Spaces around the numbers are allowed.
- Every line must have exactly 3 integer values.
- `process_id` must be positive and unique, `arrival_time` must be 0 or more, and
  `running_time` must be at least 1.

Any other input stops the program with an error message that names the line number,
for example `Line: 3: Duplicate process id encountered...`.

## 4. Output format

One file per algorithm, named `<GroupName>_<ALGORITHM>.txt`. One line per time unit, then the
three statistics. For the sample `processes.txt`, `The Div(a)s_FCFS.txt` contains:

```
time 0: running process: 1
time 1: running process: 1
time 2: running process: 2

Average waiting time: 0.5
Average turnaround time: 2.0
Average cpu usage: 100.00 %
```

On this small sample all three algorithms produce the same timeline. With SRTF, at time 1
both processes have 1 unit left, so the running process P1 keeps the CPU (see the tie-breaking
rules below). With Round Robin, P1 finishes within its first quantum of 2.

- `time t: idle` is written when no process is ready at time unit `t`.
- Average waiting and turnaround times are rounded to 2 decimal places.
- CPU usage is always written with 2 decimal places.

## 5. Project structure

```
main.py                    entry point: parse, run the 3 algorithms, write the 3 reports
processes.txt              sample input from the assignment
scheduler/
    config.py              group name, input file name, RR quantum, algorithm codes
    models.py              shared data types: Process, Timeline, Metrics
    parser.py              reads and validates processes.txt
    metrics.py             computes the three statistics from a timeline
    output.py              builds the file name and writes a report
    algorithms/
        fcfs.py            First-Come, First-Served
        srtf.py            Shortest Remaining Time First
        rr.py              Round Robin
tests/                     unit tests for every module (cases.py holds shared examples)
presentation/              presentation slides
```

## 6. Design

### Data types (`scheduler/models.py`)

- **`Process(pid, arrival_time, burst_time)`**: one line of `processes.txt`. `burst_time` is the
  `running_time` column. The class is frozen (immutable), so no algorithm can change the
  input that the next algorithm uses. Each algorithm keeps its own counters, such as the
  remaining time, in a local dictionary.
- **`Timeline`**: a list where `timeline[t]` is the id of the process that ran during time unit `t`,
  or `None` if the CPU was idle. For example, `[1, 1, 2, None, 3]` means P1 ran from 0 to 2,
  P2 from 2 to 3, the CPU was idle from 3 to 4, and P3 ran from 4 to 5.
- **`Metrics(avg_waiting_time, avg_turnaround_time, cpu_usage_percent)`**: the three statistics.

### Time-step simulation

Time is simulated one unit at a time. Each unit is one step of a loop: the algorithm decides
which process runs during that unit, adds its id (or `None`) to the timeline and decreases that
process's remaining time by 1. The loop stops when every process has finished.

Every algorithm takes the same list of processes and returns only a timeline.
Because of this one shared format, `metrics.py` and `output.py` are written once and work
for all three algorithms. This also let three team members write the three algorithms at
the same time without depending on each other.

### Algorithms and tie-breaking rules

**FCFS** (`fcfs.py`)
- When the CPU is free, the ready process with the earliest arrival time starts.
- It runs until it is finished, without interruption.
- Tie: same arrival time, the smaller process id goes first.

**SRTF** (`srtf.py`)
- At every time unit, among the processes that have arrived and are not finished, the one
  with the smallest remaining time runs. A newly arrived shorter process takes the CPU
  immediately (preemption).
- Ties are broken in this order:
  1. smaller remaining time
  2. the process that is already running keeps the CPU (avoids unnecessary switches)
  3. earlier arrival time
  4. smaller process id

**Round Robin** (`rr.py`)
- Time quantum = 2 (set in `config.DEFAULT_QUANTUM`). The assignment does not give a value,
  so we chose 2.
- Ready processes wait in a FIFO queue. The process at the front runs for at most 2 units.
  If it is not finished, it goes to the back of the queue.
- If a new process arrives at the same moment a turn ends, **the new process joins the queue
  first** and the process that was just stopped goes behind it.
- If only one process is left, it simply continues.
- Processes that arrive at the same time join the queue in order of process id.

### Statistics (`metrics.py`)

For each process:

```
completion time = last time unit it ran + 1
turnaround time = completion time - arrival time
waiting time    = turnaround time - running time
```

The `+ 1` is needed because time unit `t` covers the interval from `t` to `t + 1`: a process
that runs during unit 11 is finished at time 12.

The averages are taken over all processes. CPU usage is:

```
CPU usage = (time units that are not idle) / (total time units) * 100
```

### Example used in our presentation

The assignment's sample is too small to show any difference between the algorithms, so our
presentation uses a larger example with 4 processes:

```
process_id, arrival_time, running_time
1, 0, 8
2, 1, 4
3, 2, 2
4, 3, 1
```

To try it, put these lines in `processes.txt` and run `python main.py`. The results:

| Algorithm | Timeline | Avg waiting | Avg turnaround | CPU usage |
|---|---|---|---|---|
| FCFS | `1 1 1 1 1 1 1 1 2 2 2 2 3 3 4` | 7.00 | 10.75 | 100 % |
| SRTF | `1 2 3 3 4 2 2 2 1 1 1 1 1 1 1` | 2.75 | 6.50 | 100 % |
| RR (q = 2) | `1 1 2 2 3 3 1 1 4 2 2 1 1 1 1` | 5.00 | 8.75 | 100 % |

SRTF gives the lowest averages because short jobs finish first, but the long job P1 waits the
longest. FCFS is the worst here because P1 blocks everyone behind it. Round Robin is in the
middle and the fairest: every process gets the CPU regularly, at the cost of more context
switches.

## 7. Open questions for the instructor

- **Sample turnaround time.** For the sample input (P1 arrives at 0 and runs 2, P2 arrives at 1
  and runs 1), our formulas give average waiting time 0.5 and average turnaround time 2.0.
  The assignment's sample shows 1.5. Since turnaround = waiting + running time, a waiting
  time of 0.5 and an average running time of 1.5 cannot give 1.5, so we kept the standard
  formulas.
- **File name code.** The assignment writes the FCFS file name as `GroupName_FCRS.txt`.
  We treated this as a typo and use `FCFS`. It can be changed in `config.FCFS_CODE`.
- **Round Robin quantum.** Not specified in the assignment; we use 2.

## 8. Work division

| Member | Part |
|---|---|
| Polad | project structure, parser, output writer, `main.py`, design notes (this README) |
| Dinara | FCFS algorithm, statistics (`metrics.py`) |
| Nilay | SRTF algorithm |
| Sevda | Round Robin algorithm |

Each member presents their own section of the presentation.
