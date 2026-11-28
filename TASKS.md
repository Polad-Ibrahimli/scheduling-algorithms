# Team guide — start here

Our project: a program that simulates 3 CPU scheduling algorithms
(FCFS, SRTF, Round Robin). The full assignment is in `POS_PROJECT.pdf`.

Each person has **their own files**. You only edit your files, so nobody
breaks anyone else's work.

| Person | Your job | Your files |
|---|---|---|
| **A — Polad** (lead) | Connect everything: read input, write output, run the program | `main.py`, `scheduler/parser.py`, `scheduler/output.py`, `README.md` |
| **B — Dinara** | FCFS algorithm + statistics | `scheduler/algorithms/fcfs.py`, `scheduler/metrics.py` |
| **C — ______** | SRTF algorithm | `scheduler/algorithms/srtf.py` |
| **D — ______** | Round Robin algorithm | `scheduler/algorithms/rr.py` |

Each person also owns the test file with the same name, e.g. `tests/test_fcfs.py`.

---

## 1. Get started (5 minutes)

1. Install Python 3.8 or newer. Check with `python --version`.
2. Clone the repo from GitHub and open the folder.
3. Create your own branch, e.g. `feature/fcfs`. Never work directly on `main`.
4. Run your tests from the project folder:
   ```bash
   python -m unittest tests.test_fcfs -v
   ```
   At the start they fail with `NotImplementedError`. That is normal.
   **Your part is done when all your tests pass.**

---

## 2. The one idea you must understand

Every algorithm gets a list of processes and returns a **timeline**:
a list that says which process ran at each time step. `None` means the CPU was idle.

Example input (`processes.txt`):

```
process_id, arrival_time, running_time
1, 0, 2
2, 1, 1
```

FCFS result:

```
time:      0  1  2
timeline: [1, 1, 2]
```

Process 1 runs at time 0 and 1, then process 2 runs at time 2.

With a gap (process 2 arrives at time 3):

```
timeline: [1, None, None, 2, 2]
```

That is all an algorithm returns. **Algorithms do not print, do not write files,
and do not calculate averages.** Dinara's `metrics.py` calculates the averages
from the timeline, and Polad's `output.py` writes the files.

---

## 3. Rules for everyone

- Only edit your own files. To change a shared file (`scheduler/models.py`,
  `tests/cases.py`), ask the team first.
- Don't change the function names or parameters in the stub files.
  Everyone's code depends on them.
- A `Process` cannot be changed (it is "frozen"). To track remaining time,
  use your own dictionary, e.g. `remaining = {p.pid: p.burst_time for p in processes}`.
- Use only standard Python. No `pip install`.
- When your tests pass, open a Pull Request into `main` and ask one teammate to review.
- **You will be questioned on your part in the presentation.**
  If you use AI, make it explain the code until you can explain it yourself.

---

## 4. Your task and an AI prompt you can copy

Paste the prompt into your AI tool **together with the files it mentions**
(or run it from inside the project folder if your AI tool can read files).

### Person B — FCFS + statistics

**Part 1: `scheduler/metrics.py`** — calculate from a timeline:
- average waiting time
- average turnaround time
- CPU usage (%)

**Part 2: `scheduler/algorithms/fcfs.py`** — First-Come-First-Served:
the process that arrived first runs until it finishes, then the next one.

Done when: `python -m unittest tests.test_metrics tests.test_fcfs -v` all pass.

```text
I am working on a university OS project in Python: a CPU scheduling simulator.
My task is to implement two functions:
  1. compute_metrics() in scheduler/metrics.py
  2. schedule() in scheduler/algorithms/fcfs.py

Read these files first: scheduler/models.py, scheduler/metrics.py,
scheduler/algorithms/__init__.py, scheduler/algorithms/fcfs.py,
tests/cases.py, tests/test_metrics.py, tests/test_fcfs.py.

Rules:
- Follow the rules and formulas written in the docstrings exactly.
- Do not change function names, parameters, or any other file.
- Use only the Python standard library. Keep the code simple and readable,
  with short comments.
- The tests must pass: python -m unittest tests.test_metrics tests.test_fcfs -v

After writing the code, explain it to me step by step, then walk through
the example processes P1(arrival 0, run 2), P2(arrival 1, run 1) by hand,
so I can explain it in a presentation. Then suggest 2 more test cases
and add them to my test files.
```

