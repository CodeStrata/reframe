"""The forward-engineering review of 28 November 2026: P4-07 (#393), P4-08 (#394), P4-11 (#421) and L1-06 (#478)."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from reframe.design import golden, golden_compare, package, specs
from reframe.report.publish import Cleaner

KEYS = "rec/x/RULE-1"


def rule(text, kind="validation", name="", examples=None, key=KEYS):
    return {"key": key, "text": text, "kind": kind, "name": name, "examples": examples or [], "program": "COACTUPC", "evidence": []}


class AcceptanceCriteriaTest(unittest.TestCase):
    """P4-07: an example's criterion never restates a condition it may not meet; a double WHEN reads as one."""

    def test_an_example_gets_the_event_not_the_rules_condition(self):
        r = rule("WHEN a user whose type is anything other than 'A' signs on, THE sign-on SHALL send the user to the main menu",
                 examples=[{"given": [{"field": "User Type", "value": "A"}], "then": "the admin menu"}])
        [c] = specs.example_criteria([{"code": "REQ-F-001", "rules": [KEYS]}], {KEYS: r})
        self.assertEqual((c["given"], c["when"]), ("User Type: A", "the sign-on processes these inputs"))
        self.assertNotIn("other than", c["when"])

    def test_a_double_when_is_joined(self):
        r = rule("WHEN no error has been flagged, WHEN the account balance is zero or less, THE bill payment SHALL refuse it")
        self.assertEqual(specs.when_of(r), "no error has been flagged and the account balance is zero or less")


class LegacyInteractionTest(unittest.TestCase):
    """P4-07: the old screen's mechanics are legacy interaction, with no acceptance criterion; a business rule that only
    mentions a key keeps its criteria, with a note."""

    def test_rules_only_about_the_terminal_are_legacy_interaction(self):
        for text in ("WHEN the user presses any key other than Enter, PF3 or PF5, THE Transaction View SHALL show 'Invalid key pressed'",
                     "THE card detail screen SHALL place the cursor on the account field when it is invalid",
                     "WHEN the user presses PF8 and no further page exists, THE list SHALL keep the current page",
                     "WHEN the user presses PF3 on the list, THE list SHALL return to the main menu",
                     "WHEN the program is started without any session data (no commarea), THE list SHALL transfer to sign-on"):
            self.assertEqual(specs.class_for(rule(text)), specs.LEGACY, text)
        self.assertEqual(specs.class_for(rule("WHEN the Tran ID filter is not numeric, THE list SHALL show 'Tran ID must be Numeric'")), "business rule")
        self.assertEqual(specs.class_for(rule("WHEN control leaves on PF3, THE program SHALL pass the commarea", kind="technical")), "design note")

    def test_legacy_interaction_gets_no_criterion_and_a_mention_gets_a_note(self):
        mech = rule("WHEN the user presses any key other than Enter, THE screen SHALL show 'Invalid key pressed'", key="k1",
                    examples=[{"given": [{"field": "key", "value": "PF5"}], "then": "'Invalid key pressed'"}])
        save = rule("WHEN validated changes are confirmed with PF5, THE account update SHALL save them", kind="business", key="k2",
                    examples=[{"given": [{"field": "changes", "value": "valid"}], "then": "saved"}])
        found = specs.example_criteria([{"code": "REQ-F-001", "rules": ["k1", "k2"]}], {"k1": mech, "k2": save})
        self.assertEqual([c["rules"] for c in found], [["k2"]])
        self.assertIn("Legacy interaction: PF5", found[0]["note"])
        self.assertEqual(specs.requirement_class([mech]), specs.LEGACY)
        self.assertEqual(specs.requirement_class([mech, save]), "business rule")


