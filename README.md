# ormaos-examples

Example programs for [Ormaos](https://github.com/ormaos/ormaos-python).

Ormaos records and shows what happened inside your Python execution — the runtime context for your agent and for you.

## Examples

| Folder | What it is |
|---|---|
| [`order-sync/`](order-sync/) | a scheduled job that syncs orders from a sales system into an inventory (CSV or a local HTTP API in, SQLite out) |
| [`freight-quote/`](freight-quote/) | a scheduled job that asks a carrier's API for the freight of tomorrow's shipments and writes the quotes (a local HTTP API in, SQLite out) |
| [`use-cases/`](use-cases/) | seven small programs, one per kind of developer (web backend, data pipeline, notebook, ML training, RL environment, AI app, a change made by an agent), each with one recorded execution and factual questions about what happened in it |

## A run that already happened

`scenarios/morning_after.py` builds, in a new folder, the state in which `order-sync` is found on the morning after a night run: the job ran from cron and printed `sync finished: OK`, the sales system has moved on to today's orders, and the stock of some products does not match the warehouse count.

```bash
python3 scenarios/morning_after.py /tmp/order-sync-morning            # nothing recorded
python3 scenarios/morning_after.py /tmp/order-sync-recorded --record  # last night's run recorded with Ormaos
```

With `--record` the folder gets a `.venv` with Ormaos, and last night's recording is in its `.ormaos/`; read it with `.venv/bin/ormaos show last`. `--ormaos PATH` installs from a checkout of `ormaos-python` instead of GitHub.

`scenarios/two_nights.py` does the same for `freight-quote`, with two night runs: the night before last the carrier answered every call; last night the job printed `quotes finished: OK`, and this morning some of its quotes are lower than what the carrier charged. The quotes of the night before last are gone: each run replaces them.

```bash
python3 scenarios/two_nights.py /tmp/freight-quote-morning            # nothing recorded
python3 scenarios/two_nights.py /tmp/freight-quote-recorded --record  # both nights recorded with Ormaos
```

With `--record` the two recordings are `r1` and `r2` in the folder's `.ormaos/`; compare them with `.venv/bin/ormaos diff r1 r2`.

[`scenarios/README.md`](scenarios/README.md) says what each scenario plays, what it leaves in the folder, and its options.

## The benchmark

[`agent-bench/`](agent-bench/) measures whether the change a coding agent makes to a program passes a hidden check more often with an Ormaos recording of the run than with nothing, or with a raw trace: eight small jobs, each a program whose behaviour differs from its README in one way, three arms, a hidden check per job. Its README says how to build and run it.

## The demo page

[`docs/`](docs/) is the demo page, published at <https://ormaos.com/demo/>: a first screen with what the recorded run of order-sync did, three numbers, a button that copies the prompt to onboard a coding agent (fetched from <https://docs.ormaos.com/onboard.txt> at build time) and the public sentence, a terminal to try in the browser (the two jobs recorded, every command of a `next:` line a button, and a suggested path of four of them), run 1 of a coding agent without and with the recording, three situations from the benchmark (score, tokens and wall time with static context, a raw trace and an Ormaos recording), how to install and try it, the numbers of the knows2 benchmark, answers to "Will it work on my code?" (overhead, recording size, values, threads and subprocesses, where it does not work), and what does not exist yet. [`site/demo/build.py`](site/demo/build.py) writes it, `docs/index.html` and `docs/terminal.json`, from real runs of ormaos-python at a pinned commit and from the results files; nothing in the two files is edited by hand, and CI runs the build with `--check`. [`docs/README.md`](docs/README.md) says how the page is built and deployed. [`docs/benchmarks/`](docs/benchmarks/) holds the benchmark pages, written from the results files by [`site/benchmarks/build.py`](site/benchmarks/build.py). The overview compares static context (the folder) with runtime context (a raw trace, an Ormaos recording): one case, what changes and what it costs (score against tokens per right answer), the tasks in two groups, every answer of the Ormaos arms that was not right, what an agent could have used besides the folder and the control for each, and the method as a diagram. A results folder of another agent or model is added to these sections by the build, with no change to it; with two agents, "The model or the context?" shows the arms of each side by side, and nothing adds up the runs of two agents.

[`deploy/ormaos-demo-proxy/`](deploy/ormaos-demo-proxy/) is the Cloudflare Worker that serves these pages at `ormaos.com/demo*` and `ormaos.com/benchmarks*`: its source, its routes and how it is deployed.

Each example is self-contained and uses only the Python standard library. Its README says how to run it and how to record a run with Ormaos.

## License

Apache 2.0. See [LICENSE](LICENSE).
