#!/usr/bin/env python3
"""Build the demo page: docs/index.html and docs/terminal.json.

    python3 site/demo/build.py            # write both
    python3 site/demo/build.py --measure  # also time the three install commands again
    python3 site/demo/build.py --check    # exit 1 if they are not what a fresh build writes

Nothing on the page is typed where it can be produced:

- The terminal. Ormaos is installed from ormaos-python at the commit pinned
  below, in a virtual environment of a fresh copy of each job. The job is
  recorded there, and every command of a `next:` line is run, breadth first,
  up to LIMIT commands per job. Each command and what it printed go to
  docs/terminal.json, which the page reads; the page also holds every output
  as plain HTML, for a reader without JavaScript.
- What a coding agent did: run 1 of `none` and of `ormaos` on order-sync,
  from the results files of the most recent controlled knows2 run, read with
  the functions of site/benchmarks/build.py. The numbers of that run too.
- The top of the page: the title has the number of orders the recorded run
  of order-sync skipped, and the three large numbers are the exceptions that
  run swallowed, the right answers of run 1 of each of the two arms, and the
  time the three install commands took.
- The suggested path above the terminal: its commands are taken from the
  `next:` lines of the recording, and the build fails when what one of them
  printed no longer has what the page says it shows.
- Under the headline of "Measured", one line per other agent with a
  controlled run: its right answers and cost with a recording, next to those
  of the headline's agent with only the folder.
- The three situations from the benchmark: scores, tokens and wall times of
  the same controlled run, and the sentence of each from those numbers.
- "Will it work on my code?": the overhead from
  site/benchmarks/overhead/RESULTS.md, the sizes from the benchmark's
  build.json, and sentences of the README of ormaos-python at the pinned
  commit (README_SAYS); the build fails when one of them is gone.
- The three install commands and the "Not yet" list: from the README of
  ormaos-python at the pinned commit (the package's metadata holds it).
- The prompt of "Onboard your agent": fetched from ONBOARD at every build;
  --check fails when the prompt in docs/index.html differs from it.

What differs from one run to the next is written as "…": durations, times of
day, sizes and port numbers. The folder of the build is written as
/tmp/demo and the folder of Python's standard library as /usr/lib/python3.N,
wherever they are. Addresses and counts depend on the Python version, so --check
needs the Python version that made the committed files.

One thing still differs between two recordings of the same job: among the
repeated I/O that `ormaos show` lists, groups with the same count come in an
order that follows the times of that run, and only the first five are shown.
--check leaves those lines out of the comparison, and compares the page with
the page that the committed terminal.json gives.

The time the three commands took is measured only with --measure, on the
machine that builds, and is kept as it is by a build without it.

Standard library only. Needs git, the network (pip installs from GitHub, the
prompt is on docs.ormaos.com) and
the full history of this repository (the benchmark results name commits).
"""

import argparse
import datetime
import html
import importlib.util
import json
import os
import platform
import re
import shlex
import shutil
import subprocess
import sys
import sysconfig
import tempfile
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
DOCS = REPO / "docs"
PAGE = DOCS / "index.html"
DATA = DOCS / "terminal.json"
TEMPLATE = HERE / "page.html"

ORMAOS = "https://github.com/ormaos/ormaos-python"
ORMAOS_COMMIT = "e918dcbe13136796f701ca9f6dbc5940342ac9f3"
EXAMPLES = "https://github.com/ormaos/ormaos-examples"
SITE = "https://ormaos.com"
SENTENCE = ("Ormaos records and shows what happened inside your Python execution — "
            "the runtime context for your agent and for you.")
VIDEO = "https://youtu.be/Hou9Xl8EF84"  # the address of the 3-minute video: with one, the top of the page has a line that links to it
LIMIT = 60  # reading commands per job
SITUATIONS = ("order-sync", "data-pipeline", "freight-quote")  # the three situations the page shows
DOCS_SITE = "https://docs.ormaos.com"
ONBOARD = f"{DOCS_SITE}/onboard.txt"  # the prompt that onboards a coding agent
SHOWN_AS = "/tmp/demo"  # how the folder of the build is written
STDLIB = "/usr/lib/python{}.{}".format(*sys.version_info)  # and that of Python's standard library
READING = ("show", "tree", "exceptions", "path", "io", "logs", "diff", "list", "status", "guide")


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


# ---------------------------------------------------------------- the terminal


def normalized(text, work):
    """What a command printed, with what differs between two runs of the
    build written as "…"."""
    text = text.replace(str(work), SHOWN_AS).replace(sysconfig.get_path("stdlib"), STDLIB)
    text = re.sub(r"\d{4}-\d\d-\d\d[ T]\d\d:\d\d:\d\d", "…", text)
    text = re.sub(r"(?<![\w.:\[])\d+(?:\.\d+)?(?:ns|us|ms|s)\b", "…", text)
    text = re.sub(r"(?<![\w.:\[])\d+(?:\.\d+)? (?:B|kB|MB|GB)\b", "…", text)
    text = re.sub(r"(127\.0\.0\.1|localhost):\d+", r"\1:…", text)
    return "\n".join(line.rstrip() for line in text.rstrip("\n").splitlines())


def next_of(output):
    """The commands of the `next:` line an answer ends with."""
    lines = output.splitlines()
    found = re.search(r"(?:^|[ ,])next: (.+)$", lines[-1]) if lines else None
    commands = found.group(1).split(" | ") if found else []
    return [c for c in commands if c.startswith("ormaos ")]


class Folder:
    """A fresh copy of a job outside the repository, with Ormaos installed
    in its .venv. Commands run there as a visitor would type them, with
    .venv/bin first on the PATH."""

    def __init__(self, name, work):
        self.name, self.work, self.path = name, work, work / name
        tracked = subprocess.run(["git", "-C", str(REPO), "ls-files", "--", name], capture_output=True, text=True,
                                 check=True).stdout.splitlines()
        for file in tracked:
            target = work / file
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(REPO / file, target)
        self.env = {"PATH": f"{self.path}/.venv/bin:/usr/local/bin:/usr/bin:/bin", "HOME": str(work),
                    "LANG": "C.UTF-8"}

    def install(self):
        subprocess.run([sys.executable, "-m", "venv", str(self.path / ".venv")], check=True)
        subprocess.run([str(self.path / ".venv" / "bin" / "python"), "-m", "pip", "install", "--quiet",
                        "--disable-pip-version-check", f"git+{ORMAOS}@{ORMAOS_COMMIT}"], check=True)

    def run(self, command):
        """{"cmd", "out", "exit", "next"} of one command."""
        done = subprocess.run(shlex.split(command), cwd=self.path, env=self.env, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, text=True, check=False)
        out = normalized(done.stdout, self.work)
        return {"cmd": command, "out": out, "exit": done.returncode, "next": next_of(out)}

    def python(self, code):
        done = subprocess.run([str(self.path / ".venv" / "bin" / "python"), "-c", code], capture_output=True,
                              text=True, check=True)
        return done.stdout


