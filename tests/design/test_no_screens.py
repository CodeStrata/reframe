"""L1-04: a design without screens (docs/any-legacy.md, section 5.4). A batch or service codebase gets its specifications,
golden datasets, package and backlog, with the journeys, modern screens and prototype left out and the page saying why."""
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from reframe.core.runfolder import new_run
from reframe.design import pipeline
from reframe.report import backlog
from reframe.source import profile
from tests import stacks
from tests.design.test_specs import written
from tests.reconcile.test_decide import FakeClaude

FEE = "rec/u:fee/1"
RULES = [{"key": FEE, "program": "src/main/java/org/demo/billing/InvoiceProcessor.java", "function": "Billing/Invoice", "kind": "business",
          "name": "Late fee", "confidence": "high", "text": "WHEN an invoice is more than 30 days late, THE billing job SHALL add a late fee of 15.00",
          "covers": ["u/fee-orig"], "evidence": ["src/main/java/org/demo/billing/InvoiceProcessor.java:12"],
          "entry": ["src/main/java/org/demo/billing/BillingJobConfig.java:6"],
          "examples": [{"given": [{"field": "daysLate", "value": "31"}, {"field": "balance", "value": "100.00"}], "then": "the amount due is 115.00"}]}]
REQUIREMENTS = {
    "complete": True,
    "domains": [{"key": "billing", "name": "Billing", "functions": ["Billing/Invoice"]}],
    "names": {"Billing/Invoice": {"name": "Invoice customers"}},
    "functions": {"Billing/Invoice": {"capabilities": [{
        "number": 1, "title": "Charge late fees", "story": "As the finance team, I want late invoices to carry a fee", "risk": "high", "touches": ["money"],
        "questions": [], "tables": [],
        "requirements": [{"code": "REQ-F-001", "kind": "functional", "pattern": "event-driven", "rules": [FEE],
                          "text": "When an invoice is more than 30 days late, the system shall add a late fee of 15.00."}]}]}},
}


def unexpected(data):
    raise AssertionError("no journey or screen step runs for a codebase with no screens")


class NoScreensTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        env = mock.patch.dict(os.environ, {"REFRAME_HOME": self.tmp.name})
        env.start()
        self.addCleanup(env.stop)
        self.folder = new_run("billing")
        self.folder.update(project="billing", tools="claude")
        legacy = stacks.write(self.folder.root / "claude" / "legacy" / "billing", stacks.BATCH)
        self.folder.save(profile.FILE, profile.profile_folder(legacy))
        self.folder.save("snapshot.json", {"sha256": "abc"})
        self.folder.save("outputs/reconcile/requirements.json", REQUIREMENTS)
        self.folder.save("outputs/reconcile/rules.json", {"rules": RULES})
        self.folder.save("reconcile/questions.json", {"questions": []})
        self.claude = FakeClaude(journeys=unexpected, screens=unexpected, specs=written)
        self.claude.root = self.folder.root / "claude"

    def test_the_reason_names_what_the_codebase_is(self):
        stack = self.folder.load(profile.FILE)
        why = pipeline.without_screens(stack, {"screens": []})
        self.assertIn("it looks like a batch system", why)
        self.assertEqual(pipeline.without_screens(stack, {"screens": [{"map": "M"}]}), "")  # a reader found screens
        java = profile.profile_folder(stacks.write(Path(self.tmp.name) / "web", stacks.JAVA_WEB))
        self.assertEqual(pipeline.without_screens(java, {"screens": []}), "")  # views exist: not left out

    def test_specifications_golden_datasets_package_and_backlog_without_screens(self):
        value = pipeline.run(self.folder, self.claude)
        for stage in ("journeys", "screens"):
            self.assertIn("no screens", value["stages"][stage]["left_out"])
        self.assertEqual([c[0].split("-")[0] for c in self.claude.other_calls], ["specs"])  # only the specifications' step
        self.assertEqual(value["stages"]["specs"]["redone"][0]["name"], "Billing/Invoice")
        self.assertEqual([s["runs_as"] for s in self.folder.load("design/specs.json")["specs"]], ["scheduled job"])  # L1-07: the batch job uses it
        self.assertFalse(self.folder.path("outputs/design/prototype/index.html").exists())
        self.assertIn("- Left out: the codebase has no screens.", self.folder.path("design/changes-1.md").read_text())
        page = self.folder.path("outputs/design/index.html").read_text()
        self.assertIn("No screens.", page)
        self.assertNotIn('href="prototype/index.html"', page)
        self.assertNotIn("legacy screens</span>", page)
        root = Path(value["package"]["path"])
        claude_md = (root / "claude-code/CLAUDE.md").read_text()
        self.assertIn("the legacy codebase has no screens, so there is no prototype", claude_md)
        self.assertFalse((root / "claude-code/ui-reference").exists())
        self.assertTrue(list(root.rglob("golden/*")), "golden datasets are written")
        self.assertTrue(list((root / "kiro/.kiro/specs").iterdir()))
        made = backlog.export(self.folder, "jira", Path(self.tmp.name) / "jira.csv")
        self.assertEqual(made["counts"]["stories"], 1)

    def test_the_plan_says_so_too(self):
        plan = pipeline.run(self.folder, self.claude, plan_only=True)
        self.assertIn("no screens", plan["stages"]["journeys"]["left_out"])


if __name__ == "__main__":
    unittest.main()