class ScreensTest(unittest.TestCase):
    """P4-07: a journey screen with nothing of the capability is named as context, with no empty component table."""

    def test_only_screens_with_components_are_specified(self):
        modern = {"screens": [{"id": "S-BILL-PAY", "journeys": ["J1"], "replaces": ["COBIL0A"], "components": [{"id": "pay", "rules": [KEYS]}]},
                              {"id": "S-ACCOUNT-VIEW", "title": "Account", "journeys": ["J1"], "replaces": ["CACTVWA"], "components": [{"id": "x", "rules": ["other"]}]}]}
        journeys = [{"id": "J1", "capabilities": ["cap"]}]
        found, mine = specs.screens_for("cap", set(), {KEYS}, modern, journeys)
        self.assertEqual(([x["id"] for x in found], mine), (["S-BILL-PAY"], ["J1"]))
        self.assertEqual(specs.context_screens("cap", found, modern, journeys), [{"id": "S-ACCOUNT-VIEW", "title": "Account"}])
        md = package.screens_md({"screens": [], "context_screens": [{"id": "S-ACCOUNT-VIEW", "title": "Account"}], "runs_as": "online", "rules": []})
        self.assertIn("Also in its journeys, with nothing of this capability: Account (S-ACCOUNT-VIEW).", md)
        self.assertNotIn("| Component |", md)


def labelled(**over):
    s = {"id": "OATM-C19", "runs_as": "online and scheduled job", "screens": [{"id": "S-BILL-PAY", "title": "Pay", "purpose": "Pay a bill", "replaces": ["COBIL0A"], "components": [{"type": "button", "label": "Pay", "rules": [KEYS], "requirements": ["rec/x/REQ-F-001"]}]}],
         "requirements": [{"code": "REQ-F-001", "key": "rec/x/REQ-F-001", "class": "business rule", "rules": [KEYS]},
                          {"code": "REQ-F-002", "key": "rec/x/REQ-F-002", "class": "legacy interaction", "rules": ["k2"]}],
         "rules": [{"key": KEYS, "program": "COBIL00C", "class": "business rule"}, {"key": "k2", "program": "COBIL00C", "class": "legacy interaction",
                                                                                    "name": "Reject unsupported key", "mechanics": ["an unsupported key"]}],
         "design_notes": [], "contracts": [{"copybook": "ACCOUNTS", "role": "table", "programs": ["COBIL00C"]}],
         "acceptance": [], "touches": [], "req_ids": {"REQ-F-001": "OATM-REQ-F-001", "REQ-F-002": "OATM-REQ-F-002"},
         "rule_ids": {KEYS: "OATM-BR-001", "k2": "OATM-BR-002"}, "ac_ids": {}}
    s.update(over)
    return s


class PackageTasksTest(unittest.TestCase):
    """P4-08: every capability gets its service or job task; tables and entities are stored records; legacy interaction
    goes to the screen task."""

    def test_a_job_beside_the_screens_gets_its_task(self):
        ts = package.tasks(labelled())
        api = next(t for t in ts if t["role"] == "api")
        self.assertEqual(api["title"], "Build the services and the scheduled job")
        self.assertIn("OATM-REQ-F-001", api["requirements"])
        self.assertTrue(any("scheduled job: COBIL00C" in d for d in api["details"]))

    def test_tables_and_entities_are_stored_records(self):
        data = next(t for t in package.tasks(labelled()) if t["role"] == "data")
        self.assertIn("Stored records (file records, tables or entities): ACCOUNTS", data["details"][0])
        book = {"copybook": "ACCOUNTS", "file": "db/schema.sql", "records": [{"name": "accounts", "fields": [
            {"name": "id", "group": "", "pic": "integer", "usage": "", "says": "a whole number", "stack": {}}]}]}
        md = package.contracts_md(labelled(), {"ACCOUNTS": book})
        self.assertIn("Table of COBIL00C.", md)
        self.assertIn("| id |", md)
        self.assertNotIn("working storage", md)

    def test_legacy_interaction_goes_to_the_screen_task(self):
        ui = next(t for t in package.tasks(labelled()) if t["role"] == "ui-modernization")
        self.assertIn("OATM-REQ-F-002", ui["requirements"])
        md = package.screens_md(labelled())
        self.assertIn("**Legacy interaction to replace**", md)
        self.assertIn("OATM-BR-002 Reject unsupported key: an unsupported key.", md)


