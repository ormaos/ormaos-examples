# agent-bench/harness: knows2, claude-code, claude-sonnet-5-5

Spec `knows2-sonnet`: 108 runs planned, 108 run; the first attempt of every task, arm and run, all of them. Agent claude-code 2.1.322, model claude-sonnet-5-5, effort default, 3 per task and arm, 900 s per run, 1 at a time. Started 2026-11-29T20:41:34, finished 2026-11-29T21:31:53.

- Expectations: `expectations/knows2-sonnet.md`, sha256 `2e5919e4d82d2de60550d06dc8543aa910f5f4a52329e427738a0049ca91e792` when the run started; it has not changed since.
- Base image `sha256:3555e687d7c233daa2a0669d2ffdf6d3479fd44b9eaf5d826fb82bd360059456`, agent image `sha256:6587f63cd673bfad2c6f51a17e2d556d45a80f713a2c6f6213edd39e82950bb3`, Python 3.14.4, Docker version 29.1.3, build 29.1.3-0ubuntu4.1.
- Hosts the proxy allowed: api.anthropic.com. Tools: Bash, Read, Grep, Glob, Edit, Write. Home folder at the start of a run: .claude/.credentials.json.
- Canary before the first run: all passed. (`canary.txt`)

## Per arm

| Arm | Runs | Mean score | 95% interval | Right | Null | Wrong | Median wall time | Median tool calls | Median tokens | Cost |
|---|---|---|---|---|---|---|---|---|---|---|
| none | 27 | 0.70 | 0.57 to 0.83 | 151 | 62 | 0 | 16 s | 4 | 44,480 | $1.25 |
| raw | 27 | 0.87 | 0.79 to 0.95 | 186 | 27 | 0 | 20 s | 5 | 72,054 | $2.15 |
| ormaos | 27 | 0.95 | 0.90 to 0.99 | 202 | 9 | 2 | 18 s | 5 | 70,540 | $1.76 |
| ormaos-values | 27 | 0.96 | 0.90 to 1.00 | 204 | 9 | 0 | 21 s | 6 | 89,020 | $2.12 |

Tokens are input, output and cache tokens added up, and the cost is in US dollars, both as the agent's command line reports them; different vendors count tokens differently. With one run per arm there is no interval.

## Per task

Mean score of the runs of each task and arm.

| Task | Questions | none | raw | ormaos | ormaos-values |
|---|---|---|---|---|---|
| web-backend | 8 | 1.00 | 1.00 | 1.00 | 1.00 |
| data-pipeline | 8 | 0.25 | 0.38 | 1.00 | 1.00 |
| notebook | 8 | 0.50 | 0.62 | 0.62 | 0.62 |
| ml-training | 8 | 1.00 | 1.00 | 1.00 | 1.00 |
| rl-env | 8 | 1.00 | 1.00 | 1.00 | 1.00 |
| ai-app | 7 | 0.29 | 0.86 | 0.95 | 1.00 |
| agent-change | 8 | 1.00 | 1.00 | 0.96 | 1.00 |
| order-sync | 8 | 0.29 | 1.00 | 1.00 | 1.00 |
| freight-quote | 8 | 1.00 | 1.00 | 1.00 | 1.00 |

## Every run