def walk(folder, start, also):
    """The nodes of a job's terminal. `start` are the steps of the first
    screen, already run; `also` are commands a visitor can start from that no
    `next:` line of the first screen leads to (each a step already run, or a
    reading command). Every command of a `next:` line is run, breadth first,
    until LIMIT reading commands were run."""
    nodes = [{"id": "start", "steps": start}]
    by_command = {}
    queue = []

    def add(step):
        node = {"id": f"n{len(nodes)}", "steps": [step]}
        nodes.append(node)
        by_command[step["cmd"]] = node["id"]
        queue.extend(step["next"])

    for step in start:
        queue.extend(step["next"])
    read = 0
    for entry in also:
        if isinstance(entry, dict):
            add(entry)
        else:
            add(folder.run(entry))
            read += 1
    while queue and read < LIMIT:
        command = queue.pop(0)
        words = command.split()
        if command in by_command or words[:1] != ["ormaos"] or len(words) < 2 or words[1] not in READING:
            continue
        add(folder.run(command))
        read += 1
    left = sorted({c for node in nodes for step in node["steps"] for c in step["next"] if c not in by_command})
    return nodes, by_command, [nodes[i]["id"] for i in range(1, len(also) + 1)], left


def order_sync(work):
    folder = Folder("order-sync", work)
    folder.install()
    reset = folder.run("./reset.sh")
    first = folder.run("ormaos run -- python job.py")
    again = folder.run("ormaos run --path job.py:sync_orders -- python job.py")
    for step in (reset, first, again):
        if step["exit"]:
            raise SystemExit(f"order-sync: {step['cmd']} exited with {step['exit']}:\n{step['out']}")
    nodes, index, also, left = walk(folder, [first], [again, "ormaos path r2:e1", "ormaos list"])
    printed = [line for line in first["out"].splitlines() if not line.startswith("ormaos: ")]
    swallowed = re.search(r"\((\d+) swallowed\)", first["out"])
    if printed != ["sync finished: OK"] or not swallowed:
        raise SystemExit(f"order-sync: the first run no longer prints only OK, with swallowed exceptions:\n{first['out']}")
    out = {node["steps"][0]["cmd"]: node["steps"][0]["out"] for node in nodes[1:]}
    # The suggested path: the first command of the run's `next:` line, then
    # the `logs` and the `io` of the call that handled the exception.
    raised = first["next"][0] if first["next"] else ""
    if not raised.startswith("ormaos exceptions ") or raised not in index:
        raise SystemExit(f"order-sync: the run's `next:` line no longer starts with an exception: {first['next']}")
    after = next_of(out[raised])
    logs = next((c for c in after if c.startswith("ormaos logs ") and c in index), None)
    io = next((c for c in after if c.startswith("ormaos io ") and c in index), None)
    if not logs or not io:
        raise SystemExit(f"order-sync: {raised} no longer leads to `logs` and to `io`: {after}")
    skipped = re.search(r'^\s*(\d+)x WARNING \S+ "order %s skipped: %s"\s+dropped by the level', out[logs], re.M)
    shows = [(raised, "where it was raised and caught", ("raised at", "handled at"), out[raised]),
             (logs, "the warnings the level dropped", ("WARNING", "dropped by the level"), out[logs]),
             (io, "what reached the database", ("sqlite", "UPDATE stock"), out[io])]
    for command, what, words, text in shows:
        if not all(word in text for word in words):
            raise SystemExit(f"order-sync: {command} no longer shows {what}:\n{text}")
    if not skipped or skipped.group(1) != swallowed.group(1):
        raise SystemExit(f"order-sync: the skipped orders are no longer one warning per swallowed exception:\n{out[logs]}")
    scenario = {
        "id": "order-sync", "tab": "order-sync", "what": "inventory",
        "nodes": nodes, "index": index, "also": also, "left": left,
        "facts": {"reset": reset["out"], "second": again["cmd"], "said": printed[0],
                  "swallowed": int(swallowed.group(1)), "skipped": int(skipped.group(1))},
        "path": [{"cmd": command, "node": index[command], "what": what} for command, what, _, _ in shows],
    }
    return scenario, folder


def freight_quote(work):
    nights = load(REPO / "scenarios" / "two_nights.py", "two_nights")
    folder = Folder("freight-quote", work)
    folder.install()
    target = folder.path
    (target / "data").mkdir()
    shutil.copy(target / "seed" / "carrier.json", target / "data" / "carrier.json")
    made = folder.run("python quotes.py --db data/quotes.db --create")
    if made["exit"]:
        raise SystemExit(f"freight-quote: {made['cmd']} exited with {made['exit']}:\n{made['out']}")
    steps, calls = [], None
    for night, batch in (("night before last", nights.NIGHT_BEFORE_LAST), ("last night", nights.LAST_NIGHT)):
        nights.write_dispatch_list(target, nights.rows_of(batch))
        calls = nights.set_calls_used(target, nights.USED_BEFORE[night])["calls_per_day"]
        step = folder.run("ormaos run -- python job.py")
        if step["exit"] or not step["out"].startswith("quotes finished: OK"):
            raise SystemExit(f"freight-quote, {night}: the job did not finish OK:\n{step['out']}")
        steps.append(step)
    nodes, index, also, left = walk(folder, steps, ["ormaos diff r1 r2", "ormaos list"])
    diff = next(node["steps"][0]["out"] for node in nodes if node["id"] == index["ormaos diff r1 r2"])
    if not diff.startswith("r1 -> r2") or "none in r1" not in diff:
        raise SystemExit(f"freight-quote: ormaos diff r1 r2 no longer shows what only the second night has:\n{diff}")
    scenario = {
        "id": "freight-quote", "tab": "freight-quote", "what": "two nights",
        "nodes": nodes, "index": index, "also": also, "left": left,
        "facts": {"shipments": [len(nights.NIGHT_BEFORE_LAST), len(nights.LAST_NIGHT)],
                  "used": [nights.USED_BEFORE["night before last"], nights.USED_BEFORE["last night"]],
                  "calls_per_day": calls},
        "path": [{"cmd": "ormaos diff r1 r2", "node": index["ormaos diff r1 r2"], "what": "the two nights"}],
    }
    return scenario, folder


def readme_of(folder):
    """The README of ormaos-python at the pinned commit: the installed
    package's metadata holds it."""
    return folder.python("import importlib.metadata as m; print(m.metadata('ormaos').get_payload())")


def section_of(readme, title):
    found = re.search(rf"^## {re.escape(title)}\n(.*?)(?=^## |\Z)", readme, re.S | re.M)
    if not found:
        raise SystemExit(f"the README of ormaos-python has no section {title!r}")
    return found.group(1)


# What the FAQ of the page quotes from the README of ormaos-python at the
# pinned commit: (key, section, pattern). The build fails when one is gone.
README_SAYS = (
    ("worst", "Overhead", r"The CPU workload is the worst case: [^.]*\."),
    ("leaves", "How it works", r"(?<=\*\*Nothing leaves the machine\*\*: )[^\n]+"),
    ("values", "Values, only when you ask: `--values`", r"Without this option no value is recorded[^.]*\."),
    ("masked", "Values, only when you ask: `--values`", r"with what is likely a secret written as `\*\*\*`"),
    ("where", "What is recorded", r"Every call, exception, I/O event and logging record says[^.]*\."),
    ("children", "How it works", r"(?<=\*\*Child processes\*\* )are in the same recording"),
    ("libraries", "What is not recorded", r"(?<=\*\*)Calls inside the standard library and installed packages(?=\.\*\*)"),
    ("c_code", "Limitations", r"A file that is iterated .*? is read or written inside C code, so only its `open` is seen\."),
    ("limits", "Limitations", r"(?<=\*\*Limits per process\.\*\* )[^.]*\."),
    ("tested", "Limitations", r"Tested on Linux and macOS, in CI[^\n]*"),
    ("masking", "Limitations", r"(?<=With `--values`, )masking is by name and form: it can leave a secret"),
    ("servers", "Not yet", r"Web servers that start worker processes \([^)]*\)(?= in the compatibility matrix)"),
)


