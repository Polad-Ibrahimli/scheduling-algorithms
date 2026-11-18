# How we work

## Setup

1. Install Python 3.8+ (`python --version`).
2. Clone the repository and open the folder.
3. Run the tests for your part from the project root, e.g. `python -m unittest tests.test_fcfs -v`.
   Unimplemented parts raise `NotImplementedError` — that is expected at the start.
   `python main.py` will work once `main.py`, the parser and the output writer are done.

No virtual environment or packages are needed.

## Workflow

1. Never commit directly to `main`.
2. Create a branch for your task, e.g. `feature/fcfs`, `feature/srtf`, `feature/rr`, `feature/metrics`.
3. Commit small, working steps with clear messages, e.g. `Implement FCFS ready queue`.
4. Before opening a Pull Request:
   - pull the latest `main` into your branch
   - run `python -m unittest -v`; your tests must pass
   - run `python main.py` and check your output file
5. Open a Pull Request into `main` and ask one teammate to review it.
6. Merge after approval. Delete the branch.

## Rules

- Only edit the files you own (see `TASKS.md`). If you need to change a shared
  file (`models.py`, `tests/cases.py`), tell the team first.
- Algorithms return a `Timeline` and nothing else; no printing, no file writing,
  no statistics inside algorithm files.
- Do not mutate `Process` objects (they are frozen). Keep remaining times in a local dict.
- Do not commit generated output files (`GroupName_*.txt`); `.gitignore` excludes them.
- Use only the Python standard library.
