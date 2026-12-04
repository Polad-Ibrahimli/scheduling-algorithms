
from __future__ import annotations
import sys
from scheduler import config
from scheduler.parser import parse_processes
from scheduler.metrics import compute_metrics
from scheduler.output import output_filename, write_results
from scheduler.algorithms import fcfs, srtf, rr

def main() -> int:
    try:
        processes=parse_processes(config.INPUT_FILE)
    except (FileNotFoundError,ValueError) as e:
        print("Error occurred: ",e)

        return 1

    runs = [
        (config.FCFS_CODE, fcfs.schedule(processes)),
        (config.SRTF_CODE, srtf.schedule(processes)),
        (config.RR_CODE,   rr.schedule(processes, config.DEFAULT_QUANTUM)),
    ]

    for code,timeline in runs:
        metrics=compute_metrics(processes,timeline)
        filename=output_filename(config.GROUP_NAME,code)

        write_results(filename,timeline,metrics)
        print(f"Wrote {filename}")

    return 0

if __name__ == "__main__":
    sys.exit(main())
