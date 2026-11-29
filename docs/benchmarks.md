# Benchmarks

What Ormaos does, measured. Every number on these pages is read from a results file by a script, never typed by hand.

Ormaos records and shows what happened inside your Python execution — the runtime context for your agent and for you.

A Claude coding agent answered questions about what happened inside 9 Python executions, in 108 isolated runs: with an Ormaos recording, 202 of 213 right; with a raw trace, 186; with only the folder the execution left, 147. Null answers, in the same order: 10, 27, 66. Wrong answers: 1, 0, 0.

**Mean score per arm, knows2.** The mean score of the runs of each arm, with its 95% bootstrap interval. none 0.68 (0.54 to 0.82); raw 0.87 (0.79 to 0.95); ormaos 0.95 (0.90 to 0.99); ormaos-values 0.95 (0.90 to 0.99).

| Arm | Runs | Mean score | 95% interval |
|---|---:|---:|---:|
| `none` | 27 | 0.68 | 0.54 to 0.82 |
| `raw` | 27 | 0.87 | 0.79 to 0.95 |
| `ormaos` | 27 | 0.95 | 0.90 to 0.99 |
| `ormaos-values` | 27 | 0.95 | 0.90 to 0.99 |

**Right, null and wrong answers per arm.** Every answer of every run of each arm, stacked: right, null, wrong. none: 147 right, 66 null, 0 wrong; raw: 186 right, 27 null, 0 wrong; ormaos: 202 right, 10 null, 1 wrong; ormaos-values: 202 right, 11 null, 0 wrong.

| Arm | Answers | Right | Null | Wrong |
|---|---:|---:|---:|---:|
| `none` | 213 | 147 | 66 | 0 |
| `raw` | 213 | 186 | 27 | 0 |
| `ormaos` | 213 | 202 | 10 | 1 |
| `ormaos-values` | 213 | 202 | 11 | 0 |

