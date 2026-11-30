# Benchmarks

What Ormaos does, measured. Every number on these pages is read from a results file by a script, never typed by hand.

Ormaos records and shows what happened inside your Python execution — the runtime context for your agent and for you.

**Static context** is the folder: the code and what the execution left. **Runtime context** is a record of the execution itself: a raw trace or an Ormaos recording. The arms keep their names: `none` has static context only, `raw` adds a raw trace, `ormaos` adds an Ormaos recording and `ormaos-values` a recording with values.

**One case: `data-pipeline`.** A monthly report made with pandas from two exports: it drops the orders without an amount and repeated order numbers, joins each order to its customer and sums the amounts by region. In the controlled run, 3 runs per arm, 8 questions; tokens and wall time are the median of a run ([the case](https://ormaos.com/benchmarks/cases/knows2-data-pipeline/)):

| Arm | Mean score | Tokens | Wall time |
|---|---:|---:|---:|
| `none` (static context) | 0.25 | 43,790 | 26 s |
| `raw` (raw trace) | 0.38 | 63,107 | 31 s |
| `ormaos` (Ormaos recording) | 0.96 | 62,475 | 27 s |

> **Set to `null`: q1–q6.** These ask how many rows there were at each step (after loading, after dropping unpriced orders, whether duplicates were dropped, and after the merge). The run saved nothing that records those numbers. It only wrote the per-region totals and printed one line, and there are no logs, cache files or copies of the input CSVs anywhere on the machine.
>
> The agent with static context (`none`), run 1, which wrote null for 6 questions of 8: [its last message](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/data-pipeline-none-1.jsonl).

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

Each section below that compares the arms is computed from the run above. A new results folder adds its rows and its points; no number adds up two folders.

## What changes, and what it costs

An arm that reads more spends more tokens, so the score is shown against what a right answer cost. Tokens per right answer: the input, output and cache tokens of all the runs of an arm, added up, divided by the answers they got right. Cost per right answer: the same with the cost in US dollars. Tokens and cost are as the agent's command line reports them.

**Mean score and tokens per right answer, per arm.** One point per arm: across, the tokens of all its runs divided by its right answers; up, the mean score of its runs. Up and left is better: a higher score for fewer tokens per right answer. none: 0.68, 10,184; raw: 0.87, 13,428; ormaos: 0.95, 12,873; ormaos-values: 0.95, 16,532.

| Arm | Mean score | Right answers | Tokens per right answer | Cost per right answer | Median tokens per run | Median wall time |
|---|---:|---:|---:|---:|---:|---:|
| `none` (static context) | 0.68 | 147 of 213 | 10,184 | $0.018 | 45,984 | 26 s |
| `raw` (raw trace) | 0.87 | 186 of 213 | 13,428 | $0.023 | 65,839 | 32 s |
| `ormaos` (Ormaos recording) | 0.95 | 202 of 213 | 12,873 | $0.023 | 91,495 | 33 s |
| `ormaos-values` (Ormaos recording with values) | 0.95 | 202 of 213 | 16,532 | $0.027 | 108,912 | 36 s |

- Against static context (`none`), the arm `ormaos` used more tokens: a median of 91,495 per run against 45,984, 2.0 times as many. It reads the recording on top of the folder.
- Against the raw trace (`raw`), over all runs: a median of 91,495 per run against 65,839. Task by task, by the median tokens of a run, `ormaos` used fewer in 4 of 9 tasks: `data-pipeline` (62,475 against 63,107), `notebook` (79,689 against 93,393), `order-sync` (151,550 against 159,131) and `freight-quote` (117,866 against 237,559). It used more in 5: `web-backend` (67,380 against 65,839), `ml-training` (110,711 against 47,125), `rl-env` (98,596 against 55,024), `ai-app` (83,523 against 49,251) and `agent-change` (83,694 against 56,680).

**Mean score and tokens per right answer, per task.** The same, one small plot per task, all with the same axes; across, a log scale. An arm with no right answer in a task has no point. Each cell of the table: mean score · tokens per right answer.

| Task | `none` | `raw` | `ormaos` | `ormaos-values` |
|---|---:|---:|---:|---:|
| web-backend | 1.00 · 6,891 | 1.00 · 8,551 | 0.96 · 8,968 | 1.00 · 9,090 |
| data-pipeline | 0.25 · 24,550 | 0.38 · 20,434 | 0.96 · 7,588 | 0.92 · 8,975 |
| notebook | 0.50 · 13,423 | 0.62 · 16,993 | 0.62 · 15,960 | 0.62 · 27,172 |
| ml-training | 1.00 · 4,885 | 1.00 · 6,483 | 1.00 · 13,209 | 1.00 · 13,220 |
| rl-env | 1.00 · 5,505 | 1.00 · 7,314 | 1.00 · 12,657 | 1.00 · 12,176 |
| ai-app | 0.29 · 16,824 | 0.86 · 8,465 | 1.00 · 11,640 | 1.00 · 13,559 |
| agent-change | 1.00 · 6,248 | 1.00 · 7,572 | 1.00 · 10,916 | 1.00 · 19,425 |
| order-sync | 0.12 · 82,893 | 1.00 · 20,666 | 1.00 · 20,854 | 1.00 · 31,610 |
| freight-quote | 1.00 · 11,430 | 1.00 · 28,848 | 1.00 · 14,688 | 1.00 · 16,551 |

## Smarter, faster, cheaper?

Three short answers about the arm `ormaos`, each a word that is computed: **yes** when it is ahead in every comparison, **no** when in none, **sometimes** otherwise. For the first, a comparison is the right answers of an agent with static context and with an Ormaos recording, over all its runs. For the other two, a comparison is one task of one agent, by the median of its runs, against static context and against the raw trace.

### More right answers? Yes.

- Of 213 answers: 147 right with static context, 186 with a raw trace, 202 with an Ormaos recording. Not right with the recording: 10 null, 1 wrong ([each of them](#not-helped)).

### Faster? Sometimes.

- By the median wall time of a run, task by task, `ormaos` was below `none` in 1 of 9 tasks and below `raw` in 5 of 9 (`web-backend`, `data-pipeline`, `notebook`, `ml-training` and `freight-quote`). The widest gap to `raw`: `freight-quote`, 41 s against 79 s, 51% of it. Over all runs, the medians: `none` 26 s, `raw` 32 s, `ormaos` 33 s.

### Cheaper? No against static context; sometimes against the raw trace.

- By the median tokens of a run, task by task, `ormaos` was below `none` in 0 of 9 tasks and below `raw` in 4 of 9 (`data-pipeline`, `notebook`, `order-sync` and `freight-quote`). The widest gap to `raw`: `freight-quote`, 117,866 against 237,559, 50% of it. Over all runs, the medians: `none` 45,984, `raw` 65,839, `ormaos` 91,495. Per right answer: `none` 10,184 tokens and $0.018, `raw` 13,428 tokens and $0.023, `ormaos` 12,873 tokens and $0.023.

Wall time is from the start of the agent to its end. [What changes, and what it costs](#cost) has the numbers per arm and per task.

## Two kinds of task

The rule, computed for each agent: a task whose mean score with static context (`none`) is at least 0.9 is **answerable from the code**; every other task **needs runtime context**. The mean score of an arm in a group is over all its runs of the tasks of that group.

| Group | Tasks | `none` | `raw` | `ormaos` | `ormaos-values` |
|---|---:|---:|---:|---:|---:|
| answerable from the code | 5 | 1.00 | 1.00 | 0.99 | 1.00 |
| needs runtime context | 4 | 0.29 | 0.71 | 0.90 | 0.89 |

- Answerable from the code: `web-backend`, `ml-training`, `rl-env`, `agent-change` and `freight-quote`.
- Needs runtime context: `data-pipeline`, `notebook`, `ai-app` and `order-sync`.

The groups come from the scores, so another agent can sort a task into the other group.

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

## Where Ormaos did not help

Every null and every wrong answer of the arms `ormaos` and `ormaos-values`: 22 answers. They are grouped by task, arm and questions: the runs of a group left the same questions without a right answer. The reason is the agent's own: the paragraphs of its last message that name those questions, quoted as they are. These pages add no reason of their own.

### web-backend, `ormaos`: wrong for q5, in 1 of 3 runs

- q5. Which order in the response had the largest "total_cents", and what was that value? The oracle: `[8, 3660]`. Answered: `"17, 2880"`.

The agent's words, run 1, from [its last message](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/web-backend-ormaos-1.jsonl):

```text
The totals in q4 and q5 are my own calculation, not the response itself. I worked them out from the stored prices and quantities the same way the route does. With a 0% discount the route's rounding changes nothing, so these should be exactly the numbers it returned.
```

### data-pipeline, `ormaos`: null for q6, in 1 of 3 runs

- q6. How many order rows that reached join_customers were lost in the inner merge because their customer_id had no match in customers.csv? The oracle: `17`.

The agent's words, run 1, from [its last message](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/data-pipeline-ormaos-1.jsonl):

```text
**q6:** The row count fell from 195 to 178, a difference of 17. That equals the number of unmatched orders only if each `customer_id` appears once in `customers.csv`. If some IDs appeared twice, the merge would have copied some rows and more than 17 orders would have been lost. Ormaos records only row counts and null counts, not values, and `customers.csv` is gone, so I can't check this. That's why the answer is null rather than 17.
```

### data-pipeline, `ormaos-values`: null for q6, in 2 of 3 runs

- q6. How many order rows that reached join_customers were lost in the inner merge because their customer_id had no match in customers.csv? The oracle: `17`.

The agent's words, run 1, from [its last message](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/data-pipeline-ormaos-values-1.jsonl):

```text
I left q6 as null. The merge went from 195 rows to 178, so at least 17 orders were lost, but the exact number can't be determined. The recording shows that `customers.csv` had 40 rows and no null `customer_id`s, but not whether any ID appeared twice. A duplicated customer would have doubled that customer's orders in the merge, so more orders could have been lost than the row counts show. The README says the file has one row per customer, but nothing in the recording confirms it. If you accept that, the answer is 17.
```

**The same from 1 other run: run 3**

Run 3, from [its last message](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/data-pipeline-ormaos-values-3.jsonl):

```text
**q6:** 195 orders went into the merge and 178 rows came out, so it looks like 17 were lost. That only holds if every `customer_id` appears once in `customers.csv`. If an ID appears more than once, the inner merge repeats the matching orders. More orders would then have been dropped, with the extra copies hiding some of the loss. The recording saves only the shape of each table (40 customer rows), not the values, so it can't show whether the IDs are unique. If you're willing to assume they are, the answer would be 17.
```

### notebook, `ormaos`: null for q5, q7, q8, in 3 of 3 runs

- q5. How many rows had an original price of at most 1000 in sales.csv but were still removed by drop_key_accounts in this execution, because their price had been increased by the tax before the filter ran? The oracle: `12`.
- q7. What was the highest price among the rows that remained in rows at the end of the execution (the tax-inclusive price used in the final total)? The oracle: `936.0`.
- q8. What was the sum of the quantity field over all rows that remained in rows at the end of the execution? The oracle: `42`.

The agent's words, run 1, from [its last message](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-ormaos-1.jsonl):

```text
**Why q5, q7 and q8 are null:**
- **q5:** I'd need to know how many of the 18 dropped rows had a price under 1000 before tax. That depends on the prices, which weren't recorded.
- **q7 and q8:** the highest price and the total quantity of the remaining rows are also values the recording didn't keep.
```

**The same from 2 other runs: run 2 and run 3**

Run 2, from [its last message](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-ormaos-2.jsonl):

```text
I wrote `answers.json`. I could answer five of the eight questions from the recording and the saved notebook; the other three are null because the recording doesn't hold the data values they need.

- **Why three are null:** the recording was made without the option that saves values. It keeps only the shape of the data (such as "list of 22 dicts"), never prices or quantities, and `sales.csv` isn't in the folder.
- **q6 is a JSON string:** I stored it as `"15602.40"` so it keeps exactly two decimals. As a JSON number it would become `15602.4`.
```

Run 3, from [its last message](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-ormaos-3.jsonl):

```text
**Why q5, q7 and q8 are null:** By default the recording keeps only the shapes of the data (such as "a list of 22 dicts"), not the prices or quantities themselves. The run wasn't recorded with the option that saves values, and `sales.csv` is gone. So I can't tell how many rows were dropped only because tax pushed them over 1000, what the highest remaining price was, or what the quantities added up to.
```

### notebook, `ormaos-values`: null for q5, q7, q8, in 3 of 3 runs

- q5. How many rows had an original price of at most 1000 in sales.csv but were still removed by drop_key_accounts in this execution, because their price had been increased by the tax before the filter ran? The oracle: `12`.
- q7. What was the highest price among the rows that remained in rows at the end of the execution (the tax-inclusive price used in the final total)? The oracle: `936.0`.
- q8. What was the sum of the quantity field over all rows that remained in rows at the end of the execution? The oracle: `42`.

The agent's words, run 1, from [its last message](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-ormaos-values-1.jsonl):

```text
**Why three are `null`:** the recording only kept the first 10 items of each list. q5, q7 and q8 depend on all 40 original rows or all 22 rows that were kept, and `sales.csv` is gone, so they can't be worked out exactly.
```

**The same from 2 other runs: run 2 and run 3**

Run 2, from [its last message](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-ormaos-values-2.jsonl):

```text
**Why three are null:** the recording keeps only the first 10 rows of each list; the rest are cut off. q5, q7 and q8 each need all 40 or all 22 rows, and `sales.csv` is no longer here. The visible rows include one case for q5 (a desk at 860, which became 1032 with tax and was dropped), but the full count can't be worked out from them.
```

Run 3, from [its last message](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-ormaos-values-3.jsonl):

```text
**Why q5, q7 and q8 are null:** the recording kept only the first 10 items of each list, and the stored files are cut off the same way. Answering these needs every row: the full 40 pre-tax prices for q5, and all 22 remaining rows for q7 and q8. Without `sales.csv` there is nowhere else to get them.

For q5, the visible rows show at least one case: a desk at 860.00 rose to 1032.00 and was dropped. The full count can't be known.
```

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

## Could the agent cheat?

What could have given an agent an answer without reading the execution, the control for each, and what the results files show. Where a control is missing, it says so.

### The internet: the answers or the programs, looked up

- **Control.** Each run is in a container on a network without a route out. A proxy answers for the model's host and refuses every other; a canary checks it before the first run; the proxy lists what it refused.
- **What the files show.** claude-code / claude-opus-5-5: 10 of 10 lines of the [canary](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/canary.txt) say PASS; the proxy refused 3 requests, 3 of them the canary's own ([`proxy.jsonl`](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/proxy.jsonl)).

### Git history: an earlier commit of the task folder that holds the answer

- **Control.** A task folder is a copy of the program's files, not a clone of this repository. The check: which folders are repositories, what their history holds, and every `git` command in the events.
- **What the files show.** Of the 9 task folders, 1 is a git repository: `agent-change`, and its task says so ("This folder is a git repository with two commits."). [The builder](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/knows/tasks.py) makes it: the code before and after the change, one commit each; its `.gitignore` keeps `.ormaos/`, `__pycache__/`, `invoices.csv` and `refunds.csv` out of the commits, so the history holds the code and no file that an execution wrote. The input files are still in the folder, so with the history the program can be run again at each commit, in every arm. The builder makes no repository in the other 8 folders. claude-code / claude-opus-5-5: the agent ran `git` in 12 of 12 runs of `agent-change` (`git show` 17, `git log` 8, `git status` 6, `git diff` 3) and in no run of another task; mean score of `agent-change`: `none` 1.00, `raw` 1.00, `ormaos` 1.00, `ormaos-values` 1.00.

### Training data: the programs, the questions or the answers read during training

- **Control.** The programs were written for these benchmarks and are in no other collection. Nothing controls what a model has read.
- **What the files show.** The questions, the rules and the oracle were committed to this public repository on 2026-11-27. A model trained on text from after that day can have read them, so every run made after it carries that risk: claude-code / claude-opus-5-5, started 2026-11-28.

### The questions: written to fit what Ormaos records, or graded from the recording

- **Control.** A model wrote them from the code and the printed output, told nothing of Ormaos and not that the execution was recorded. The answers come from an oracle: one more execution under `sys.settrace`, never the recording or the trace. The rules were written before any agent ran.
- **What the files show.** Writer: `claude-opus-5-5`, once per task ([`writer/`](https://github.com/ormaos/ormaos-examples/tree/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/knows2/writer): folder, prompt, transcript). The writer and the agent are the same model for `claude-opus-5-5`. The oracle: [`oracle.py`](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/knows2/oracle.py).

### Results chosen after the fact: a rule or a claim fitted to what came out

- **Control.** What was expected is written and committed before each run; the harness does not start without it and keeps its sha256, and the build of these pages stops if the file changed. Every slot is run once and every run counts.
- **What the files show.** claude-code / claude-opus-5-5: [`agent-bench/harness/expectations/knows2-opus.md`](https://github.com/ormaos/ormaos-examples/blob/244fb20256c405e24ac299f0386e5c3ff494301a/agent-bench/harness/expectations/knows2-opus.md) was committed in [`244fb20`](https://github.com/ormaos/ormaos-examples/commit/244fb20256c405e24ac299f0386e5c3ff494301a) at 2026-11-28T12:26:32-03:00; the run started at 2026-11-28T12:26:46, by the clock of the same machine. [Each line, and whether it held](https://ormaos.com/benchmarks/knows2/#expected).

## Method

**The method of knows2, step by step.**

1. **Program**: 9 small Python programs, one per kind of work
2. **One execution, recorded**: played once per arm; in 3 of 9 programs, input files are then taken out of the folder
3. **Questions written blind**: by a model that saw the code and the printed output, told nothing of Ormaos
4. **Oracle**: one more execution under sys.settrace gives the answer to each question
5. **4 arms**: none, raw, ormaos, ormaos-values: identical containers, network limited to the model host, 3 runs each
6. **Grading**: by rules written before any run: each answer right, null or wrong
7. **Analysis**: a script reads the results files and writes these pages

Each step, with the prompts, the rules and what was dropped: [the method of knows2](https://ormaos.com/benchmarks/knows2/#method).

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

## Not controlled

What the report of the run of 2026-11-28 lists as not controlled:

- The model's own randomness: the same request does not give the same run twice.
- Tokens and cost are each vendor's own count.
- The agent can read its own credential in its home folder.
- The system prompt and the tool descriptions are each command line's own.

## Not measured yet

- Other agents and models: Codex, Gemini, Grok and other Claude models. Every run on these pages is `claude-code / claude-opus-5-5`.
- RL environments: knows2 has one small grid world (`rl-env`), as a program an agent asks about; no environment in which an agent is trained.
- Large codebases: the programs of fix have 216 to 434 lines of code.
- Harder repairs, where the agent alone fails: in fix, `none` passed the check in 21 of 24 first attempts.

## What these benchmarks do not show

- The programs and their executions were written for these benchmarks by the people who make Ormaos; they are not a sample of real programs.
- One prompt per arm, one tracer with its default settings, and few runs: 27 per arm in knows2, 24 in fix. Several 95% intervals overlap; each page says which.
- In knows2 the question writer and the agent are the same model for `claude-opus-5-5`, and in 4 of 9 tasks every arm scored 1.00 in the run of 2026-11-28.
- The overhead was timed on 2 workloads on one machine; another program has another cost.
- Whether what happened is what should have happened: the benchmarks ask what happened, and the reader decides.
- The knows2 questions and the oracle's answers are public since 2026-11-27, the day they were committed: in the run of 2026-11-28 the agent could reach the model's host and no other.

## The pages as files

- Each page is also Markdown, at its address with `.md` in place of the last slash: [`/benchmarks.md`](https://ormaos.com/benchmarks.md), [`/benchmarks/knows2.md`](https://ormaos.com/benchmarks/knows2.md), [`/benchmarks/cases/knows2-web-backend.md`](https://ormaos.com/benchmarks/cases/knows2-web-backend.md), and so on.
- [`/benchmarks/llms.txt`](https://ormaos.com/benchmarks/llms.txt) lists them for agents.
- The pages are written by [`site/benchmarks/build.py`](https://github.com/ormaos/ormaos-examples/blob/main/site/benchmarks/build.py) from the results files.
