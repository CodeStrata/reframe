"""P1-29 (#553): a checked Claude step for AWS Transform's chat questions that no recorded shape covers. On by default in
autonomous mode (the owner's decision of 1 December 2026); the reply it chose is shown in reframe status and kept in the
decisions; anything that would cancel, reselect or drop part of the source, or that the step is unsure of, waits."""
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from reframe.claude.runner import ClaudeCode
from reframe.transform import fallback
from reframe.transform.answers import Question
from tests.transform.test_driver import DriverTest, snapshot, system

# AWS's third wording of the in-progress question on the run of 1 December 2026, before P1-28 recognised it
STATUS_ASKED = ("You've submitted this same request again. What would you like to do?\n\n- **Check status** – I can get you an "
                "update on the current workflow\n- **Continue waiting** – The system is working on extracting requirements\n\n"
                "What would be most helpful?")
TEXTS = {**fallback.FIXED, "selection": 'Reimagine business domain "Payments", and unassigned programs'}


def question(text, qid="m-9"):
    return Question(qid, "chat", text)


class CheckTest(unittest.TestCase):
    def test_a_fixed_reply_is_sent_and_a_listed_option_word_for_word(self):
        answer, why = fallback.check({"intent": "status", "reason": "AWS asks what to do about a running workflow", "sure": True},
                                     question(STATUS_ASKED), TEXTS)
        self.assertEqual(answer.text, fallback.FIXED["status"])
        self.assertIn("fallback chose 'status'", answer.reason)
        answer, _ = fallback.check({"intent": "option", "option": "**Continue waiting**", "reason": "keeps the job going", "sure": True},
                                   question(STATUS_ASKED), TEXTS)
        self.assertEqual(answer.text, "Continue waiting")
        answer, _ = fallback.check({"intent": "selection", "reason": "AWS asks again", "sure": True}, question("Which ones?"), TEXTS)
        self.assertEqual(answer.text, TEXTS["selection"])

    def test_anything_risky_or_unsure_waits_for_the_person(self):
        cancel = question("Would you like me to cancel the current job and start over? Please confirm.")
        cases = {
            "wait": ({"intent": "wait", "reason": "unclear", "sure": True}, STATUS_ASKED, "chose to wait"),
            "not sure": ({"intent": "proceed", "reason": "maybe", "sure": False}, STATUS_ASKED, "not sure"),
            "yes to a cancel": ({"intent": "proceed", "reason": "confirm", "sure": True}, cancel.text, "cancelling"),
            # the risk is before the closing line: "proceed" would drop source (release review, 3 December 2026)
            "yes to a drop above the question": ({"intent": "proceed", "reason": "confirm", "sure": True},
                                                 "I will leave out the 14 programs that failed to parse and skip them.\n\nDo you want to proceed?",
                                                 "cancelling, stopping or leaving"),
            "a harmless option of a cancel question": ({"intent": "option", "option": "Yes", "reason": "x", "sure": True},
                                                       "Should I cancel it and restart with a smaller selection?\n- Yes\n- No, keep waiting",
                                                       "cancelling, stopping or leaving"),
            "words that are only part of an item": ({"intent": "option", "option": "status", "reason": "x", "sure": True},
                                                    STATUS_ASKED, "not one AWS listed"),
            "recover is not the step's": ({"intent": "recover", "reason": "x", "sure": True}, STATUS_ASKED, "chose to wait"),
            "an option AWS did not list": ({"intent": "option", "option": "Reimagine everything twice", "reason": "x", "sure": True},
                                           STATUS_ASKED, "not one AWS listed"),
            "a risky option": ({"intent": "option", "option": "Cancel and restart", "reason": "x", "sure": True},
                               "Options:\n- **Cancel and restart** the reimagine\n- **Check status**", "cancel"),
            "an unknown intent": ({"intent": "delete_job", "reason": "x", "sure": True}, STATUS_ASKED, "chose to wait"),
            "no selection yet": ({"intent": "selection", "reason": "x", "sure": True}, "Which ones?", "no reply for 'selection'"),
        }
        for name, (reply, text, expected) in cases.items():
            answer, why = fallback.check(reply, question(text), {**TEXTS, "selection": "" if name == "no selection yet" else TEXTS["selection"]})
            self.assertIsNone(answer, name)
            self.assertIn(expected, why, name)


