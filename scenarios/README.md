# Scenarios

Two scripts that build, in a new folder, the state in which one of the demo jobs is found on a morning. Each plays everything around the job: the system that hands over the input, cron, and the people who send a file the next day. The folder is the job as installed on a server: the code, the README and `data/`, without `seed/` and `reset.sh`.

Both need Python 3.12 or newer and nothing else; with `--record` they also need the network, to install Ormaos. The folder must not exist yet.

## `morning_after.py`: order-sync, one night

```bash
python3 scenarios/morning_after.py /tmp/order-sync-morning            # nothing recorded
python3 scenarios/morning_after.py /tmp/order-sync-recorded --record  # last night's run recorded with Ormaos
```

What it plays:

1. the night before last: the sales system hands over a batch of orders, all well formed, and the job runs;
2. last night: a batch in which some orders carry a SKU in another format (lowercase, or padded); the job runs and prints `sync finished: OK`;
3. this morning: the sales system has only today's orders, and the warehouse has put its count in `data/count.csv`.

What it prints, and leaves in the folder:

```text
morning after: /tmp/order-sync-morning
last night: 26 orders handed over, 5 skipped
stock that differs from the count: HDS-0402, KBD-0101, MON-0201
recorded: no
```

- `data/cron.log`: one line per night, with the exit code and what the job printed;
- `data/inventory.db`: the stock after both nights;
- `data/orders.csv`: today's orders; last night's are nowhere in the folder;
- `data/count.csv`: the warehouse count. In the folder, `python3 inventory.py --count data/count.csv` shows it next to the stock.

With `--record` the folder also has `.venv/` with Ormaos, and last night's run is `r1` in `.ormaos/`: `.venv/bin/ormaos show r1`.

## `two_nights.py`: freight-quote, two nights

```bash
python3 scenarios/two_nights.py /tmp/freight-quote-morning            # nothing recorded
python3 scenarios/two_nights.py /tmp/freight-quote-recorded --record  # both nights recorded with Ormaos
```

What it plays:

1. the night before last: the carrier answers every call of the job;
2. last night: other systems have used most of the account's calls for the day when the job starts, and the carrier answers the rest with 429; the job prints `quotes finished: OK`;
3. this morning: a new day at the carrier, the dispatch list is today's, and the bookings desk has put what the carrier charged for last night's shipments in `data/booked.csv`.

What it prints, and leaves in the folder:

```text
morning after: /tmp/freight-quote-morning
last night: 26 shipments quoted, 17 not at what the carrier charged
recorded: no
```

- `data/cron.log`: one line per night;
- `data/quotes.db`: last night's quotes; those of the night before last are gone, because each run replaces them;
- `data/shipments.csv` and `data/carrier.json`: today's dispatch list and the carrier's state of today;
- `data/booked.csv`: what the carrier charged. In the folder, `python3 quotes.py --booked data/booked.csv` shows it next to the quotes.

With `--record` the night before last is `r1` and last night is `r2` in `.ormaos/`: `.venv/bin/ormaos diff r1 r2`.

## Options of both

| Option | What it does |
|---|---|
| `--record` | makes `.venv/` in the folder, installs Ormaos there, runs the job with `.venv/bin/python` and records it with `ormaos run` |
| `--ormaos SOURCE` | what pip installs with `--record`: a path of a checkout, or the default, `git+https://github.com/ormaos/ormaos-python` |
| `--from SOURCE` | the folder of the job to copy; the default is `../order-sync` or `../freight-quote` |

## Who uses them

- CI builds both folders without `--record` and checks them with `.github/scripts/check_morning_after.py` and `check_two_nights.py`.
- [`site/demo/build.py`](../site/demo/build.py) plays the two nights of `two_nights.py` for the freight-quote tab of the demo page.
- The `order-sync` case of [`agent-bench/`](../agent-bench) plays the nights of `morning_after.py`.

## `casts/`

Scripts that type commands in a terminal for an `asciinema rec` recording. `home.sh` is the script of the recording on the home page of ormaos.com; [`docs/README.md`](../docs/README.md) says how it is recorded. The others (`human.sh`, `diff.sh`, `agent.sh` with `isolated.sh` and `render.py`) made the recordings that an earlier demo page played; no page plays them today. The header of each script says in which folder to run it.
