# AGENTS.md — ormaos-examples

## What this repository is

Example programs for Ormaos, and the hackathon demo page (in `docs/`, published at ormaos.com/demo with Cloudflare Pages). Public, Apache 2.0. Ormaos itself lives in the sibling repository `ormaos-python`; install it with `pip install -e ../ormaos-python`.

## The demo app: `order-sync/`

A scheduled Python job that syncs orders from a sales system into an inventory.

- **Input:** orders from a local CSV, or a fake local HTTP API (standard library `http.server`, started by the script).
- **Output:** stock levels in a local SQLite database.
- **The bug, on purpose:** a `try/except Exception: log.warning(...); continue` swallows a SKU format error (for example a lowercase or padded SKU) in some orders. The job prints "sync finished: OK" and exits 0, and the inventory is wrong for those SKUs.
- **Realistic, small:** 4 to 6 modules (`fetch`, `parse`, `validate`, `inventory`, `job`), about 450 lines, with a README that describes it as a normal job, not as a bug.
- A `reset.sh` that rebuilds the database and the input, so every run starts the same.
- Other code paths that also change stock and are correct: the guard against an order applied twice, back-orders, pack units. Nothing in `order-sync/` says where the bug is.
- `scenarios/morning_after.py` builds, in a new folder, the state on the morning after a night run that cannot be repeated (the sales system has moved on; nothing was logged); with `--record`, last night's run is recorded with Ormaos.

**Written only for the demo.** It must not resemble any other bug collection.

## The second demo app: `freight-quote/`

A scheduled Python job that quotes the freight of tomorrow's shipments.