class StepTest(unittest.TestCase):
    def test_the_step_has_no_tools_no_plugin_and_a_fixed_form(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = SimpleNamespace(root=Path(tmp), state={"region": "us-east-1"})
            claude = fallback._claude(folder, "subscription")
            argv = claude.argv("prompt", schema=fallback.SCHEMA)
            self.assertNotIn("--plugin-dir", argv)
            denied = json.loads((Path(tmp) / "aws-fallback" / "policy.json").read_text())["permissions"]["deny"]
            for tool in ("Bash", "Read", "Edit", "Write", "WebFetch", "WebSearch"):
                self.assertIn(tool, denied)
        self.assertIn("--plugin-dir", ClaudeCode(Path("/w"), Path("/p"), Path("/plugin"), Path("/l"), {}).argv("x"))
        self.assertEqual(set(fallback.SCHEMA["properties"]["intent"]["enum"]), set(fallback.INTENTS))
        for words in ("never cancels", "word for word", "\"wait\""):
            self.assertIn(words, fallback.PROMPT.format(intent=fallback.INTENT, question="q", chat="c", plan="p") + fallback.INTENT)

    def test_a_step_that_did_not_finish_sends_nothing(self):
        failed = SimpleNamespace(run=lambda *a, **k: SimpleNamespace(ok=False), structured=lambda step: None)
        self.assertIsNone(fallback.ask(failed, Path("/tmp"), question(STATUS_ASKED), [], {}))
        done = SimpleNamespace(run=lambda *a, **k: SimpleNamespace(ok=True), structured=lambda step: {"intent": "status", "reason": "r", "sure": True})
        self.assertEqual(fallback.ask(done, Path("/tmp"), question(STATUS_ASKED), [system("a", "hi", "1")], {"steps": []})["intent"], "status")


class DriverFallbackTest(DriverTest):
    def waiting_with(self, reply, mode="autonomous"):
        calls = []

        def chosen(q, messages, plan, texts):
            calls.append((q.id, sorted(texts)))
            return fallback.check(reply, q, texts)
        d = self.driver(mode)
        d.fallback = chosen
        d._ensure_job()
        waiting = snapshot("AWAITING_HUMAN_INPUT", [("Discover business functions", "PENDING_HUMAN_INPUT")])
        self.step(d, waiting, system("m9", STATUS_ASKED, "2026-12-01T13:43:39"))
        return d, waiting, calls

    def test_an_unrecognised_question_is_answered_by_the_fallback_and_shown(self):
        d, waiting, calls = self.waiting_with({"intent": "status", "reason": "AWS asks about a running workflow", "sure": True})
        self.assertEqual(self.api.sent[-1]["text"], fallback.FIXED["status"])
        self.assertIsNone(self.folder.load("question.json"))
        shown = self.folder.state["aws_fallback"]
        self.assertEqual((shown["message"], shown["replied"]), ("m9", fallback.FIXED["status"]))
        self.assertTrue(any("fallback chose 'status'" in str(x.get("reason") or x.get("why")) for x in self.folder.load("decisions.json")))
        self.assertNotIn("recover", calls[0][1])  # asking AWS to cancel and restart is the driver's own recovery, sent once

    def test_a_reply_it_will_not_send_waits_for_the_person_with_why(self):
        d, waiting, calls = self.waiting_with({"intent": "wait", "reason": "this could cancel the job", "sure": True})
        self.assertEqual(self.api.sent, [])
        pending = self.folder.load("question.json")
        self.assertIn("Reframe's fallback sent nothing: the step chose to wait: this could cancel the job", pending["text"])
        self.step(d, waiting)
        self.assertEqual(len(calls), 1)  # asked once per message, not on every poll
        self.assertIsNone(self.folder.state["aws_fallback"]["replied"])

    def test_interactive_mode_never_uses_it(self):
        d, waiting, calls = self.waiting_with({"intent": "status", "reason": "r", "sure": True}, mode="interactive")
        self.assertEqual(calls, [])
        self.assertEqual(self.api.sent, [])


def load_tests(loader, tests, pattern):  # only this file's own tests, not DriverTest's again
    suite = unittest.TestSuite()
    for case in (CheckTest, StepTest, DriverFallbackTest):
        suite.addTests(case(name) for name in vars(case) if name.startswith("test_"))
    return suite


if __name__ == "__main__":
    unittest.main()