### Person C — SRTF

**`scheduler/algorithms/srtf.py`** — Shortest Remaining Time First:
at every time step, run the process with the least time left.
A new short process can interrupt (preempt) a longer one.

Done when: `python -m unittest tests.test_srtf -v` all pass.

```text
I am working on a university OS project in Python: a CPU scheduling simulator.
My task is to implement schedule() in scheduler/algorithms/srtf.py
(Shortest Remaining Time First, preemptive).

Read these files first: scheduler/models.py, scheduler/algorithms/__init__.py,
scheduler/algorithms/srtf.py, tests/cases.py, tests/test_srtf.py.

Rules:
- Follow the rules in the docstring exactly, especially the tie-breaking order.
- Simulate one time unit at a time, as the docstring describes.
- Do not change the function name, parameters, or any other file.
- Use only the Python standard library. Keep the code simple and readable,
  with short comments.
- The tests must pass: python -m unittest tests.test_srtf -v

After writing the code, explain it to me step by step, then walk through
the MIXED test case from tests/cases.py by hand, time step by time step,
so I can explain preemption in a presentation. Then suggest 2 more test
cases and add them to tests/test_srtf.py.
```

### Person D — Round Robin

**`scheduler/algorithms/rr.py`** — Round Robin: processes take turns in a queue.
Each one runs for at most `quantum` time steps (default 2), then goes to the
back of the queue if it isn't finished.

Done when: `python -m unittest tests.test_rr -v` all pass.

```text
I am working on a university OS project in Python: a CPU scheduling simulator.
My task is to implement schedule() in scheduler/algorithms/rr.py
(Round Robin with a time quantum).

Read these files first: scheduler/models.py, scheduler/config.py,
scheduler/algorithms/__init__.py, scheduler/algorithms/rr.py,
tests/cases.py, tests/test_rr.py.

Rules:
- Follow the rules in the docstring exactly, especially: processes that arrive
  at the same moment a quantum ends go into the queue BEFORE the preempted process.
- Simulate one time unit at a time, as the docstring describes.
- Do not change the function name, parameters, or any other file.
- Use only the Python standard library (collections.deque is fine). Keep the
  code simple and readable, with short comments.
- The tests must pass: python -m unittest tests.test_rr -v

After writing the code, explain it to me step by step, then walk through
the MIXED test case from tests/cases.py by hand, showing the queue at every
time step, so I can explain it in a presentation. Then suggest 2 more test
cases and add them to tests/test_rr.py.
```

### Person A — Polad

`main.py`, `scheduler/parser.py`, `scheduler/output.py`, and the README (design notes).
Done when: `python -m unittest tests.test_parser tests.test_output -v` pass and
`python main.py` creates the 3 output files.

---

## 5. Final checklist

### Code
- [ ] B: metrics + FCFS tests pass
- [ ] C: SRTF tests pass
- [ ] D: Round Robin tests pass
- [ ] A: parser + output tests pass, `python main.py` creates 3 output files
- [ ] Everyone: added at least 2 extra test cases
- [ ] A: tried 2-3 bigger `processes.txt` inputs and checked the results by hand
- [ ] A: asked the instructor the open questions (README section 7)

### Submission — one zip: `Polad_Dinara_Nilay_Sevda_OS_Project.zip`
- [ ] Source code (`main.py`, `scheduler/`, `tests/`, `processes.txt`)
- [ ] `README.md` — design notes + how to run
- [ ] `WORK_DIVISION.txt` — max 5 sentences
- [ ] Presentation file (in `presentation/`)
- [ ] Unzip into an empty folder and check `python main.py` works

### Presentation (~15 min, December 2026)
- [ ] Each person has slides for their own part (see `presentation/README.md`)
- [ ] Each person can explain their algorithm without reading the slides
- [ ] One full rehearsal with a timer
