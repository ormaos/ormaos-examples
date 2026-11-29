# overhead: what recording adds to the time of a run

The run of 2026-11-28, at commit `0881a3d` of ormaos-python. N = 20 runs of each row, after 1 discarded; the rows take turns. Written by `bench/run.py`. Each row is the whole command, from start to exit, in milliseconds of wall-clock time: for `ormaos run` that includes starting the CLI, running the program, and reading the recording to print the summary.

Ormaos records and shows what happened inside your Python execution — the runtime context for your agent and for you.

- **x31.76**: CPU-bound workload, the default capability set, median 2711.0 ms
- **x7.57**: I/O workload, the default capability set, median 274.9 ms

## Results

**Time of a recorded run, as a multiple of the same run without Ormaos.** The median wall time of each capability set divided by the median without Ormaos, per workload, on a log scale. context only: CPU-bound x1.68 (143.4 ms), I/O x2.62 (95.2 ms); calls and exceptions: CPU-bound x30.15 (2573.7 ms), I/O x4.10 (149.1 ms); calls, exceptions and path: CPU-bound x32.44 (2768.6 ms), I/O x4.19 (152.2 ms); calls, exceptions and io (the default): CPU-bound x31.76 (2711.0 ms), I/O x7.57 (274.9 ms).

| Capability set | CPU-bound | I/O |
|---|---:|---:|
| context only | x1.68 | x2.62 |
| calls and exceptions | x30.15 | x4.10 |
| calls, exceptions and path | x32.44 | x4.19 |
| calls, exceptions and io (the default) | x31.76 | x7.57 |

### CPU-bound workload

`bench/workloads/cpu_bound.py`: 150,000 calls of small pure-Python functions, no I/O.

| Capability set | Command | Median (ms) | p25-p75 (ms) | Min-max (ms) | Added to the median | Recorded in one run |
|---|---|---|---|---|---|---|
| without Ormaos | `python` | 85.4 | 84.2-86.5 | 83.3-116.2 |  | nothing |
| context only | `ormaos run -- env -u ORMAOS_DIR python` | 143.4 | 142.5-144.6 | 140.9-157.0 | 58.0 (x1.68) | the context of the command |
| calls and exceptions | `ormaos run --no-io -- python` | 2573.7 | 2562.3-2591.7 | 2548.9-2648.2 | 2488.3 (x30.15) | 150,002 calls, 0 exceptions, 0 io events |
| calls, exceptions and path | `ormaos run --no-io --path cpu_bound.py:score -- python` | 2768.6 | 2747.1-2784.3 | 2733.5-2804.3 | 2683.2 (x32.44) | 150,002 calls, 0 exceptions, 150,000 lines, 0 io events |
| calls, exceptions and io (the default) | `ormaos run -- python` | 2711.0 | 2691.9-2723.9 | 2637.4-2774.3 | 2625.6 (x31.76) | 150,002 calls, 0 exceptions, 0 io events |

Listed as not collected in these recordings:

- context only: everything inside Python: no Python process reported: the command started no Python, or a Python without ormaos installed in its environment

### I/O workload

`bench/workloads/io_bound.py`: a SQLite file (2,000 inserts in 20 transactions, 200 queries) and 200 small files written and read back.

| Capability set | Command | Median (ms) | p25-p75 (ms) | Min-max (ms) | Added to the median | Recorded in one run |
|---|---|---|---|---|---|---|
| without Ormaos | `python` | 36.3 | 35.8-36.9 | 35.0-40.0 |  | nothing |
| context only | `ormaos run -- env -u ORMAOS_DIR python` | 95.2 | 94.2-95.9 | 93.0-99.4 | 58.8 (x2.62) | the context of the command |
| calls and exceptions | `ormaos run --no-io -- python` | 149.1 | 148.3-150.0 | 145.5-155.3 | 112.8 (x4.10) | 2,402 calls, 0 exceptions, 0 io events |
| calls, exceptions and path | `ormaos run --no-io --path io_bound.py:store -- python` | 152.2 | 151.6-153.0 | 148.9-155.6 | 115.8 (x4.19) | 2,402 calls, 0 exceptions, 2,000 lines, 0 io events |
| calls, exceptions and io (the default) | `ormaos run -- python` | 274.9 | 272.8-277.0 | 269.8-281.5 | 238.6 (x7.57) | 2,402 calls, 0 exceptions, 3,042 io events |

Listed as not collected in these recordings:

- context only: everything inside Python: no Python process reported: the command started no Python, or a Python without ormaos installed in its environment

## The machine

- N: 20 runs of each row, after 1 discarded; the rows take turns
- Machine: AMD Ryzen 7 7735HS with Radeon Graphics, 16 logical CPUs, x86_64
- OS: Linux-7.0.0-44-generic-x86_64-with-glibc2.43
- Python: CPython 3.13.17
- Ormaos: 0.0.1
- Commit of ormaos-python: 0881a3df9b5a1dfc16dbc220704274dcf04e8e66, no uncommitted changes
- Temporary directory: /tmp
- When: 2026-11-28 21:36 -03

## How to read it

As the results file says:

- "Added to the median" is the median of the row minus the median of "without Ormaos", and their ratio.
- "context only" is `ormaos run` around a Python that starts without the recorder: the cost of the command itself, with nothing recorded inside Python.
- The other rows record inside Python. Their cost grows with the number of calls, lines and I/O events, shown in the last column, and with the time to read the recording back for the summary.
- These are two workloads on one machine. Another program has another number of calls per second, and another cost.

## This run

- Results file: [`bench/RESULTS.md`](https://github.com/ormaos/ormaos-python/blob/498f2faac44770935121bc14b5139a0b4842daac/bench/RESULTS.md) of ormaos-python, written by [`bench/run.py`](https://github.com/ormaos/ormaos-python/blob/498f2faac44770935121bc14b5139a0b4842daac/bench/run.py)
- Ormaos commit that was measured: [`0881a3d`](https://github.com/ormaos/ormaos-python/commit/0881a3df9b5a1dfc16dbc220704274dcf04e8e66), version 0.0.1
- The copy these pages read: [`site/benchmarks/overhead/RESULTS.md`](https://github.com/ormaos/ormaos-examples/blob/main/site/benchmarks/overhead/RESULTS.md), taken by `site/benchmarks/build.py --overhead`
- Date: 2026-11-28 21:36 -03
- No agent and no model: this benchmark has no `results.jsonl` and no streams.

To run it again: Linux or another POSIX system, Python 3.12 or newer, and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/ormaos/ormaos-python && cd ormaos-python
git checkout 0881a3d
uv run python bench/run.py --runs 20
```