def readme_says(readme):
    out = {}
    for key, title, pattern in README_SAYS:
        found = re.search(pattern, section_of(readme, title))
        if not found:
            raise SystemExit(f"the README of ormaos-python no longer says, under {title!r}, what the FAQ quotes: "
                             f"{pattern}")
        out[key] = found.group(0)
    return out


def terminal():
    """Everything the build runs: the two jobs, and what it reads from the
    installed package."""
    work = Path(tempfile.mkdtemp(prefix="ormaos-demo-"))
    try:
        inside = subprocess.run(["git", "-C", str(work), "rev-parse", "--show-toplevel"], capture_output=True,
                                check=False)
        if inside.returncode == 0:
            raise SystemExit(f"{work} is inside a git repository: set TMPDIR to a folder outside one")
        first, folder = order_sync(work)
        second, _ = freight_quote(work)
        readme = readme_of(folder)
        line = folder.run("ormaos guide --agents-md")
        if line["exit"]:
            raise SystemExit(f"ormaos guide --agents-md exited with {line['exit']}:\n{line['out']}")
        version = folder.python("import importlib.metadata as m; print(m.version('ormaos'))").strip()
    finally:
        shutil.rmtree(work, ignore_errors=True)
    block = re.search(r"```bash\n(.*?)```", section_of(readme, "Try it in a minute"), re.S)
    commands = block.group(1).strip().splitlines()
    if len(commands) != 3:
        raise SystemExit('the README of ormaos-python no longer has three commands under "Try it in a minute"')
    not_yet = [line[2:] for line in section_of(readme, "Not yet").splitlines() if line.startswith("- ")]
    needs = re.search(r"^(Python [\d.]+ or newer)\.", section_of(readme, "Install").strip(), re.M)
    return {
        "ormaos": {"repository": ORMAOS, "commit": ORMAOS_COMMIT, "version": version},
        "python": platform.python_version(),
        "system": platform.system(),
        "limit": LIMIT,
        "shown_as": {"folder": SHOWN_AS, "stdlib": STDLIB, "differs": "…"},
        "install": {"needs": needs.group(1) if needs else "", "commands": commands,
                    "expected": first["facts"]["reset"] + "\n" + first["nodes"][0]["steps"][0]["out"]},
        "agents_md": line["out"],
        "not_yet": not_yet,
        "readme": readme_says(readme),
        "scenarios": [first, second],
    }


def measure(data):
    """Run the three commands of the README as they are written, in a new
    folder, and time each. The third must print what the page says it
    prints."""
    work = Path(tempfile.mkdtemp(prefix="ormaos-demo-"))
    env = {"PATH": "/usr/local/bin:/usr/bin:/bin", "HOME": str(work), "LANG": "C.UTF-8",
           "PIP_DISABLE_PIP_VERSION_CHECK": "1"}
    python = Path(sys.executable).parent
    env["PATH"] = f"{python}:{env['PATH']}"  # python3 is the Python of the build
    seconds, out = [], ""
    try:
        script = ""
        for command in data["install"]["commands"]:
            began = time.monotonic()
            done = subprocess.run(["sh", "-c", script + command], cwd=work, env=env, stdout=subprocess.PIPE,
                                  stderr=subprocess.STDOUT, text=True, check=False)
            seconds.append(round(time.monotonic() - began, 1))
            if done.returncode:
                raise SystemExit(f"{command} exited with {done.returncode}:\n{done.stdout}")
            out = done.stdout
            if command.startswith("git clone"):
                script = "cd " + shlex.quote(command.split(" && cd ")[1]) + " && "
        said = normalized(out, work)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    if said != data["install"]["expected"]:
        raise SystemExit("the three commands of the README did not print what the terminal's first screen has "
                         f"(main of ormaos-python is no longer the pinned commit?):\n{said}")
    return {"seconds": seconds, "date": datetime.date.today().isoformat(),
            "machine": f"{platform.system()} {platform.machine()}, Python {platform.python_version()}"}


# ---------------------------------------------------------------- the benchmark