- **Input:** a dispatch list (CSV) and a carrier's rate API: a fake local HTTP API (standard library `http.server`, started by the script), whose state is one JSON file.
- **Output:** one quote per shipment in a local SQLite database; each run replaces them.
- **The bug, on purpose:** when the carrier refuses a call (429: the account's calls for the day are used up), a `try/except Exception: log.warning(...)` prices the shipment from the contract rate card, `ratecard.csv`, which is older and lower than the carrier's tariff. The job prints "quotes finished: OK" and exits 0, and those quotes are too low.
- Standard library only, five modules (`job`, `shipments`, `carrier`, `ratecard`, `quotes`), with a README that describes it as a normal job and a `reset.sh`.
- Other code paths that also change a price and are correct: the volume weight, the half-kilo rounding, the express factor, the minimum charge. Nothing in `freight-quote/` says where the bug is.
- `scenarios/two_nights.py` builds, in a new folder, the morning after a good night and a bad night; with `--record`, both runs are recorded with Ormaos (`r1`, `r2`), for `ormaos diff`.

`scenarios/README.md` says what each scenario plays and how to run it; keep it in step with the two scripts.

## One program per kind of developer: `use-cases/`

Seven small programs: `web-backend` (FastAPI, SQLite), `data-pipeline` (pandas), `notebook` (Jupyter, nbclient), `ml-training` (PyTorch on CPU), `rl-env`, `ai-app` (a local stand-in for a model API) and `agent-change` (a repository and a change an agent made).

- Each is a normal program with a README that presents it as one, the standard library plus only the library its kind needs, runnable from a copy of its folder.
- Each has one execution in which something happened that its output does not say. `scenario.py` records it with Ormaos; `questions.json` has 5 to 8 factual questions about what happened, and `demo.txt` one `ormaos` command with its output.
- The answer of every question is computed by an independent oracle in `scenario.py` (a second execution under `sys.settrace`, counters), never by reading the recording. `scenario.py <folder> --check` compares with the committed answers; CI runs it.
- The questions ask what happened, not whether it should have: Ormaos shows, the reader decides.
- The committed `demo.txt` files are written with Python 3.14; the address of a call depends on the Python version, and `use-cases/README.md` says so.

## The demo page: `docs/`

A static page that shows, without installing anything:
- a first screen, at 1440 and at 390 pixels wide: a title with the number of orders the recorded run of order-sync skipped, the problem in three lines, three large numbers (the exceptions that run swallowed, the right answers of run 1 without and with the recording, the seconds the three install commands took), three buttons and the public sentence. The third button, "Onboard your agent", copies the prompt of https://docs.ormaos.com/onboard.txt, which the build fetches and embeds; "See the prompt" under it shows the whole text without JavaScript, and `--check` fails when the embedded text differs from that address. `VIDEO` in the build is the address of the video; with one, a line that links to it is next to the buttons;
- a terminal to try in the browser, one tab per demo job: it starts with `ormaos run -- python job.py` and its output, and every command of a `next:` line is a button that shows what that command printed. Above it, a suggested path of four of those commands, taken from the `next:` lines by the build;
- run 1 of a coding agent on order-sync without and with the recording, from the results of the knows2 benchmark: the two scores, each command as its first 90 characters (whole when opened), the agent's own words;
- three situations from the benchmark (order-sync, data-pipeline, freight-quote): the mean score, the median tokens and the median wall time with static context, a raw trace and an Ormaos recording, one sentence of numbers each, and the median tokens of the Ormaos arm against static context, with a link to the cost section of the benchmark pages;
- how to try it, in three commands, with what they print;
- the numbers of knows2, and under the headline one line per other agent with a controlled run: its right answers and cost with a recording, next to the headline's agent with only the folder;
- "Will it work on my code?": short answers, each measured (the overhead results, the sizes of the benchmark's recordings) or quoted from the README of ormaos-python at the pinned commit, with a link to the docs. The build fails when the README no longer has a sentence the page quotes;
- what does not exist yet.

`site/demo/build.py` writes `docs/index.html` and `docs/terminal.json` from `site/demo/page.html` (the style, the header, the footer and the scripts), from real runs of ormaos-python at the commit pinned in the build, and from the results files. Never edit the two files in `docs/` by hand, and never type an output: change the build or the template and run it again. CI runs it with `--check`. The benchmark pages take their style, header and footer from `docs/index.html`, so run `python3 site/benchmarks/build.py` after it.

## The benchmark pages: `docs/benchmarks/`

`site/benchmarks/build.py` writes them, with a Markdown copy of each, from the results files; its docstring lists the files. Never edit them by hand. CI runs it with `--check`.

- Two words on every page: static context (the folder: the code and what the execution left) and runtime context (a raw trace, an Ormaos recording). The arms keep their names.
- The overview has, from the controlled runs: one case as a table and what the agent with static context wrote; "What changes, and what it costs" (mean score against tokens per right answer, overall and per task, then a table); three questions answered yes, no or sometimes by a rule written on the page; the tasks in two groups by the score of the static-context arm; every null and wrong answer of the Ormaos arms with the agent's words; what an agent could have used besides the folder, and the control for each; the method as a diagram.
- Every word that depends on a number (yes / no / sometimes, fewer / more, the group of a task) is computed from the results. Each chart is inline SVG followed by a table of the same numbers.
- One results folder per agent and model, never added up: a new folder under `agent-bench/harness/results/knows2/` becomes one more point, column or row, with no change to the build.
- The headline, the knows2 page and the demo page describe the most recent complete run of `HEADLINE_FOLDER` (in the build). With a second agent, the overview has "The model or the context?" right under the headline (mean score per arm of each agent with intervals, one agent's `ormaos` arm next to another's `none` arm, `ormaos` next to `raw` within each agent, the lines of each run's expectations that did not hold, and any run far from the others of its task and arm), and the knows2 page has one section per other agent, with its expectations verbatim and each line marked held or did not hold.
- A results folder is committed as the harness wrote it, except `.git/` inside the `agent-change` work folders.

## The Worker in front of the pages: `deploy/ormaos-demo-proxy/`

`index.js` is the source of the Cloudflare Worker `ormaos-demo-proxy`, on the routes `ormaos.com/demo*` and `ormaos.com/benchmarks*`; it passes each request to the Pages project that publishes `docs/`. It is a byte-for-byte copy of the file in the site's repository and is deployed by hand; its README has the routes and the command. Change it in both places or in neither.

## Rules

- No secrets in any file. No tracking scripts, no analytics, no third-party scripts. A page that plays an asciinema recording may load the asciinema player from a pinned CDN version; no page does today.
- Describe Ormaos only with the public sentence: "Ormaos records and shows what happened inside your Python execution — the runtime context for your agent and for you." No numbers that were not measured. No future plans.
- Text a reader of the project sees (the top README, the prose of `agent-bench/README.md`, every page built by `site/`) describes and does not judge: a case of the `fix` benchmark is a program whose behaviour differs from its README. The benchmark name `fix`, the folder `agent-bench/bugs/`, metric names (`fixed`, right / null / wrong), task texts quoted verbatim and committed results files stay as they are.
- Never `push --force`, never publish anywhere, never delete outside the repository.
- Small commits in English, imperative mood.

## Done means documented

- A change is done only when every document it affects is updated in the same push: this repository's `README.md` and `AGENTS.md`, and the pages of https://docs.ormaos.com that describe it.
- The docs live in `ormaos/docs` (`content/`). For a change here, the docs need `sources.json` bumped to the new commit and `python3 scripts/generate.py` run, then `python3 scripts/generate.py --check`.
- When the doc to update is in another repository than the one being changed, the report of the session says which page needs which change.
