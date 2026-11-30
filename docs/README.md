# The demo page

`index.html` is the whole page, and `terminal.json` is what its terminal reads. Both are written by [`site/demo/build.py`](../site/demo/build.py); nothing in them is edited by hand. The page loads no script from another site. It is published at <https://ormaos.com/demo/>. `404.html` is what any other address below it answers.

```bash
python3 site/demo/build.py            # write docs/index.html and docs/terminal.json
python3 site/demo/build.py --measure  # the same, and time the three install commands again
python3 site/demo/build.py --check    # exit 1 if the two files are not what a fresh build writes
python3 site/benchmarks/build.py      # after it: the benchmark pages take their style and header from index.html
```

What the build does:

- **The terminal.** It copies `order-sync` and `freight-quote` to a new folder outside the repository, installs ormaos-python at the commit pinned in the build (`ORMAOS_COMMIT`) in a `.venv` of each copy, and records the jobs: order-sync once after `./reset.sh` and once more with `--path job.py:sync_orders`; freight-quote on the two nights of [`scenarios/two_nights.py`](../scenarios/two_nights.py). Then it runs every command of a `next:` line, breadth first, up to 60 reading commands per job, and writes each command with what it printed to `terminal.json`. The page shows one screen at a time, with a button for every `next:` command that was run, a back button and the list of commands seen. Without JavaScript, or when `terminal.json` cannot be read, the page shows every command with its output, closed until asked for: that list is in the HTML.
- **The first screen.** The title has the number of orders the first run of order-sync skipped: the warnings `ormaos logs` shows, one per swallowed exception, and the build fails when the two counts differ or when the job printed more than `sync finished: OK`. The three large numbers are the exceptions that run swallowed, the right answers of run 1 of `none` and of `ormaos`, and the sum of the measured seconds. `VIDEO` at the top of the build is empty; with an address, the page has a "Watch the 3-minute video" link next to the buttons, and no player.
- **Onboard your agent.** The third button of the first screen copies the prompt that the build fetches from <https://docs.ormaos.com/onboard.txt> and embeds under "See the prompt", which opens without JavaScript; without JavaScript the button is hidden. `--check` fetches it again and fails when the page holds another text.
- **The suggested path.** Four commands above the terminal, in `path` of each job in `terminal.json`: for order-sync, the first command of the run's `next:` line and then the `logs` and the `io` of the same `next:` line; for freight-quote, `ormaos diff r1 r2`. The build fails when what one of them printed no longer has what the page says it shows. A step is marked once its screen was opened, by any button.
- **What differs between two runs** is written as `…`: durations, times of day, sizes and port numbers. The folder of the build is written as `/tmp/demo` and the folder of Python's standard library as `/usr/lib/python3.N`.
- **The agent.** Run 1 of `none` and of `ormaos` on order-sync, from the most recent complete knows2 run of the harness: the two scores, the commands (the first 90 characters of each, whole when opened, with the calls of `ormaos` marked in the `ormaos` column), how each answer was graded, and the agent's own words on the answers it gave as null. The numbers of that run and the sentence about overlapping intervals come from the same files, through the functions of `site/benchmarks/build.py`.
- **Three situations.** For order-sync, data-pipeline and freight-quote: the mean score, the median tokens and the median wall time of the `none`, `raw` and `ormaos` arms of that run, and one sentence written from those numbers.
- **"Will it work on my code?"** The overhead is read from `site/benchmarks/overhead/RESULTS.md`, the sizes of the recordings from the `build.json` of the run, and the other answers quote the README of ormaos-python at the pinned commit (`readme` in `terminal.json`); the build fails when a quoted sentence is no longer there.
- **The three commands, what Python is needed and the "Not yet" list** come from the README of ormaos-python at the pinned commit (the installed package holds it). What the third command prints is the first screen of the terminal.
- **The time the three commands took** is measured only with `--measure`: the build runs them as written, in a new folder, and fails if the third does not print what the page says. A build without `--measure` keeps the last measurement.

The style, the header, the footer and the scripts are in [`site/demo/page.html`](../site/demo/page.html); the first `<style>` block is the one the benchmark pages take.

`--check` needs the Python version that built the committed files (`python` in `terminal.json`): addresses and counts depend on it. CI runs it on the Python of its Ubuntu image, `/usr/bin/python3`, which is the one that built them. One thing differs between two recordings of the same job: among the repeated I/O that `ormaos show` lists, groups with the same count come in an order that follows the times of that run, and only the first five are shown; `--check` leaves those lines out of its comparison. The build needs git, the network (GitHub, and docs.ormaos.com for the prompt), and a temporary folder outside any git repository (set `TMPDIR` if yours is inside one).

To move to a newer ormaos-python: change `ORMAOS_COMMIT`, run the build with `--measure`, then the benchmark build. [`check_docs.py`](../.github/scripts/check_docs.py) also runs in CI: every screen of `terminal.json` is on the page as text, every button and every step of the suggested path leads to a screen that exists, and the page loads nothing from another site.