def knows2():
    """Run 1 of `none` and of `ormaos` on order-sync in the most recent
    controlled knows2 run, and that run's numbers, from its results files."""
    bench = load(REPO / "site" / "benchmarks" / "build.py", "bench_build")
    bench.check_harness()
    h = bench.runners()
    earlier = [bench.KnowsRun(folder, bench.ARMS4, h) for folder in bench.results_folders(bench.KNOWS2)]
    controlled = [run for run in (bench.HarnessRun(folder, bench.ARMS4, h)
                                  for folder in bench.harness_folders(bench.HARNESS_KNOWS2))
                  if run.complete and not run.test]
    if not controlled:
        raise SystemExit("no complete knows2 run of the harness")
    k2 = bench.headline_run(controlled)
    sit = next(s for s in bench.knows2_situations(earlier + controlled, h, k2) if s.name == "order-sync")
    group = next(g for g in sit.groups if g.run is k2)

    def column(arm):
        r = sit.first_run(arm, group)
        cwd, steps = bench.steps_of(r)
        answers = [(q["id"], *bench.outcome_of(r, q["id"])) for q in sit.questions]
        nulls = [qid for qid, kind, _ in answers if kind == "null"]
        words = ""
        if nulls:
            said = k2.last_text(r) or ""
            parts = [x for x in re.split(r"\n\s*\n", said) if any(re.search(rf"\b{q}\b", x) for q in nulls)]
            words = "\n\n".join(parts) if parts else said
        return {"arm": arm, "run": r["run"], "score": r["score"], "tool_calls": r["tool_calls"],
                "seconds": r["wall_seconds"], "tokens": h.base.bench_run.tokens_of(r),
                "commands": [bench.shown_command(s, cwd) for s in steps], "answers": answers, "nulls": nulls,
                "words": words, "stream": bench.stream_url(r)}

    arms = {}
    for arm in k2.arms:
        low, high = k2.interval(arm)
        arms[arm] = {"runs": len(k2.of(arm)), "mean": k2.mean(arm), "low": low, "high": high,
                     **k2.outcome_counts(arm)}
    pairs = bench.overlapping({a: k2.interval(a) for a in k2.arms})
    # Another agent's most recent controlled run, next to the run above: its
    # `ormaos` arm and this run's `none` arm, each from its own results.
    latest = {run.folder.parent.name: run for run in controlled if run is not k2 and run.agents != k2.agents}
    others = []
    for run in latest.values():
        if not {"none", "ormaos"} <= set(run.arms) & set(k2.arms):
            continue
        a, b = run.outcome_counts("ormaos"), k2.outcome_counts("none")
        cost_a, cost_b = bench.total_cost(run, "ormaos"), bench.total_cost(k2, "none")
        if cost_a is None or cost_b is None:
            continue
        others.append(f"With {bench.joined(run.models)} on the same tasks ({run.date}): {a['right']} of "
                      f"{sum(a.values())} answers right with an Ormaos recording, for ${cost_a:.2f} over its "
                      f"{len(run.of('ormaos'))} runs; {bench.joined(k2.models)} with only the folder, above: "
                      f"{b['right']} of {sum(b.values())}, for ${cost_b:.2f} over its {len(k2.of('none'))}.")
    three = [a for a in ("none", "raw", "ormaos") if a in k2.arms]
    cases = []
    for name in SITUATIONS:
        if name not in k2.names:
            continue
        facts = {}
        for arm in three:
            records = k2.of(arm, name)
            facts[arm] = {"mean": k2.mean(arm, name), "tokens": k2.median(arm, "tokens", name),
                          "seconds": k2.median(arm, "wall_seconds", name),
                          "null": sum(1 for r in records for q in r["right"] if k2.outcome(r, q)[0] == "null"),
                          "asked": sum(len(r["right"]) for r in records)}
        cases.append({"name": name, "arms": facts, "runs": len(k2.of(three[0], name)),
                      "url": f"/benchmarks/cases/knows2-{name}/"})
    over = bench.Overhead()
    measured = re.match(r"[0-9a-f]{40}", over.facts.get("Commit of ormaos-python", ""))
    cpu, io = over.workloads[0], over.workloads[1]
    tasks = k2.built["tasks"]
    return {
        "others": others, "cases": cases, "tokens": {a: k2.median(a, "tokens") for a in three},
        "overhead": {"commit": measured.group(0) if measured else over.source["commit"], "runs": over.runs,
                     "cpu": (over.default(cpu[3])["ratio"], cpu[1]), "io": (over.default(io[3])["ratio"], io[1])},
        "sizes": {"recording": [tasks[n]["bytes_ormaos"] for n in k2.names],
                  "trace": [tasks[n]["trace_bytes"] for n in k2.names], "text": bench.size_text},
        "sentence": bench.knows2_sentence(k2), "not_right": bench.knows2_not_right(k2),
        "bench": bench, "date": k2.date, "environment": k2.environment, "agents": k2.agents,
        "folder": bench.rel(k2.folder), "folder_url": bench.tree(k2.commit, k2.folder),
        "tasks": len(k2.names), "records": len(k2.records), "arms": arms,
        "overlap": bench.overlap_sentence(pairs, k2.arms), "happened": " ".join(sit.happened),
        "questions": sit.questions, "case": sit.url, "means": {a: sit.mean(a, group) for a in ("none", "ormaos")},
        "per_arm": len(sit.of("none", group)), "columns": [column("none"), column("ormaos")],
    }


# ---------------------------------------------------------------- the page


def esc(text):
    return html.escape(str(text), quote=True)


def onboard():
    """The prompt of "Onboard your agent", as ONBOARD serves it."""
    request = urllib.request.Request(ONBOARD, headers={"User-Agent": "ormaos-examples site build"})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.read().decode("utf-8")
    except OSError as error:
        raise SystemExit(f"could not fetch {ONBOARD}: {error}")


def embedded(text):
    """The prompt a built page holds, or None."""
    found = re.search(r'<pre [^>]*aria-label="The onboarding prompt"><code>(.*?)</code></pre>', text, re.S)
    return html.unescape(found.group(1)) if found else None


def md(text):
    """A line of Markdown as HTML: `code`, links, bold."""
    def one(found):
        if found.group(1):
            return f"<code>{esc(found.group(2))}</code>"
        if found.group(3):
            return f'<a href="{esc(found.group(4))}">{esc(found.group(3))}</a>'
        return f"<b>{esc(found.group(5))}</b>"
    pattern = re.compile(r"(`+)(.+?)\1|\[([^\]]+)\]\(([^)\s]+)\)|\*\*(.+?)\*\*")
    out, at = [], 0
    for found in pattern.finditer(text):
        out.append(esc(text[at:found.start()]))
        out.append(one(found))
        at = found.end()
    out.append(esc(text[at:]))
    return "".join(out)


def md_block(text):
    """A few lines of Markdown as HTML: paragraphs, and lists of `- ` items
    nested by two spaces."""
    out, depth = [], 0
    for line in text.splitlines():
        item = re.match(r"( *)- (.*)$", line)
        level = len(item.group(1)) // 2 + 1 if item else 0
        while depth > level:
            out.append("</li></ul>")
            depth -= 1
        if not line.strip():
            continue
        if not item:
            out.append(f"<p>{md(line.strip())}</p>")
        elif depth < level:
            out.append("<ul>" * (level - depth) + f"<li>{md(item.group(2))}")
            depth = level
        else:
            out.append(f"</li><li>{md(item.group(2))}")
    out.append("</li></ul>" * depth)
    return "\n".join(out)