| Task | Arm | Run | Score | Wall time | Tool calls | Tokens | Cost | Ended |
|---|---|---|---|---|---|---|---|---|
| web-backend | none | 1 | 1.00 | 15 s | 4 | 45,218 | $0.04 | done |
| web-backend | raw | 1 | 1.00 | 16 s | 4 | 48,637 | $0.04 | done |
| web-backend | ormaos | 1 | 1.00 | 16 s | 5 | 83,063 | $0.07 | done |
| web-backend | ormaos-values | 1 | 1.00 | 13 s | 4 | 69,040 | $0.07 | done |
| data-pipeline | none | 1 | 0.25 | 10 s | 3 | 31,893 | $0.02 | done |
| data-pipeline | raw | 1 | 0.38 | 21 s | 5 | 76,255 | $0.07 | done |
| data-pipeline | ormaos | 1 | 1.00 | 11 s | 3 | 40,244 | $0.04 | done |
| data-pipeline | ormaos-values | 1 | 1.00 | 10 s | 3 | 42,272 | $0.04 | done |
| notebook | none | 1 | 0.50 | 14 s | 4 | 46,057 | $0.04 | done |
| notebook | raw | 1 | 0.62 | 34 s | 7 | 97,691 | $0.07 | done |
| notebook | ormaos | 1 | 0.62 | 18 s | 5 | 70,540 | $0.06 | done |
| notebook | ormaos-values | 1 | 0.62 | 28 s | 9 | 150,047 | $0.11 | done |
| ml-training | none | 1 | 1.00 | 17 s | 4 | 43,559 | $0.03 | done |
| ml-training | raw | 1 | 1.00 | 21 s | 4 | 46,164 | $0.04 | done |
| ml-training | ormaos | 1 | 1.00 | 18 s | 4 | 62,092 | $0.06 | done |
| ml-training | ormaos-values | 1 | 1.00 | 19 s | 5 | 77,996 | $0.07 | done |
| rl-env | none | 1 | 1.00 | 13 s | 4 | 42,956 | $0.03 | done |
| rl-env | raw | 1 | 1.00 | 14 s | 4 | 53,634 | $0.05 | done |
| rl-env | ormaos | 1 | 1.00 | 15 s | 4 | 58,119 | $0.05 | done |
| rl-env | ormaos-values | 1 | 1.00 | 21 s | 6 | 85,940 | $0.06 | done |
| ai-app | none | 1 | 0.29 | 10 s | 3 | 33,370 | $0.03 | done |
| ai-app | raw | 1 | 0.86 | 16 s | 4 | 50,323 | $0.05 | done |
| ai-app | ormaos | 1 | 1.00 | 14 s | 4 | 60,989 | $0.06 | done |
| ai-app | ormaos-values | 1 | 1.00 | 16 s | 5 | 78,535 | $0.06 | done |
| agent-change | none | 1 | 1.00 | 16 s | 4 | 49,383 | $0.04 | done |
| agent-change | raw | 1 | 1.00 | 16 s | 4 | 49,432 | $0.04 | done |
| agent-change | ormaos | 1 | 0.88 | 20 s | 6 | 79,931 | $0.07 | done |
| agent-change | ormaos-values | 1 | 1.00 | 26 s | 7 | 126,910 | $0.11 | done |
| order-sync | none | 1 | 0.12 | 42 s | 5 | 93,168 | $0.11 | done |
| order-sync | raw | 1 | 1.00 | 43 s | 7 | 171,345 | $0.18 | done |
| order-sync | ormaos | 1 | 1.00 | 34 s | 7 | 124,126 | $0.12 | done |
| order-sync | ormaos-values | 1 | 1.00 | 30 s | 10 | 212,231 | $0.14 | done |
| freight-quote | none | 1 | 1.00 | 31 s | 6 | 109,624 | $0.09 | done |
| freight-quote | raw | 1 | 1.00 | 60 s | 10 | 297,942 | $0.22 | done |
| freight-quote | ormaos | 1 | 1.00 | 29 s | 6 | 121,391 | $0.11 | done |
| freight-quote | ormaos-values | 1 | 1.00 | 23 s | 7 | 165,528 | $0.15 | done |
| web-backend | none | 2 | 1.00 | 15 s | 3 | 38,725 | $0.04 | done |
| web-backend | raw | 2 | 1.00 | 16 s | 4 | 49,790 | $0.04 | done |
| web-backend | ormaos | 2 | 1.00 | 16 s | 4 | 64,421 | $0.06 | done |
| web-backend | ormaos-values | 2 | 1.00 | 14 s | 3 | 52,787 | $0.05 | done |
| data-pipeline | none | 2 | 0.25 | 11 s | 3 | 31,929 | $0.02 | done |
| data-pipeline | raw | 2 | 0.38 | 20 s | 5 | 72,054 | $0.06 | done |
| data-pipeline | ormaos | 2 | 1.00 | 10 s | 3 | 42,198 | $0.04 | done |
| data-pipeline | ormaos-values | 2 | 1.00 | 11 s | 3 | 42,377 | $0.04 | done |
| notebook | none | 2 | 0.50 | 17 s | 5 | 55,619 | $0.04 | done |
| notebook | raw | 2 | 0.62 | 32 s | 6 | 78,791 | $0.06 | done |
| notebook | ormaos | 2 | 0.62 | 17 s | 5 | 73,869 | $0.04 | done |
| notebook | ormaos-values | 2 | 0.62 | 21 s | 6 | 93,533 | $0.07 | done |
| ml-training | none | 2 | 1.00 | 17 s | 4 | 42,712 | $0.03 | done |
| ml-training | raw | 2 | 1.00 | 15 s | 4 | 43,682 | $0.03 | done |
| ml-training | ormaos | 2 | 1.00 | 15 s | 4 | 52,787 | $0.04 | done |
| ml-training | ormaos-values | 2 | 1.00 | 18 s | 5 | 69,353 | $0.03 | done |
| rl-env | none | 2 | 1.00 | 13 s | 4 | 42,789 | $0.03 | done |
| rl-env | raw | 2 | 1.00 | 14 s | 4 | 53,789 | $0.04 | done |
| rl-env | ormaos | 2 | 1.00 | 17 s | 4 | 58,545 | $0.03 | done |
| rl-env | ormaos-values | 2 | 1.00 | 29 s | 7 | 108,792 | $0.08 | done |
| ai-app | none | 2 | 0.29 | 12 s | 3 | 33,394 | $0.02 | done |
| ai-app | raw | 2 | 0.86 | 25 s | 7 | 100,208 | $0.07 | done |
| ai-app | ormaos | 2 | 0.86 | 19 s | 6 | 90,823 | $0.06 | done |
| ai-app | ormaos-values | 2 | 1.00 | 16 s | 6 | 80,815 | $0.06 | done |
| agent-change | none | 2 | 1.00 | 16 s | 4 | 52,579 | $0.05 | done |
| agent-change | raw | 2 | 1.00 | 19 s | 5 | 64,231 | $0.05 | done |
| agent-change | ormaos | 2 | 1.00 | 22 s | 5 | 78,649 | $0.07 | done |
| agent-change | ormaos-values | 2 | 1.00 | 23 s | 6 | 89,020 | $0.07 | done |
| order-sync | none | 2 | 0.38 | 741 s | 5 | 21,005 | $0.10 | done |
| order-sync | raw | 2 | 1.00 | 49 s | 9 | 214,757 | $0.18 | done |
| order-sync | ormaos | 2 | 1.00 | 31 s | 6 | 120,130 | $0.11 | done |
| order-sync | ormaos-values | 2 | 1.00 | 36 s | 8 | 149,409 | $0.13 | done |
| freight-quote | none | 2 | 1.00 | 30 s | 6 | 108,815 | $0.09 | done |
| freight-quote | raw | 2 | 1.00 | 44 s | 8 | 163,283 | $0.14 | done |
| freight-quote | ormaos | 2 | 1.00 | 22 s | 6 | 101,030 | $0.09 | done |
| freight-quote | ormaos-values | 2 | 1.00 | 26 s | 8 | 168,168 | $0.12 | done |
| web-backend | none | 3 | 1.00 | 14 s | 4 | 45,005 | $0.03 | done |
| web-backend | raw | 3 | 1.00 | 16 s | 4 | 49,382 | $0.04 | done |
| web-backend | ormaos | 3 | 1.00 | 21 s | 4 | 61,507 | $0.05 | done |
| web-backend | ormaos-values | 3 | 1.00 | 16 s | 4 | 67,433 | $0.07 | done |
| data-pipeline | none | 3 | 0.25 | 14 s | 4 | 41,752 | $0.02 | done |
| data-pipeline | raw | 3 | 0.38 | 30 s | 6 | 118,939 | $0.11 | done |
| data-pipeline | ormaos | 3 | 1.00 | 10 s | 3 | 41,306 | $0.03 | done |
| data-pipeline | ormaos-values | 3 | 1.00 | 10 s | 3 | 42,335 | $0.04 | done |
| notebook | none | 3 | 0.50 | 16 s | 5 | 57,389 | $0.04 | done |
| notebook | raw | 3 | 0.62 | 42 s | 8 | 122,347 | $0.09 | done |
| notebook | ormaos | 3 | 0.62 | 16 s | 4 | 59,804 | $0.05 | done |
| notebook | ormaos-values | 3 | 0.62 | 21 s | 6 | 93,842 | $0.07 | done |
| ml-training | none | 3 | 1.00 | 16 s | 4 | 42,128 | $0.03 | done |
| ml-training | raw | 3 | 1.00 | 14 s | 4 | 43,429 | $0.03 | done |
| ml-training | ormaos | 3 | 1.00 | 16 s | 4 | 58,726 | $0.05 | done |
| ml-training | ormaos-values | 3 | 1.00 | 18 s | 5 | 71,139 | $0.06 | done |
| rl-env | none | 3 | 1.00 | 15 s | 4 | 44,480 | $0.03 | done |
| rl-env | raw | 3 | 1.00 | 15 s | 4 | 54,016 | $0.05 | done |
| rl-env | ormaos | 3 | 1.00 | 15 s | 4 | 59,782 | $0.05 | done |
| rl-env | ormaos-values | 3 | 1.00 | 28 s | 7 | 116,332 | $0.08 | done |
| ai-app | none | 3 | 0.29 | 10 s | 3 | 33,291 | $0.02 | done |
| ai-app | raw | 3 | 0.86 | 20 s | 5 | 72,200 | $0.06 | done |
| ai-app | ormaos | 3 | 1.00 | 20 s | 5 | 80,824 | $0.05 | done |
| ai-app | ormaos-values | 3 | 1.00 | 17 s | 5 | 93,431 | $0.05 | done |
| agent-change | none | 3 | 1.00 | 16 s | 4 | 52,004 | $0.04 | done |
| agent-change | raw | 3 | 1.00 | 20 s | 5 | 60,693 | $0.04 | done |
| agent-change | ormaos | 3 | 1.00 | 23 s | 5 | 84,665 | $0.06 | done |
| agent-change | ormaos-values | 3 | 1.00 | 20 s | 5 | 72,393 | $0.04 | done |
| order-sync | none | 3 | 0.38 | 31 s | 5 | 90,812 | $0.09 | done |
| order-sync | raw | 3 | 1.00 | 36 s | 6 | 142,362 | $0.16 | done |
| order-sync | ormaos | 3 | 1.00 | 36 s | 7 | 132,180 | $0.14 | done |
| order-sync | ormaos-values | 3 | 1.00 | 37 s | 9 | 191,831 | $0.16 | done |
| freight-quote | none | 3 | 1.00 | 25 s | 5 | 90,056 | $0.08 | done |
| freight-quote | raw | 3 | 1.00 | 41 s | 7 | 161,251 | $0.14 | done |
| freight-quote | ormaos | 3 | 1.00 | 29 s | 6 | 130,402 | $0.11 | done |
| freight-quote | ormaos-values | 3 | 1.00 | 25 s | 6 | 135,196 | $0.11 | done |

## Not as planned

Nothing: every planned run has a result, with the tools and the network of the plan.

## Refused by the proxy

Every target the proxy refused during the batch, the canary's included, with how often.

- `github.com:443`: 1
- `http://example.com/`: 1
- `raw.githubusercontent.com:443`: 1

## Not controlled

- The model's own randomness: the same request does not give the same run twice.
- Tokens and cost are each vendor's own count.
- The agent can read its own credential in its home folder.
- The system prompt and the tool descriptions are each command line's own.