class CleanerScopeTest(unittest.TestCase):
    """P4-08: a package copied out for the team keeps the application's own e-mail addresses and IDs."""

    def test_the_package_scope_keeps_application_data_and_still_strips_the_account(self):
        from reframe.core.runfolder import new_run
        with tempfile.TemporaryDirectory() as tmp, mock.patch.dict(os.environ, {"REFRAME_HOME": tmp}):
            folder = new_run("demo")
            folder.update(project="demo", account="123456789012", profile="team-dev")
            text = "sample user@example.com, id 1f5b9b93-67ea-4ee8-9804-248082449101, account 123456789012, profile team-dev"
            narrow = Cleaner(folder, generic=False).clean(text)
            self.assertIn("user@example.com", narrow)
            self.assertIn("1f5b9b93-67ea-4ee8-9804-248082449101", narrow)
            self.assertNotIn("123456789012", narrow)
            self.assertNotIn("team-dev", narrow)
            self.assertEqual(Cleaner(folder, generic=False).left(narrow), [])
            self.assertIn("<email>", Cleaner(folder).clean(text))  # anything published is still cleaned of both


class GoldenValuesTest(unittest.TestCase):
    """P4-11: expected values read from the outcome; legacy interaction has no cases; unchecked is never equivalent."""

    def test_values_an_outcome_states(self):
        self.assertEqual(golden.expected_values("The output record's cycle debit (OUT-ACCT-CURR-CYC-DEBIT) is 2525.00."),
                         [{"field": "OUT-ACCT-CURR-CYC-DEBIT", "value": "2525.00", "kind": "money"}])
        self.assertEqual(golden.expected_values("the declined count is 2 and the declined total is 110.00"),
                         [{"field": "declined count", "value": "2", "kind": "count"}, {"field": "declined total", "value": "110.00", "kind": "money"}])
        self.assertEqual(golden.expected_values("Record B is printed before record A"), [])

    def test_a_case_compares_its_values_and_legacy_interaction_has_none(self):
        spec = {"id": "X-C01", "title": "x", "status": "draft", "runs_as": "scheduled job", "screens": [], "acceptance": [], "ac_ids": {}, "tables": [],
                "rule_ids": {"a": "X-BR-001", "b": "X-BR-002"},
                "rules": [{"key": "a", "class": "business rule", "kind": "business", "program": "P", "evidence": [],
                           "examples": [{"given": [], "then": "the account total resets to 0"}]},
                          {"key": "b", "class": "legacy interaction", "kind": "validation", "program": "P", "evidence": [],
                           "examples": [{"given": [], "then": "'Invalid key pressed'"}]}]}
        d = golden.dataset(spec)
        self.assertEqual([c["rule"] for c in d["cases"]], ["X-BR-001"])
        self.assertEqual(d["cases"][0]["expected"]["values"], [{"field": "account total", "value": "0", "kind": "count"}])
        report = golden_compare.compare(d, {"X-C01-GD-01": {"values": {"account total": "00"}}})
        self.assertEqual((report["counts"]["formatting"], report["equivalent"]), (1, True))
        report = golden_compare.compare(d, {"X-C01-GD-01": {"values": {"account total": "5"}}})
        self.assertEqual((report["counts"]["business"], report["equivalent"]), (1, False))

    def test_the_command_fails_while_cases_are_unchecked(self):
        d = {"dataset": "X-GD", "capability": "X", "expected_from": "the rules",
             "cases": [{"id": "X-GD-01", "expected": {"outcome": "the list is shown", "literals": [], "values": []}}]}
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            (tmp / "d.json").write_text(json.dumps(d))
            (tmp / "a.json").write_text(json.dumps({"X-GD-01": {"text": "shown"}}))
            script = Path(golden_compare.__file__)
            run = lambda *extra: subprocess.run([sys.executable, "-I", str(script), str(tmp / "d.json"), str(tmp / "a.json"), *extra],  # noqa: E731
                                                capture_output=True, text=True)
            first = run()
            self.assertEqual(first.returncode, 2)
            self.assertIn("1 case(s) had nothing to compare", first.stdout)
            self.assertEqual(run("--allow-unchecked").returncode, 0)


if __name__ == "__main__":
    unittest.main()