WORDS = ("Zero", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve")
SHORT = 90  # characters of a command an agent ran that are shown before it is opened


def in_words(count):
    return WORDS[count] if count < len(WORDS) else str(count)


def ran_command(command, mark):
    """One command an agent ran as a list item: one line, its first SHORT
    characters, and the whole of it when opened. With `mark`, each call of
    `ormaos` in it is marked, and so is the item."""
    def marked(text):
        if not mark:
            return esc(text)
        parts = re.split(r"((?<![\w.])ormaos [a-z]+)", text)
        return "".join(f"<b>{esc(part)}</b>" if i % 2 else esc(part) for i, part in enumerate(parts))

    line = re.sub(r"\s*\n\s*", " ⏎ ", command.strip())
    short = line if len(line) <= SHORT else line[:SHORT].rstrip() + "…"
    calls = mark and re.search(r"(?<![\w.])ormaos [a-z]+", command)
    tag = '<span class="uses">ormaos</span>' if calls else ""
    return (f'<li{" class=\"with\"" if calls else ""}><details><summary><code>{marked(short)}</code>{tag}</summary>'
            f'<pre class="full" tabindex="0">{marked(command)}</pre></details></li>')


def n(count, one, many=None):
    return f"{count} {one if count == 1 else many or one + 's'}"


def clipped(text, lines):
    rows = text.splitlines()
    if len(rows) <= lines:
        return text, 0
    return "\n".join(rows[:lines]), len(rows) - lines


def step_text(step):
    return f'<span class="prompt">$ </span><span class="cmd">{esc(step["cmd"])}</span>\n' \
           f'<span class="out">{esc(step["out"])}</span>'


def all_outputs(scenario):
    """Every command of a job with what it printed, closed until asked for:
    what a reader without JavaScript has in place of the terminal."""
    out = [f'<section class="all" data-scenario="{esc(scenario["id"])}">',
           f'<h3>{esc(scenario["tab"])}: every command, with what it printed</h3>']
    for node in scenario["nodes"]:
        label = " &nbsp;then&nbsp; ".join(f'<code>{esc(step["cmd"])}</code>' for step in node["steps"])
        is_open = " open" if node["id"] == "start" else ""
        body = "\n".join(step_text(step) for step in node["steps"])
        out.append(f'<details class="one" id="{esc(scenario["id"])}-{esc(node["id"])}"{is_open}>'
                   f"<summary>{label}</summary>\n"
                   f'<div class="term"><pre tabindex="0">{body}</pre></div>\n</details>')
    out.append("</section>")
    return "\n".join(out)


def situation_sentence(case):
    """One sentence of numbers for a situation of the benchmark."""
    arms = case["arms"]
    static, raw, ormaos = arms.get("none"), arms.get("raw"), arms.get("ormaos")
    if case["name"] == "order-sync" and static and ormaos:
        return (f"With static context, {static['null']} of {static['asked']} answers were null; with an Ormaos "
                f"recording, {ormaos['null']} of {ormaos['asked']}.")
    if not (raw and ormaos):
        return ""
    tokens = f"{100 * ormaos['tokens'] / raw['tokens']:.0f}% of the tokens"
    if case["name"] == "data-pipeline":
        return (f"With an Ormaos recording the agent used {tokens} it used with a raw trace; its mean score was "
                f"{ormaos['mean']:.2f}, against {raw['mean']:.2f}.")
    every = "Every arm answered every question. " if all(v["mean"] == 1.0 for v in arms.values()) else ""
    return (f"{every}With an Ormaos recording the agent used {tokens} and "
            f"{100 * ormaos['seconds'] / raw['seconds']:.0f}% of the wall time it used with a raw trace.")


def page(data, k2, prompt):
    first, second = data["scenarios"]
    short = data["ormaos"]["commit"][:7]
    commit_url = f'{ORMAOS}/commit/{data["ormaos"]["commit"]}'
    facts = second["facts"]
    measured = data["measured"]
    ran = sum(len(s["nodes"]) for s in data["scenarios"])

    main = []
    add = main.append

    # 1. The first screen
    none, ormaos = k2["columns"]
    right = [sum(1 for _, kind, _ in col["answers"] if kind == "right") for col in (none, ormaos)]
    asked = len(k2["questions"])
    seconds = measured["seconds"]
    add('<section class="band first" aria-labelledby="top-title">')
    add(f'<h1 id="top-title">The job said OK. {in_words(first["facts"]["skipped"])} orders were skipped, and nothing '
        "showed it.</h1>")
    add('<ol class="problem">')
    add('<li>A nightly inventory sync, <a href="' + EXAMPLES + '/tree/main/order-sync"><code>order-sync</code></a>, '
        f'prints <code>{esc(first["facts"]["said"])}</code>.</li>')
    add("<li>In the morning the stock of some products differs from the warehouse's count.</li>")
    add("<li>That night's input is gone: whoever maintains the job, a person or a coding agent, has only the "
        "code.</li>")
    add("</ol>")
    add('<dl class="numbers">')
    add(f'<div><dt>exceptions caught and never seen. One command shows them: '
        f'<code>{esc(first["nodes"][0]["steps"][0]["cmd"])}</code></dt><dd>{first["facts"]["swallowed"]}</dd></div>')
    add(f'<div><dt>right answers of a coding agent about one night of this job, alone and with the recording: run 1 of each in '
        f'<a href="/benchmarks/knows2/">our benchmark</a></dt>'
        f'<dd>{right[0]} <span aria-hidden="true">→</span><span class="visually-hidden">then</span> {right[1]} '
        f"<small>of {asked}</small></dd></div>")
    add(f'<div><dt>for the three install commands, on the machine that built this page</dt>'
        f"<dd>{sum(seconds):.0f} <small>s</small></dd></div>")
    add("</dl>")
    # Without JavaScript the button stays hidden and the prompt is still under "See the prompt".
    add('<div class="actions"><a class="button" href="#try">Try it here</a>'
        '<a class="button quiet" href="#install">Install it</a>'
        '<button type="button" class="button quiet" id="onboard" hidden>Onboard your agent</button>'
        + (f'<a class="watch" href="{esc(VIDEO)}">Watch the 3-minute video</a>' if VIDEO else "")
        + '<details class="prompt" id="onboard-prompt"><summary>See the prompt</summary>'
        '<figure class="code wrap tall" data-copy="all">'
        f'<figcaption class="code-bar"><span class="code-label">The prompt, from <a href="{esc(ONBOARD)}">'
        f'{esc(ONBOARD.removeprefix("https://"))}</a></span></figcaption>'
        f'<pre tabindex="0" role="region" aria-label="The onboarding prompt"><code>{esc(prompt)}</code></pre>'
        "</figure></details></div>")
    add(f'<p class="sentence">{esc(SENTENCE)}</p>')
    add("</section>")

    # 2. The terminal
    add('<section class="band" id="try" aria-labelledby="try-title">')
    add('<p class="kicker">No install</p>')
    add('<h2 id="try-title">Try it here</h2>')
    add("<p>Two scheduled jobs of a warehouse, each recorded with <code>ormaos run</code>. Every answer of Ormaos ends "
        "with a <code>next:</code> line, the commands for the next question. Here each of them is a button that "
        "shows what that command printed, so you go through the recording the way a coding agent does.</p>")
    add('<ul class="rows">')
    add('<li><b>order-sync</b> (inventory): one run of the job after <code>./reset.sh</code>, then a second run '
        "that also records the lines of one function.</li>")
    add(f'<li><b>freight-quote</b> (two nights): the job quotes the freight of tomorrow\'s shipments from a '
        f"carrier's rate API. The first run is the night before last, {facts['shipments'][0]} shipments, with "
        f"{facts['used'][0]} of the account's {facts['calls_per_day']} calls of the day used when it started; the "
        f"second is last night, {facts['shipments'][1]} shipments, with {facts['used'][1]} used. "
        "<code>ormaos diff r1 r2</code> compares them.</li>")
    add("</ul>")
    add('<div class="wide">')
    hops = [(s, hop) for s in data["scenarios"] for hop in s["path"]]
    add('<div class="path" id="path">')
    add('<h3 id="path-title">Suggested path</h3>')
    add('<ol aria-labelledby="path-title">')
    for scenario, hop in hops:
        add(f'<li><a class="hop" href="#{esc(scenario["id"])}-{esc(hop["node"])}" '
            f'data-scenario="{esc(scenario["id"])}" data-node="{esc(hop["node"])}">'
            f'<span class="where">{esc(scenario["tab"])}</span><code>{esc(hop["cmd"])}</code>'
            f'<span class="what">{esc(hop["what"])}</span></a></li>')
    add("</ol>")
    add("</div>")
    add('<div class="term demo-term" id="terminal" hidden>')
    add('<div class="code-bar tabs" role="tablist" aria-label="The job">'
        + "".join(f'<button type="button" role="tab" class="tab" id="tab-{esc(s["id"])}" data-scenario="{esc(s["id"])}" '
                  f'aria-controls="screen" aria-selected="{"true" if i == 0 else "false"}"'
                  f'{"" if i == 0 else " tabindex=\"-1\""}>{esc(s["tab"])} <span>{esc(s["what"])}</span></button>'
                  for i, s in enumerate(data["scenarios"]))
        + "</div>")
    add('<div class="tools"><button type="button" class="tool" id="back" disabled>Back</button>'
        '<button type="button" class="tool" id="restart" disabled>First screen</button>'
        '<span class="count" id="count"></span></div>')
    add('<div class="screen" id="screen" role="tabpanel" tabindex="-1" aria-live="polite"></div>')
    add('<div class="also" id="also"></div>')
    add('<details class="seen" id="seen"><summary>Commands seen</summary><ol></ol></details>')
    add("</div>")
    add('<div id="all-outputs">')
    add('<p class="caption" id="all-note">The terminal needs JavaScript and <code>terminal.json</code>. Without them, '
        "the same commands are below, each with what it printed.</p>")
    for scenario in data["scenarios"]:
        add(all_outputs(scenario))
    add("</div>")
    add(f'<p class="caption">Nothing here is typed: '
        f'<a href="{EXAMPLES}/blob/main/site/demo/build.py"><code>site/demo/build.py</code></a> installed '
        f'ormaos-python {esc(data["ormaos"]["version"])} at commit <a href="{commit_url}"><code>{short}</code></a> on '
        f'Python {esc(data["python"])}, {esc(data["system"])}, ran the two jobs and then {ran - 2} commands, the '
        f'ones of the <code>next:</code> lines, breadth first, up to {data["limit"]} per job. A command shown without '
        f"a button was not run for this page. The second run of order-sync, "
        f"<code>{esc(first['facts']['second'])}</code>, has no <code>./reset.sh</code> before it: the orders of the "
        "first run are already applied, so it has fewer calls than a run after a reset. Durations, times of day, sizes and port numbers are written as "
        f'<code>…</code>, the folder of the build as <code>{esc(SHOWN_AS)}</code> and the folder of Python\'s '
        f'standard library as <code>{esc(STDLIB)}</code>. The whole of it is in '
        '<a href="terminal.json"><code>terminal.json</code></a>.</p>')
    add("</div>")
    add("</section>")

    # 3. The agent
    add('<section class="band" id="agent" aria-labelledby="agent-title">')
    add('<p class="kicker">From a controlled benchmark run</p>')
    add('<h2 id="agent-title">What a coding agent does with it</h2>')
    add(f'<p class="scores">Alone, run 1 of the agent had {right[0]} of {asked} answers right. With the recording, '
        f"{right[1]} of {asked}.</p>")
    add('<p>The same job on the morning after a night run, in <a href="/benchmarks/knows2/">our benchmark</a>: '
        f"{md(k2['happened'])}</p>")
    add(f"<p>A coding agent ({', '.join(md('`' + a + '`') for a in k2['agents'])}) got that folder and "
        f"{len(k2['questions'])} questions about what happened in that execution, to answer with a value or with "
        "<code>null</code>. In the arm <code>none</code> it had the folder; in the arm <code>ormaos</code>, the folder "
        f"and the recording of that night. Below is run 1 of each, always run 1, from the run of {esc(k2['date'])} "
        f"({esc(k2['environment'])}).</p>")
    add('<div class="wide"><div class="sbs">')
    for col in (none, ormaos):
        counts = {kind: sum(1 for _, k, _ in col["answers"] if k == kind) for kind in ("right", "null", "wrong")}
        add(f'<article class="arm" aria-labelledby="arm-{col["arm"]}">')
        add(f'<h3 id="arm-{col["arm"]}"><code>{esc(col["arm"])}</code>, run {col["run"]}</h3>')
        add(f'<p class="meta">{counts["right"]} right, {counts["null"]} null, {counts["wrong"]} wrong · '
            f'{n(col["tool_calls"], "tool call")} · {col["tokens"]:,} tokens · {col["seconds"]:.0f} s · '
            f'<a href="{esc(col["stream"])}">its stream</a></p>')
        add(f'<p class="part">The commands it ran, in order ({len(col["commands"])})</p>')
        add('<ol class="ran">')
        for command in col["commands"]:
            add(ran_command(command, col["arm"] == "ormaos"))
        add("</ol>")
        if col["nulls"]:
            add(f'<p class="part">Its own words on {esc(", ".join(col["nulls"]))}</p>')
            add(f'<blockquote class="words">\n{md_block(col["words"])}\n</blockquote>')
        add("</article>")
    add("</div></div>")
    add('<div class="table-wrap"><table class="answers">')
    add('<thead><tr><th scope="col">Question</th><th scope="col"><code>none</code></th>'
        '<th scope="col"><code>ormaos</code></th></tr></thead><tbody>')
    marks = {"right": "✓", "null": "∅", "wrong": "✗"}
    for i, q in enumerate(k2["questions"]):
        cells = "".join(f'<td class="mark {col["answers"][i][1]}"><span aria-hidden="true">'
                        f'{marks[col["answers"][i][1]]}</span> {col["answers"][i][1]}</td>' for col in (none, ormaos))
        add(f'<tr><td><b>{esc(q["id"])}</b> {esc(q["question"])}</td>{cells}</tr>')
    add("</tbody></table></div>")
    add(f"<p>Graded against an oracle: a second execution of the job with counters, never the recording. Over the "
        f"{k2['per_arm']} runs of each arm on this job, the mean score was {k2['means']['none']:.2f} with "
        f"<code>none</code> and {k2['means']['ormaos']:.2f} with <code>ormaos</code>. The questions with the oracle's "
        f'answers, the prompts, the other two arms and every run are on <a href="{esc(k2["case"])}">the page of this '
        'case</a>; the other jobs and the method, on <a href="/benchmarks/">the benchmarks</a>.</p>')
    add("</section>")

    # 3b. Three situations
    words = {"none": "static context", "raw": "raw trace", "ormaos": "Ormaos"}
    add('<section class="band" id="situations" aria-labelledby="situations-title">')
    add('<p class="kicker">From the same run</p>')
    add('<h2 id="situations-title">Three situations from the benchmark</h2>')
    add("<p>Static context is the folder: the code and what the execution left. Runtime context is a record of the "
        "execution itself: a raw trace, or an Ormaos recording. Three programs of the benchmark, each with the "
        f"mean score of its runs and the median tokens and wall time of a run, from the run of {esc(k2['date'])}.</p>")
    add('<div class="wide"><div class="three">')
    for case in k2["cases"]:
        add(f'<article class="situation" aria-labelledby="sit-{esc(case["name"])}">')
        add(f'<h3 id="sit-{esc(case["name"])}"><code>{esc(case["name"])}</code></h3>')
        add(f"<p>{esc(situation_sentence(case))}</p>")
        add('<table><thead><tr><th scope="col">Context</th><th scope="col">Score</th><th scope="col">Tokens</th>'
            '<th scope="col">Time</th></tr></thead><tbody>')
        for arm, v in case["arms"].items():
            add(f'<tr><td>{esc(words[arm])}</td><td>{v["mean"]:.2f}</td><td>{v["tokens"]:,.0f}</td>'
                f'<td>{v["seconds"]:.0f} s</td></tr>')
        add("</tbody></table>")
        add(f'<p class="more"><a href="{esc(case["url"])}">{n(case["runs"], "run")} per arm, every answer</a></p>')
        add("</article>")
    add("</div></div>")
    tokens = k2["tokens"]
    if "none" in tokens and "ormaos" in tokens:
        more = tokens["ormaos"] > tokens["none"]
        add("<p>Against static context, the agent with an Ormaos recording uses "
            + ("more tokens, because it reads the recording as well as the folder" if more else "no more tokens")
            + f": a median of {tokens['ormaos']:,.0f} per run against {tokens['none']:,.0f}, over every program of the "
            'benchmark. <a href="/benchmarks/#cost">What changes, and what it costs</a>.</p>')
    add("</section>")

    # 4. Install
    install = data["install"]
    add('<section class="band" id="install" aria-labelledby="install-title">')
    add('<p class="kicker">Three commands</p>')
    add('<h2 id="install-title">Try it on your machine</h2>')
    add(f"<p>You need {esc(install['needs'])} and git. Tested on Linux. Ormaos is installed from GitHub into a virtual "
        "environment of the job's folder, nowhere else, and nothing leaves your machine.</p>")
    add('<figure class="code sh wrap" data-copy="all">')
    add('<figcaption class="code-bar"><span class="code-label">Shell</span></figcaption>')
    add('<pre tabindex="0" role="region" aria-label="Shell"><code>'
        + "\n".join(f'<span class="cmd">{esc(c)}</span>' for c in install["commands"]) + "</code></pre>")
    add("</figure>")
    add("<p>The third command prints this, the first screen of the terminal above "
        "(<code>…</code> is how long the run took):</p>")
    add('<figure class="code term" data-copy="output">')
    add('<figcaption class="code-bar"><span class="code-label">What it prints</span></figcaption>')
    add('<pre tabindex="0" role="region" aria-label="What it prints"><code>'
        + "\n".join(f'<span class="out">{esc(line)}</span>' for line in install["expected"].splitlines())
        + "</code></pre>")
    add("</figure>")
    add(f'<p class="caption">On the machine that built this page ({esc(measured["machine"])}, '
        f'{esc(measured["date"])}) the three commands took {seconds[0]:.1f} s, {seconds[1]:.1f} s and '
        f"{seconds[2]:.1f} s, {sum(seconds):.0f} s in all, measured once; the first two depend on the network. On "
        "another Python version the number of calls and the addresses are not the same.</p>")
    add("<h3>Then</h3>")
    add('<ol class="steps">')
    add('<li class="step"><h3>Read the recording</h3><p>Each answer ends with <code>next:</code>. The first one:</p>'
        '<p class="chip" data-copy="all"><code>.venv/bin/ormaos exceptions r1:e1</code></p></li>')
    add('<li class="step"><h3>Hand it to your coding agent</h3><p>In your project, with the environment '
        "where Ormaos is installed active (<code>source .venv/bin/activate</code>), this shows the change to "
        "<code>AGENTS.md</code> as a diff and then adds one line to it. Without <code>--write</code> it prints the "
        "line and touches no file.</p>"
        '<p class="chip" data-copy="all"><code>ormaos guide --agents-md --write</code></p>'
        '<figure class="code wrap" data-copy="all">'
        '<figcaption class="code-bar"><span class="code-label">The line, as <code>ormaos guide --agents-md</code> '
        "prints it</span></figcaption>"
        f'<pre tabindex="0" role="region" aria-label="The line for AGENTS.md"><code>{esc(data["agents_md"])}</code></pre>'
        "</figure></li>")
    add('<li class="step"><h3>Record your own code</h3><p>With Ormaos installed in the environment of your program, '
        "put <code>ormaos run --</code> in front of the command. The program runs unchanged and the recording is saved "
        "in <code>.ormaos/</code> next to it.</p>"
        '<p class="chip" data-copy="all"><code>ormaos run -- python your_script.py</code></p></li>')
    add("</ol>")
    add('<p>The <a href="https://docs.ormaos.com/python/quickstart/">quickstart</a> has the same steps with what '
        "each one needs.</p>")
    add("</section>")

    # 5. Measured
    o, no = k2["arms"]["ormaos"], k2["arms"]["none"]
    add('<section class="band" id="measured" aria-labelledby="measured-title">')
    add('<p class="kicker">The benchmark</p>')
    add('<h2 id="measured-title">Measured</h2>')
    add(f"<p>{html.escape(k2['sentence'])} {html.escape(k2['not_right'])}</p>")
    for line in k2["others"]:
        add(f'<p>{esc(line)} <a href="/benchmarks/#model">The model or the context?</a></p>')
    add('<div class="table-wrap"><table class="results"><thead><tr><th scope="col">Arm</th><th scope="col">Runs</th>'
        '<th scope="col">Mean score</th><th scope="col">95% interval</th><th scope="col">Right</th>'
        '<th scope="col">Null</th><th scope="col">Wrong</th></tr></thead><tbody>')
    for arm, v in k2["arms"].items():
        add(f'<tr><td><code>{esc(arm)}</code></td><td>{v["runs"]}</td><td>{v["mean"]:.2f}</td>'
            f'<td>{v["low"]:.2f} to {v["high"]:.2f}</td><td>{v["right"]}</td><td>{v["null"]}</td>'
            f'<td>{v["wrong"]}</td></tr>')
    add("</tbody></table></div>")
    add(f"<p>{md(k2['overlap'])} Where two intervals overlap, these runs do not show that one of the two arms scores "
        "above the other. <code>raw</code> is a raw trace of the same execution, and <code>ormaos-values</code> a "
        "recording with values.</p>")
    add(f'<p class="caption">From the knows2 run of {esc(k2["date"])}, {esc(k2["environment"])}, '
        f'{n(k2["records"], "run")}: <a href="{esc(k2["folder_url"])}"><code>{esc(k2["folder"])}</code></a>. The '
        'method, every question and answer, what recording costs in time, and what these runs do not show are on '
        '<a href="/benchmarks/">the benchmarks</a>.</p>')
    add("</section>")

    # 5b. The FAQ
    says, over, sizes = data["readme"], k2["overhead"], k2["sizes"]
    size = sizes["text"]
    over_url = f'{ORMAOS}/commit/{over["commit"]}'
    def about(text):
        return text.split(": ", 1)[-1].rstrip(".")

    faq = [
        ("How much slower does my program run while it is recorded?",
         f'Measured on two workloads, on one machine, at commit <a href="{over_url}"><code>{over["commit"][:7]}</code></a> '
         f'of ormaos-python, {over["runs"]} runs each: the whole command took x{over["cpu"][0]:.2f} the time on a '
         f'CPU workload ({md(about(over["cpu"][1]))}) and x{over["io"][0]:.2f} on an I/O workload '
         f'({md(about(over["io"][1]))}). {md(says["worst"])} A program that spends its time in I/O or inside '
         f'libraries makes fewer calls of its own code. <a href="/benchmarks/overhead/">Every row</a> · '
         f'<a href="{DOCS_SITE}/python/concepts/overhead/">Overhead</a>'),
        ("How big is a recording?",
         f'The recordings of the {len(sizes["recording"])} executions of the benchmark take from '
         f'{size(min(sizes["recording"]))} to {size(max(sizes["recording"]))} on disk; a raw trace of the same '
         f'executions, from {size(min(sizes["trace"]))} to {size(max(sizes["trace"]))}. '
         f'{md(says["limits"])} <a href="{DOCS_SITE}/python/reference/limits/">Limits</a>'),
        ("What leaves my machine?",
         f'Nothing. From the README: "{md(says["leaves"])}" <a href="{DOCS_SITE}/python/concepts/privacy/">Privacy</a>'),
        ("Are the values of my data recorded?",
         f'Never by default: shapes, such as <code>list[36 parse.Order]</code>, and names. {md(says["values"])} With '
         f'<code>--values</code>, that one recording also holds arguments, results and exception messages, cut, and '
         f'{md(says["masked"])}; {md(says["masking"])}. '
         f'<a href="{DOCS_SITE}/python/concepts/shapes-and-values/">Shapes and values</a>'),
        ("Does it follow threads, subprocesses and async code?",
         f'{md(says["where"])} Python child processes {md(says["children"])}. '
         f'<a href="{DOCS_SITE}/python/concepts/subprocesses/">Subprocesses</a>'),
        ("Can I run it in production?",
         f'Not yet. No run in production has been measured: the overhead above is of two small workloads. '
         f'{md(says["servers"])} are not in the compatibility matrix. <a href="{DOCS_SITE}/not-yet/">Not yet</a>'),
        ("Does it need root access?",
         f'No. It is a Python package in the environment of your program ({esc(data["install"]["needs"])}) and it '
         'records from inside the Python process, with <code>sys.monitoring</code> and audit hooks. '
         f'<a href="{DOCS_SITE}/python/install/">Install</a>'),
        ("Where will it not work?",
         f'Other languages: it records Python programs. C code inside libraries: '
         f'{md(says["libraries"][:1].lower() + says["libraries"][1:])} are not recorded, so what a library does in '
         f'compiled code is seen only at the call of your code that asked for it. {md(says["c_code"])} Windows: '
         f'not tested. {md(says["tested"])} What a run could not record is listed in the recording. '
         f'<a href="{DOCS_SITE}/python/concepts/not-collected/">Not collected</a>'),
    ]
    add('<section class="band" id="faq" aria-labelledby="faq-title">')
    add('<p class="kicker">Measured or declared</p>')
    add('<h2 id="faq-title">Will it work on my code?</h2>')
    add('<dl class="faq">')
    for question, answer in faq:
        add(f"<div><dt>{esc(question)}</dt><dd>{answer}</dd></div>")
    add("</dl>")
    add("</section>")

    # 6. Not yet
    add('<section class="band" id="not-yet" aria-labelledby="not-yet-title">')
    add('<h2 id="not-yet-title">Not yet</h2>')
    add(f'<p>What Ormaos does not have today, from the <a href="{ORMAOS}#not-yet">README</a> of ormaos-python at '
        "the commit above.</p>")
    add('<ul class="rows">')
    for line in data["not_yet"]:
        add(f"<li>{md(line)}</li>")
    add("</ul>")
    add(f'<p class="about"><a href="{ORMAOS}">ormaos-python</a> (the recorder and the command line) · '
        f'<a href="{EXAMPLES}">ormaos-examples</a> (the two jobs, '
        f'<a href="{EXAMPLES}/tree/main/use-cases">seven more programs</a>, the benchmarks and this page) · '
        '<a href="https://docs.ormaos.com/">Docs</a> · Apache License. This page loads no script from another '
        "site.</p>")
    add("</section>")

    template = TEMPLATE.read_text(encoding="utf-8")
    if template.count("<!--main-->") != 1:
        raise SystemExit(f"{TEMPLATE} must have <!--main--> once")
    return template.replace("<!--main-->", "\n".join(main))


def comparable(data):
    """The data without what two builds may not share: the measurement, and
    the lines of repeated I/O in `ormaos show` (see the top of this file)."""
    data = json.loads(json.dumps(data))
    data.pop("measured", None)
    for scenario in data["scenarios"]:
        for node in scenario["nodes"]:
            for step in node["steps"]:
                if step["cmd"].startswith("ormaos show"):
                    step["out"] = "\n".join(line for line in step["out"].splitlines()
                                            if not re.match(r"io: \d+x ", line))
    return data


def dumped(data):
    return json.dumps(data, indent=1, ensure_ascii=False) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--check", action="store_true",
                        help="exit 1 if docs/index.html and docs/terminal.json are not a fresh build")
    parser.add_argument("--measure", action="store_true", help="time the three install commands again")
    parser.add_argument("--page-only", action="store_true",
                        help="write the page again from the committed terminal.json, running nothing")
    args = parser.parse_args(argv)

    old = json.loads(DATA.read_text(encoding="utf-8")) if DATA.exists() else None
    if args.page_only:
        if old is None:
            raise SystemExit(f"{DATA} is not there")
        PAGE.write_text(page(old, knows2(), onboard()), encoding="utf-8")
        print(f"wrote {PAGE.relative_to(REPO)} from {DATA.relative_to(REPO)}")
        return 0
    if args.check:
        if old is None:
            print(f"{DATA.relative_to(REPO)} is not there")
            return 1
        if old["python"] != platform.python_version():
            print(f"the committed files were built on Python {old['python']}, this is "
                  f"{platform.python_version()}: addresses and counts depend on the version")
            return 1
    data = terminal()
    if args.measure and not args.check:
        data["measured"] = measure(data)
    elif old and "measured" in old:
        data["measured"] = old["measured"]
    else:
        raise SystemExit("no measurement yet: run with --measure")
    k2 = knows2()
    prompt = onboard()
    text = page(data, k2, prompt)
    if not args.check:
        DATA.write_text(dumped(data), encoding="utf-8")
        PAGE.write_text(text, encoding="utf-8")
        for s in data["scenarios"]:
            print(f"{s['id']}: {len(s['nodes'])} screens, {len(s['left'])} commands of next: lines not run")
        print(f"wrote {PAGE.relative_to(REPO)} and {DATA.relative_to(REPO)}")
        return 0
    changed = []
    fresh, committed = comparable(data), comparable(old)
    if fresh != committed:
        changed.append(DATA)
        for key in fresh:
            if key != "scenarios" and fresh[key] != committed.get(key):
                print(f"{key}: {fresh[key]!r} in a fresh build, {committed.get(key)!r} committed")
        for new, was in zip(fresh["scenarios"], committed["scenarios"]):
            for a, b in zip(new["nodes"], was["nodes"]):
                if a != b:
                    print(f"{new['id']}, first screen that differs: {a['steps'][0]['cmd']}")
                    for x, y in zip(a["steps"][0]["out"].splitlines(), b["steps"][0]["out"].splitlines()):
                        if x != y:
                            print(f"  fresh:     {x}\n  committed: {y}")
                            break
                    break
    if dumped(old) != DATA.read_text(encoding="utf-8"):
        changed.append(DATA)
        print(f"{DATA.relative_to(REPO)} is not written the way the build writes it")
    text = page(old, k2, prompt)
    if not PAGE.exists() or PAGE.read_text(encoding="utf-8") != text:
        changed.append(PAGE)
        if embedded(PAGE.read_text(encoding="utf-8") if PAGE.exists() else "") != prompt:
            print(f"{PAGE.relative_to(REPO)}: the prompt of \"Onboard your agent\" differs from {ONBOARD}")
    for path in dict.fromkeys(changed):
        print(f"{path.relative_to(REPO)}: not as a fresh build writes it")
    if changed:
        print("run: python3 site/demo/build.py")
        return 1
    print("docs/index.html and docs/terminal.json are a fresh build")
    return 0


if __name__ == "__main__":
    sys.exit(main())
