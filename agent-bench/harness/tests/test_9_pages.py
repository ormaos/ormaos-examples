"""The benchmark pages (site/benchmarks/build.py) read the results folders
of the harness: the expectations check, which run is shown, and its
environment."""

import importlib.util
import shutil
import sys
import tempfile
import unittest
import unittest.mock
from pathlib import Path

from support import HARNESS

REPO = HARNESS.parents[1]
SMOKE = HARNESS / "results" / "knows2" / "claude-code-claude-opus-5-5" / "20261127-192608"
OPUS = HARNESS / "results" / "knows2" / "claude-code-claude-opus-5-5" / "20261128-122641"


def site():
    spec = importlib.util.spec_from_file_location("site_build", REPO / "site" / "benchmarks" / "build.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["site_build"] = module
    spec.loader.exec_module(module)
    return module


class Pages(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.build = site()
        cls.scratch = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.scratch.cleanup)
        cls.shown, cls.tested = Path(cls.scratch.name) / "shown", Path(cls.scratch.name) / "tested"
        cls.build.build(cls.shown)
        cls.build.build(cls.tested, tests=True)

    def test_a_test_folder_is_not_shown_as_a_result(self):
        self.assertTrue((SMOKE / "TEST.md").exists())
        for page in self.shown.rglob("*.md"):
            self.assertNotIn(SMOKE.name, page.read_text(), page)

    def test_without_a_complete_harness_run_the_pages_show_the_earlier_run_and_name_its_environment(self):
        if any(r.complete and not r.test for r in self.harness_runs()):
            self.skipTest("there is a complete run made by the harness")
        overview = (self.shown / "benchmarks.md").read_text()
        self.assertIn('From the knows2 run of 2026-11-27, in the environment "earlier: bubblewrap, network open"',
                      overview)
        self.assertIn("agent-bench/knows2/results/20261127-165801", overview)
        knows2 = (self.shown / "benchmarks" / "knows2.md").read_text()
        self.assertIn("## The runs of knows2", knows2)
        self.assertIn("Environment: earlier: bubblewrap, network open", knows2)

    def harness_runs(self):
        h = self.build.runners()
        return [self.build.HarnessRun(folder, self.build.ARMS4, h)
                for folder in self.build.harness_folders(self.build.HARNESS_KNOWS2)]

    def test_a_complete_harness_run_gives_the_headline_and_the_knows2_page(self):
        overview = (self.shown / "benchmarks.md").read_text()
        self.assertIn('in the environment "controlled: container, network limited to the model host"', overview)
        self.assertIn(f"agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/{OPUS.name}", overview)
        self.assertIn("in 108 isolated runs: with an Ormaos recording, 202 of 213 right; with a raw trace, 186; "
                      "with only the folder the execution left, 147.", overview)
        self.assertIn('2026-11-27, in the environment "earlier: bubblewrap, network open"', overview)
        knows2 = (self.shown / "benchmarks" / "knows2.md").read_text()
        self.assertIn("### The container", knows2)
        self.assertIn("a proxy that answers for `api.anthropic.com` and refuses every other host", knows2)
        self.assertIn("Environment: controlled: container, network limited to the model host", knows2)
        # both runs are listed, each with its environment
        runs = knows2[knows2.index("## The runs of knows2"):knows2.index("## This run")]
        self.assertIn("agent-bench/knows2/results/20261127-165801", runs)
        self.assertIn("earlier: bubblewrap, network open", runs)
        self.assertIn(OPUS.name, runs)
        self.assertIn("this page", runs)

    def test_the_knows2_page_checks_each_line_of_the_expectations(self):
        knows2 = (self.shown / "benchmarks" / "knows2.md").read_text()
        expected = knows2[knows2.index("## What was expected before the run"):]
        expected = expected[:expected.index("\n## ", 3)]
        self.assertIn((OPUS / "expectations.md").read_text().rstrip("\n"), expected)
        lines = {row.split(" | ")[0].lstrip("| "): row.split(" | ")[1] for row in expected.splitlines()
                 if row.startswith("| ") and " | " in row}
        self.assertEqual(lines["Order of the mean scores: none < raw < ormaos <= ormaos-values."], "held")
        self.assertEqual(lines["Each mean score within 0.07 of the earlier run."], "held")
        self.assertEqual(lines["Wrong answers: at most 1 per arm."], "held")
        self.assertEqual(lines["Whatever the result, it is published as it is."], "–")
        self.assertIn("These 95% intervals overlap: `none` and `raw`; `raw` and `ormaos`", knows2)
        self.assertIn("Every refusal was one the canary asked for", expected)
        self.assertIn("| `github.com:443` | 1 | 1 |", expected)
        self.assertIn("2026-11-28 · controlled · claude-opus-5-5: mean (95% interval)", expected)
        self.assertIn("2026-11-27 · earlier · claude-opus-5-5: mean (95% interval)", expected)
        self.assertIn("| `ormaos` | 91,495 | 5 | $4.68 | $0.173 |", knows2)

    def test_a_second_agent_is_shown_next_to_the_first_and_never_added_to_it(self):
        """The headline stays the run of the headline's folder; a controlled
        run of another agent has its own section, its expectations checked
        line by line, and the lines that did not hold are on the overview."""
        sonnet = [r for r in self.harness_runs() if r.complete and not r.test and r.models == ["claude-sonnet-5-5"]]
        if not sonnet:
            self.skipTest("no complete run with claude-sonnet-5-5")
        overview = (self.shown / "benchmarks.md").read_text()
        self.assertIn("in 108 isolated runs: with an Ormaos recording, 202 of 213 right; with a raw trace, 186; "
                      "with only the folder the execution left, 147.", overview)
        model = overview[overview.index("## The model or the context?"):overview.index("## What changes")]
        self.assertIn("are within 0.02 of each other: `none` 0.68 and 0.70; `raw` 0.87 and 0.87", model)
        self.assertIn("Right answers: 202 of 213, against 147 of 213.", model)
        self.assertIn("Cost of the 27 runs: $1.76, against $2.59 for 27.", model)
        self.assertIn("3 held and 2 did not", model)
        self.assertIn("run 2 took 741 s with 21,005 tokens", model)
        knows2 = (self.shown / "benchmarks" / "knows2.md").read_text()
        own = knows2[knows2.index("## The run with claude-sonnet-5-5"):]
        own = own[:own.index("\n## ", 3)]
        self.assertIn((sonnet[-1].folder / "expectations.md").read_text().rstrip("\n"), own)
        lines = {row.split(" | ")[0].lstrip("| "): row.split(" | ")[1] for row in own.splitlines()
                 if row.startswith("| ") and " | " in row}
        self.assertEqual(lines["Order of the mean scores: none < raw <= ormaos <= ormaos-values."], "held")
        self.assertEqual(lines["Sonnet's none arm scores below Opus's none arm (0.68)."], "did not hold")
        self.assertEqual(lines["Sonnet's gain from none to ormaos is at least Opus's gain (+0.27)."], "did not hold")
        self.assertEqual(lines["Sonnet with an Ormaos recording scores at least Opus with nothing (0.68)."], "held")
        self.assertEqual(lines["Wrong answers: at most 3 per arm."], "held")

    def test_no_number_adds_up_two_results_folders(self):
        """Each situation page and the overview show every results folder
        on its own, labelled with its environment and its agent."""
        earlier = "2026-11-27, `claude-code / claude-opus-5-5`, earlier: bubblewrap, network open"
        controlled = ("2026-11-28, `claude-code / claude-opus-5-5`, controlled: container, network limited to the "
                      "model host")
        case = (self.shown / "benchmarks" / "cases" / "knows2-order-sync.md").read_text()
        self.assertIn(f"- {controlled}: `none` 0.12, `raw` 1.00, `ormaos` 1.00, `ormaos-values` 1.00", case)
        self.assertIn(f"- {earlier}: `none` 0.38, `raw` 1.00, `ormaos` 0.92, `ormaos-values` 1.00", case)
        for section in ("## Run 1 of each arm, side by side", "## What Ormaos data answered", "## Every run"):
            part = case[case.index(section):]
            part = part[:part.index("\n## ", 3)]
            self.assertIn(f"### {controlled}", part, section)
            self.assertIn(f"### {earlier}", part, section)
            self.assertLess(part.index(controlled), part.index(earlier), section)
        overview = (self.shown / "benchmarks.md").read_text()
        self.assertIn(f"### knows2, {controlled} (the run above)", overview)
        self.assertIn(f"### knows2, {earlier}", overview)
        self.assertNotIn("over every run of every agent", overview)

    def test_what_a_harness_run_did_is_read_from_its_events(self):
        case = (self.tested / "benchmarks" / "cases" / "knows2-order-sync.md").read_text()
        self.assertIn("### 2026-11-27, `claude-code / claude-opus-5-5`, controlled: container", case)
        self.assertIn(f"{SMOKE.name}/events/order-sync-ormaos-1.jsonl", case)
        self.assertNotIn(f"{SMOKE.name}/streams/", case)
        run = next(r for r in self.harness_runs() if r.folder == SMOKE)
        record = next(r for r in run.records if r["arm"] == "ormaos")
        cwd, steps = self.build.steps_of(record)
        self.assertEqual((cwd, len(steps)), ("/srv/order-sync", record["tool_calls"]))
        self.assertIn("guide", self.build.verbs_before_answers(steps))

    def test_the_build_fails_when_the_expectations_of_a_harness_run_changed(self):
        expectations = HARNESS / "expectations" / "smoke.md"
        kept = expectations.read_text()
        self.addCleanup(expectations.write_text, kept)
        expectations.write_text(kept + "\nAnd the Ormaos arms score 1.00.\n")
        with self.assertRaises(SystemExit) as failed:
            self.build.build(Path(self.scratch.name) / "changed")
        self.assertIn("expectations/smoke.md changed after the run started", str(failed.exception))
        with self.assertRaises(SystemExit):
            self.build.main(["--check"])

    def test_an_unfinished_batch_is_not_shown(self):
        run = next(r for r in self.harness_runs() if r.folder == SMOKE)
        self.assertTrue(run.complete)
        copy = Path(self.scratch.name) / "half"
        shutil.copytree(SMOKE, copy)
        lines = (copy / "results.jsonl").read_text().splitlines()
        (copy / "results.jsonl").write_text("\n".join(lines[:2]) + "\n")
        h = self.build.runners()
        half = self.build.HarnessRun.__new__(self.build.HarnessRun)
        with unittest.mock.patch.object(self.build, "added_in", lambda path: "0" * 40):
            half.__init__(copy, self.build.ARMS4, h)
        self.assertFalse(half.complete)


if __name__ == "__main__":
    unittest.main()