## The benchmark pages

`benchmarks/` holds the benchmark pages, meant for `https://ormaos.com/benchmarks/`: an index, one page per benchmark, each page also as Markdown at the sibling path (`benchmarks.md` for the index, `benchmarks/knows2.md` for `benchmarks/knows2/`, and so on), and `llms.txt`. They are written by [`site/benchmarks/build.py`](../site/benchmarks/build.py) from the results files of [`agent-bench/`](../agent-bench) and from [`site/benchmarks/overhead/RESULTS.md`](../site/benchmarks/overhead/RESULTS.md), a copy of the overhead results of ormaos-python; nothing in `benchmarks/` is edited by hand. Run the build again after a change to a results file, to the build, or to the style, header or footer of `index.html`, which the pages take from it:

```bash
python3 site/benchmarks/build.py
```

Besides the index and one page per benchmark, there is one page per situation, `benchmarks/cases/<benchmark>-<name>/` (the executions of knows2 and the programs of fix): what happened, what the agent was given, run 1 of each arm side by side from its stream, and every run. The build reads every results folder of a benchmark whose `results.jsonl` is committed, oldest first; the benchmark's own page describes the first, and the situation pages and the overview show every folder on its own, one group per results folder and agent (command line, model and effort, from each record), labelled with its environment: no number adds up two groups. A new results folder needs no change to the build, but it must be committed: `agent-bench/knows2/.gitignore` ignores `results/*` except the folders it names.

The runs of knows2 made by `agent-bench/harness` (`agent-bench/harness/results/knows2/<agent>-<model>/<time>/`) are read too, from their `results.jsonl` and their `events/`. The build fails when one of them no longer fits its run: its expectations file changed after the run started, a planned run has no result, or its `report.md` is not what its files say. The headline and the charts of the overview, and the knows2 page, come from the most recent complete run made by the harness when there is one, otherwise from the first results folder of `agent-bench/knows2`; each page names the run and its environment ("controlled: container, network limited to the model host" or "earlier: bubblewrap, network open"), and the knows2 page lists every run, puts the runs side by side in one table, and, for a run of the harness, shows its expectations verbatim with each line checked where it is a number, what the proxy refused, and the tokens and cost per arm. A folder with `TEST.md` (a test of the harness) and a batch with a run still without a result are not shown.

CI runs it with `--check`, which fails when `benchmarks/` or `benchmarks.md` is not what a fresh build writes. `--overhead ../ormaos-python` first takes `bench/RESULTS.md` again from a checkout of ormaos-python, with the commit that last changed it. The build names the commit that added each results file, so it needs the full git history.

The headline sentence of the overview is written by `knows2_sentence` of `site/benchmarks/build.py` from the records of that run (the agent, the executions, the runs, the right answers per arm); the "Measured" section of the demo page shows the same sentence. The overhead page names the commit of ormaos-python that was measured, as the results file states it, and shows one run: the most recent `bench/RESULTS.md` taken with `--overhead`.

The pages link to each other with absolute paths under `/benchmarks/`. On ormaos.com, `ormaos-demo-proxy` passes `ormaos.com/benchmarks*` to this Pages project with the path kept, as it does for `/demo`.

## Looking at it locally

```bash
python3 -m http.server -d docs
```

Then open the address it prints, and `/benchmarks/` below it for the benchmark pages. Opened straight from the file system (`docs/index.html`), the page shows the list of every command with its output in place of the terminal: a browser does not let a page opened from a file read the file next to it.

## How it is deployed

The site is a Cloudflare Pages project named `ormaos-demo`, connected to this repository:

- production branch `main`, no build command, output directory `docs`: what is served is exactly the content of this folder at the commit that was deployed;
- only `main` is deployed; other branches and pull requests are not;
- every push to `main` starts a deployment: the workflow [`deploy-demo.yml`](../.github/workflows/deploy-demo.yml) calls the project's deploy hook, whose address is the repository secret `DEMO_DEPLOY_HOOK`. It is live in under a minute.

Visitors read it at `https://ormaos.com/demo/`. A small Worker, `ormaos-demo-proxy`, on the routes `ormaos.com/demo*` and `ormaos.com/benchmarks*`, passes each request to the Pages project; its source and how it is deployed are in [`deploy/ormaos-demo-proxy/`](../deploy/ormaos-demo-proxy/). Every path in `index.html` is relative, so the page works below `/demo/` as it does at the root of a local server. `https://demo.ormaos.com` redirects to `https://ormaos.com/demo/` (a redirect rule in the `ormaos.com` zone).

**To check what is served** after a push:

```bash
curl -s https://ormaos.com/demo/ | sha256sum; sha256sum docs/index.html
```

The two sums are the same. The deployments and their logs are in the Cloudflare dashboard, Workers & Pages, `ormaos-demo`; "Create deployment" there, branch `main`, starts one by hand.

## The recording of the home page

This page plays no recording. The one the home page of ormaos.com plays, `casts/home.cast` in the site's repository, is recorded by `tools/record_home.py` in that repository.
