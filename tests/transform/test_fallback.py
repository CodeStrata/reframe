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
        answer, why, _ = fallback.check({"intent": "status", "reason": "AWS asks what to do about a running workflow", "sure": True},
                                     question(STATUS_ASKED), TEXTS)
        self.assertEqual(answer.text, fallback.FIXED["status"])
        self.assertIn("fallback chose 'status'", answer.reason)
        answer, _, _ = fallback.check({"intent": "option", "option": "**Continue waiting**", "reason": "keeps the job going", "sure": True},
                                   question(STATUS_ASKED), TEXTS)
        self.assertEqual(answer.text, "Continue waiting")
        answer, _, _ = fallback.check({"intent": "selection", "reason": "AWS asks again", "sure": True}, question("Which ones?"), TEXTS)
        self.assertEqual(answer.text, TEXTS["selection"])

    def test_an_option_is_matched_without_the_punctuation_that_ends_it(self):
        # run d97e64, 4 December 2026: the chosen option waited because AWS's item ended in "?" and the one before in ", or"
        asked = ("The workflow is ready to continue. Would you like me to:\n1. Check what specific input is needed, or\n"
                 "2. Resume execution of the next phase?")
        answer, why, _ = fallback.check({"intent": "option", "option": "Resume execution of the next phase", "reason": "moves on", "sure": True},
                                        question(asked), TEXTS)
        self.assertEqual(answer.text, "Resume execution of the next phase", why)
        self.assertIn("check what specific input is needed", fallback.listed(asked))
        self.assertEqual(fallback.items(asked), ["Check what specific input is needed", "Resume execution of the next phase"])
        answer, why, _ = fallback.check({"intent": "option", "option": "Resume execution", "reason": "x", "sure": True}, question(asked), TEXTS)
        self.assertIsNone(answer)  # still a whole item, never part of one
        self.assertIn("not one AWS listed", why)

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
            answer, why, _ = fallback.check(reply, question(text), {**TEXTS, "selection": "" if name == "no selection yet" else TEXTS["selection"]})
            self.assertIsNone(answer, name)
            self.assertIn(expected, why, name)


class AllAndSuggestTest(unittest.TestCase):  # 3 December 2026: AWS asked which of two readings, and "both" was no listed option
    ASKED = ("Before I proceed, I need clarification on one point:\n\n**\"Unassigned programs\"** can mean two different things:\n"
             "1. **Programs that are not in any business function** \u2014 standalone programs outside the catalog\n"
             "2. **Business functions placed in the \"No domain\" / \"Unclassified\" group** \u2014 functions in no domain\n\nWhich did you intend?")

    def test_all_of_them_is_composed_from_aws_own_items(self):
        answer, why, suggested = fallback.check({"intent": "all", "reason": "the run covers both", "sure": True}, question(self.ASKED), TEXTS)
        self.assertEqual(answer.text, "All of them, so the whole source is assessed: Programs that are not in any business function; "
                                      'Business functions placed in the "No domain" / "Unclassified" group.')
        self.assertEqual((why, suggested), ("", ""))

    def test_all_is_never_sent_to_a_risky_question_or_with_one_item(self):
        risky = "Which should I drop?\n- **Programs A**\n- **Programs B**"
        self.assertIsNone(fallback.check({"intent": "all", "reason": "x", "sure": True}, question(risky), TEXTS)[0])
        self.assertIsNone(fallback.check({"intent": "all", "reason": "x", "sure": True}, question("Which?\n- **Only one**"), TEXTS)[0])

    def test_an_unsure_but_safe_reply_is_offered_never_sent(self):
        answer, why, suggested = fallback.check({"intent": "all", "reason": "probably both", "sure": False}, question(self.ASKED), TEXTS)
        self.assertIsNone(answer)
        self.assertIn("not sure", why)
        self.assertTrue(suggested.startswith("All of them"))
        # an unsure reply that fails a check is not offered either
        risky = question("I will skip the 14 programs that failed. Do you want to proceed?")
        self.assertEqual(fallback.check({"intent": "proceed", "reason": "x", "sure": False}, risky, TEXTS)[2], "")

    def test_this_wording_is_now_a_recorded_shape(self):
        from reframe.transform import answers
        self.assertTrue(all(r.search(answers.plain(self.ASKED)) for r in answers.UNASSIGNED_READINGS))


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

    def test_an_unsure_suggestion_waits_as_option_one_for_the_person(self):
        d, waiting, calls = self.waiting_with({"intent": "status", "reason": "probably a status question", "sure": False})
        self.assertEqual(self.api.sent, [])
        pending = self.folder.load("question.json")
        self.assertEqual(pending["options"][0], "Send Claude's suggestion: " + fallback.FIXED["status"])
        self.assertEqual(pending["replies"][0], fallback.FIXED["status"])  # reframe answer 1 sends it
        self.assertEqual(self.folder.state["aws_fallback"]["suggested"], fallback.FIXED["status"])
        self.step(d, waiting)  # the next poll: the fallback is not asked again, and its suggestion stays on offer
        self.assertEqual(len(calls), 1)
        self.assertEqual(self.folder.load("question.json")["options"][0], "Send Claude's suggestion: " + fallback.FIXED["status"])
        self.assertIn("not sure", self.folder.load("question.json")["text"])

    def test_interactive_mode_never_uses_it(self):
        d, waiting, calls = self.waiting_with({"intent": "status", "reason": "r", "sure": True}, mode="interactive")
        self.assertEqual(calls, [])
        self.assertEqual(self.api.sent, [])


def load_tests(loader, tests, pattern):  # only this file's own tests, not DriverTest's again
    suite = unittest.TestSuite()
    for case in (CheckTest, AllAndSuggestTest, StepTest, DriverFallbackTest):
        suite.addTests(case(name) for name in vars(case) if name.startswith("test_"))
    return suite


if __name__ == "__main__":
    unittest.main()