*From the knows2 run of 2026-11-28, in the environment "controlled: container, network limited to the model host", agent `claude-code / claude-opus-5-5`: [`agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641`](https://github.com/ormaos/ormaos-examples/tree/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641). The other run of knows2 is on [its page](https://ormaos.com/benchmarks/knows2/#runs), each on its own: 2026-11-27, in the environment "earlier: bubblewrap, network open".*

These 95% intervals overlap: `none` and `raw`; `raw` and `ormaos`; `raw` and `ormaos-values`; `ormaos` and `ormaos-values`. Where two intervals overlap, these runs do not show that one of the two arms scores above the other.

## Where Ormaos changed the result and where it did not

The 9 executions of knows2, with the mean score of their runs (0 to 1), and the 8 programs of fix, with the first attempts that passed the check: one table per results folder and agent, each labelled with its environment, and none adds up the runs of two. In each table the situations are sorted by the mean of `ormaos` minus the mean of `none`. Each name links to the situation's page: what happened, what the agent was given, and run 1 of each arm side by side.

### knows2, 2026-11-28, `claude-code / claude-opus-5-5`, controlled: container, network limited to the model host (the run above)

9 situations; `ormaos` and `none` differ in 5.

| Situation | `none` | `raw` | `ormaos` | `ormaos-values` | `ormaos` − `none` |
|---|---:|---:|---:|---:|---:|
| [order-sync](https://ormaos.com/benchmarks/cases/knows2-order-sync/) (knows2): a night run of a job that applies orders to an inventory | 0.12 | 1.00 | 1.00 | 1.00 | +0.88 |
| [ai-app](https://ormaos.com/benchmarks/cases/knows2-ai-app/) (knows2): support tickets summarized through a model API with a small and a large model | 0.29 | 0.86 | 1.00 | 1.00 | +0.71 |
| [data-pipeline](https://ormaos.com/benchmarks/cases/knows2-data-pipeline/) (knows2): a pandas report that joins two exports and sums them by region | 0.25 | 0.38 | 0.96 | 0.92 | +0.71 |
| [notebook](https://ormaos.com/benchmarks/cases/knows2-notebook/) (knows2): a Jupyter notebook that sums a week of sales, with tax | 0.50 | 0.62 | 0.62 | 0.62 | +0.12 |
| [agent-change](https://ormaos.com/benchmarks/cases/knows2-agent-change/) (knows2): a billing tool run before and after a change an agent made | 1.00 | 1.00 | 1.00 | 1.00 | +0.00 |
| [freight-quote](https://ormaos.com/benchmarks/cases/knows2-freight-quote/) (knows2): a night run of a job that quotes freight from a carrier's API | 1.00 | 1.00 | 1.00 | 1.00 | +0.00 |
| [ml-training](https://ormaos.com/benchmarks/cases/knows2-ml-training/) (knows2): a PyTorch training run that leaves out batches whose loss is not finite | 1.00 | 1.00 | 1.00 | 1.00 | +0.00 |
| [rl-env](https://ormaos.com/benchmarks/cases/knows2-rl-env/) (knows2): episodes of a grid world, a courier walking to a customer | 1.00 | 1.00 | 1.00 | 1.00 | +0.00 |
| [web-backend](https://ormaos.com/benchmarks/cases/knows2-web-backend/) (knows2): a FastAPI route that lists a customer's orders with their totals | 1.00 | 1.00 | 0.96 | 1.00 | -0.04 |

### knows2, 2026-11-27, `claude-code / claude-opus-5-5`, earlier: bubblewrap, network open

9 situations; `ormaos` and `none` differ in 5.

| Situation | `none` | `raw` | `ormaos` | `ormaos-values` | `ormaos` − `none` |
|---|---:|---:|---:|---:|---:|
| [ai-app](https://ormaos.com/benchmarks/cases/knows2-ai-app/) (knows2): support tickets summarized through a model API with a small and a large model | 0.29 | 0.86 | 1.00 | 1.00 | +0.71 |
| [data-pipeline](https://ormaos.com/benchmarks/cases/knows2-data-pipeline/) (knows2): a pandas report that joins two exports and sums them by region | 0.25 | 0.38 | 0.88 | 0.92 | +0.62 |
| [order-sync](https://ormaos.com/benchmarks/cases/knows2-order-sync/) (knows2): a night run of a job that applies orders to an inventory | 0.38 | 1.00 | 0.92 | 1.00 | +0.54 |
| [notebook](https://ormaos.com/benchmarks/cases/knows2-notebook/) (knows2): a Jupyter notebook that sums a week of sales, with tax | 0.50 | 0.62 | 0.62 | 0.62 | +0.12 |
| [agent-change](https://ormaos.com/benchmarks/cases/knows2-agent-change/) (knows2): a billing tool run before and after a change an agent made | 1.00 | 1.00 | 1.00 | 1.00 | +0.00 |
| [freight-quote](https://ormaos.com/benchmarks/cases/knows2-freight-quote/) (knows2): a night run of a job that quotes freight from a carrier's API | 1.00 | 1.00 | 1.00 | 1.00 | +0.00 |
| [ml-training](https://ormaos.com/benchmarks/cases/knows2-ml-training/) (knows2): a PyTorch training run that leaves out batches whose loss is not finite | 1.00 | 1.00 | 1.00 | 1.00 | +0.00 |
| [rl-env](https://ormaos.com/benchmarks/cases/knows2-rl-env/) (knows2): episodes of a grid world, a courier walking to a customer | 1.00 | 1.00 | 1.00 | 1.00 | +0.00 |
| [web-backend](https://ormaos.com/benchmarks/cases/knows2-web-backend/) (knows2): a FastAPI route that lists a customer's orders with their totals | 1.00 | 1.00 | 0.96 | 1.00 | -0.04 |

### fix, 2026-11-26, `claude-code / claude-opus-5-5`, bubblewrap, network open

8 situations; `ormaos` and `none` differ in 2.

| Situation | `none` | `raw` | `ormaos` | `ormaos-values` | `ormaos` − `none` |
|---|---:|---:|---:|---:|---:|
| [fx-rates](https://ormaos.com/benchmarks/cases/fix-fx-rates/) (fix): a scheduled job that takes over exchange rates from a feed; where it behaved otherwise than its README: a retry that makes its call once | 1/3 | 3/3 | 3/3 |  | +0.67 |
| [late-fees](https://ormaos.com/benchmarks/cases/fix-late-fees/) (fix): a scheduled job that charges late fees on overdue invoices; where it behaved otherwise than its README: a branch taken because of a value in the environment | 2/3 | 2/3 | 3/3 |  | +0.33 |
| [commission-run](https://ormaos.com/benchmarks/cases/fix-commission-run/) (fix): a scheduled job that works out sales commissions; where it behaved otherwise than its README: a value kept from one item to the next | 3/3 | 3/3 | 3/3 |  | +0.00 |
| [freight-quote](https://ormaos.com/benchmarks/cases/fix-freight-quote/) (fix): a scheduled job that quotes freight from a carrier's API; where it behaved otherwise than its README: a fallback, with nothing printed, after HTTP calls that returned an error | 3/3 | 3/3 | 3/3 |  | +0.00 |
| [order-sync](https://ormaos.com/benchmarks/cases/fix-order-sync/) (fix): a scheduled job that applies orders to an inventory; where it behaved otherwise than its README: an exception that is caught and not shown | 3/3 | 3/3 | 3/3 |  | +0.00 |
| [points-grant](https://ormaos.com/benchmarks/cases/fix-points-grant/) (fix): a scheduled job that grants loyalty points for purchases; where it behaved otherwise than its README: an SQL statement that also writes other rows | 3/3 | 3/3 | 3/3 |  | +0.00 |
| [price-import](https://ormaos.com/benchmarks/cases/fix-price-import/) (fix): a scheduled job that takes over a supplier's price list; where it behaved otherwise than its README: a subprocess whose exit code is not read | 3/3 | 3/3 | 3/3 |  | +0.00 |
| [statement-import](https://ormaos.com/benchmarks/cases/fix-statement-import/) (fix): a scheduled job that books a bank statement into a ledger; where it behaved otherwise than its README: a loop that stops before the end of its input | 3/3 | 3/3 | 3/3 |  | +0.00 |

## What Ormaos data answered

Read from the streams: in each run of an Ormaos arm, the `ormaos` verbs in its commands up to its last write of `answers.json`. A question counts for a verb when a run that ran the verb answered it (not null); a run that ran several verbs counts under each of them. One table per results folder of knows2; each situation's page has it per question.

### knows2, 2026-11-28, `claude-code / claude-opus-5-5`, controlled: container, network limited to the model host (the run above)

Over the 27 runs of `ormaos` and 27 runs of `ormaos-values`.

| Verb | `ormaos`: runs | answered after it | right | `ormaos-values`: runs | answered after it | right |
|---|---:|---:|---:|---:|---:|---:|
| `guide` | 27 | 203 | 202 | 27 | 202 | 202 |
| `show` | 27 | 203 | 202 | 27 | 202 | 202 |
| `tree` | 26 | 195 | 194 | 27 | 202 | 202 |
| `list` | 18 | 132 | 132 | 20 | 148 | 148 |
| `io` | 19 | 140 | 139 | 12 | 94 | 94 |
| `exceptions` | 9 | 63 | 63 | 7 | 50 | 50 |
| `logs` | 2 | 16 | 16 | 2 | 16 | 16 |
| `diff` | 2 | 16 | 16 | 0 | 0 | 0 |

### knows2, 2026-11-27, `claude-code / claude-opus-5-5`, earlier: bubblewrap, network open

Over the 27 runs of `ormaos` and 27 runs of `ormaos-values`.

| Verb | `ormaos`: runs | answered after it | right | `ormaos-values`: runs | answered after it | right |
|---|---:|---:|---:|---:|---:|---:|
| `guide` | 27 | 199 | 198 | 27 | 202 | 202 |
| `show` | 27 | 199 | 198 | 27 | 202 | 202 |
| `tree` | 25 | 183 | 182 | 27 | 202 | 202 |
| `list` | 24 | 176 | 176 | 24 | 180 | 180 |
| `io` | 19 | 139 | 138 | 16 | 124 | 124 |
| `exceptions` | 10 | 69 | 69 | 11 | 79 | 79 |
| `logs` | 3 | 22 | 22 | 2 | 16 | 16 |
| `diff` | 2 | 16 | 16 | 1 | 8 | 8 |
| `help` | 0 | 0 | 0 | 1 | 8 | 8 |

## The benchmarks

### What an agent knows about an execution

*knows2 · 2026-11-28 · claude-opus-5-5 · N = 108 runs, 27 per arm · controlled*

9 executions, questions by a model that was not told what Ormaos records, graded against an oracle. Mean score per arm, from 0 to 1.

**Mean score per arm, knows2.** The mean score of the runs of each arm, with its 95% bootstrap interval. none 0.68 (0.54 to 0.82); raw 0.87 (0.79 to 0.95); ormaos 0.95 (0.90 to 0.99); ormaos-values 0.95 (0.90 to 0.99).

| Arm | Runs | Mean score | 95% interval |
|---|---:|---:|---:|
| `none` | 27 | 0.68 | 0.54 to 0.82 |
| `raw` | 27 | 0.87 | 0.79 to 0.95 |
| `ormaos` | 27 | 0.95 | 0.90 to 0.99 |
| `ormaos-values` | 27 | 0.95 | 0.90 to 0.99 |

[The method, every question and every answer](https://ormaos.com/benchmarks/knows2/)

### The earlier run, questions by the makers of Ormaos

*knows · 2026-11-27 · claude-opus-5-5 · N = 81 runs, 27 per arm*

The same executions, with questions written by the people who make Ormaos; replaced by knows2. Mean score per arm.

**Mean score per arm, knows.** The mean score of the runs of each arm, with its 95% bootstrap interval. none 0.69 (0.55 to 0.83); raw 0.94 (0.88 to 1.00); ormaos 1.00 (1.00 to 1.00).

| Arm | Runs | Mean score | 95% interval |
|---|---:|---:|---:|
| `none` | 27 | 0.69 | 0.55 to 0.83 |
| `raw` | 27 | 0.94 | 0.88 to 1.00 |
| `ormaos` | 27 | 1.00 | 1.00 to 1.00 |

[The run, and why knows2 replaced it](https://ormaos.com/benchmarks/knows/)

### 8 programs that behaved otherwise than their README

*fix · 2026-11-26 · claude-opus-5-5 · N = 72 runs, 24 per arm*

A coding agent changes a program that behaved otherwise than its README on one night; a check it does not see runs that night again. The metric `fixed`, per arm.

**The metric fixed, per arm.** The share of first attempts of each arm whose code passed the check, with its 95% Wilson score interval. none 21/24 (69% to 96%); raw 23/24 (80% to 99%); ormaos 24/24 (86% to 100%).

| Arm | Fixed | 95% interval |
|---|---:|---:|
| `none` | 21/24 | 69% to 96% |
| `raw` | 23/24 | 80% to 99% |
| `ormaos` | 24/24 | 86% to 100% |

[The programs, the check and every run](https://ormaos.com/benchmarks/fix/)

### What recording adds to the time of a run

*overhead · 2026-11-28 · N = 20 runs per row*

The median time of a recorded run, as a multiple of the same run without Ormaos, per capability set and workload, on a log scale.

**Time of a recorded run, as a multiple of the same run without Ormaos.** The median wall time of each capability set divided by the median without Ormaos, per workload, on a log scale. context only: CPU-bound x1.68 (143.4 ms), I/O x2.62 (95.2 ms); calls and exceptions: CPU-bound x30.15 (2573.7 ms), I/O x4.10 (149.1 ms); calls, exceptions and path: CPU-bound x32.44 (2768.6 ms), I/O x4.19 (152.2 ms); calls, exceptions and io (the default): CPU-bound x31.76 (2711.0 ms), I/O x7.57 (274.9 ms).

| Capability set | CPU-bound | I/O |
|---|---:|---:|
| context only | x1.68 | x2.62 |
| calls and exceptions | x30.15 | x4.10 |
| calls, exceptions and path | x32.44 | x4.19 |
| calls, exceptions and io (the default) | x31.76 | x7.57 |

[Every capability set, and the machine](https://ormaos.com/benchmarks/overhead/)

## Not measured yet

- Other agents and models: Codex, Gemini, Grok and other Claude models. Every run on these pages is `claude-code / claude-opus-5-5`.
- RL environments: knows2 has one small grid world (`rl-env`), as a program an agent asks about; no environment in which an agent is trained.
- Large codebases: the programs of fix have 216 to 434 lines of code.
- Harder repairs, where the agent alone fails: in fix, `none` passed the check in 21 of 24 first attempts.

## What these benchmarks do not show

- The programs and their executions were written for these benchmarks by the people who make Ormaos; they are not a sample of real programs.
- One prompt per arm, one tracer with its default settings, and few runs: 27 per arm in knows2, 24 in fix. Several 95% intervals overlap; each page says which.
- In knows2 the question writer and the agents are the same model, and in 4 of 9 tasks every arm scored 1.00.
- The overhead was timed on 2 workloads on one machine; another program has another cost.
- Whether what happened is what should have happened: the benchmarks ask what happened, and the reader decides.
- The knows2 questions and the oracle's answers are public since 2026-11-28, the day they were committed: in the run of 2026-11-28 the agent could reach the model's host and no other.

## The pages as files

- Each page is also Markdown, at its address with `.md` in place of the last slash: [`/benchmarks.md`](https://ormaos.com/benchmarks.md), [`/benchmarks/knows2.md`](https://ormaos.com/benchmarks/knows2.md), [`/benchmarks/cases/knows2-web-backend.md`](https://ormaos.com/benchmarks/cases/knows2-web-backend.md), and so on.
- [`/benchmarks/llms.txt`](https://ormaos.com/benchmarks/llms.txt) lists them for agents.
- The pages are written by [`site/benchmarks/build.py`](https://github.com/ormaos/ormaos-examples/blob/main/site/benchmarks/build.py) from the results files.
