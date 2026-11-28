"""L1-03: a reconciliation in the stack's words (docs/any-legacy.md, section 5.3). The prompts and the source files come
from the stack profile; the evidence check, the audit and the expert's pack work on a non-mainframe fixture; for the
mainframe every prompt is exactly as before."""
import tempfile
import unittest
from pathlib import Path

from reframe.reconcile import audit, decide, describe, expert, inputs
from reframe.source import profile
from tests import stacks
from tests.reconcile.test_audit import AuditTest, Judge

PROMPTS = {"decide": decide.PROMPT, "describe": describe.PROMPT, "audit": audit.PROMPT, "expert": expert.GUIDE}


class WordsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def stack(self, name):
        return profile.profile_folder(stacks.write(Path(self.tmp.name) / name, stacks.FIXTURES[name]))

    def test_the_mainframe_prompts_are_exactly_as_before(self):
        mainframe = self.stack("mainframe")
        for name, text in PROMPTS.items():
            self.assertIs(profile.in_words(text, mainframe), text, name)
        before = profile.of_run(type("F", (), {"load": lambda self, name: None})())  # a run from before the profile
        self.assertIs(profile.in_words(decide.PROMPT, before), decide.PROMPT)

    def test_a_java_codebase_in_its_own_words(self):
        java = self.stack("java")
        text = profile.in_words(decide.PROMPT, java)
        self.assertIn("business reviewers who do not read Java and JSP", text)
        self.assertIn("follow a call, an include, an import or an inherited method if the decision depends on it", text)
        self.assertIn("from the source files of a legacy system", text)
        self.assertIn("an entry point from a route, a page or form", text)
        for mainframe_word in ("PERFORM", "copybook", "COBOL", "XCTL", "TYPRUN", "job card"):
            self.assertNotIn(mainframe_word, text)
        for name in ("describe", "audit"):
            self.assertNotIn("PERFORM", profile.in_words(PROMPTS[name], java), name)
            self.assertNotIn("XCTL", profile.in_words(PROMPTS[name], java), name)
        self.assertIn("C# and Razor", profile.in_words(decide.PROMPT, self.stack("dotnet")))
        # the business form of a rule stays as it is
        self.assertIn('"WHEN <condition>, THE <system part> SHALL <behaviour>"', text)


class SourceFilesTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = stacks.write(Path(self.tmp.name), stacks.JAVA_WEB)

    def test_the_profiles_languages_each_file_standing_for_itself(self):
        found = inputs.source_files(self.root, "java")
        self.assertEqual(sorted(found), sorted(p.upper() for p in [
            "src/main/java/org/demo/shop/web/OrderController.java", "src/main/java/org/demo/shop/service/OrderService.java",
            "src/main/java/org/demo/shop/model/Order.java", "src/main/java/org/demo/shop/jobs/NightlyReport.java",
            "src/main/webapp/WEB-INF/jsp/orders/list.jsp", "src/main/webapp/WEB-INF/jsp/orders/new.jsp"]))  # no vendor script, no pom
        self.assertEqual(found["SRC/MAIN/JAVA/ORG/DEMO/SHOP/SERVICE/ORDERSERVICE.JAVA"], ["src/main/java/org/demo/shop/service/OrderService.java"])
        self.assertEqual(dict(inputs.source_files(self.root)), {"SCHEMA": ["src/main/resources/schema.sql"]})  # read as a mainframe: only its Db2-style DDL

    def test_the_evidence_check_is_unchanged(self):
        self.assertEqual(decide.missing_evidence(["src/main/java/org/demo/shop/service/OrderService.java:13-15"], self.root), [])
        self.assertEqual(decide.missing_evidence(["src/main/java/org/demo/shop/service/OrderService.java:300"], self.root),
                         ["src/main/java/org/demo/shop/service/OrderService.java:300"])


class JavaAuditTest(AuditTest):
    """The audit and the expert's pack on a run whose stack is Java."""

    def setUp(self):
        super().setUp()
        legacy = self.folder.root / "claude" / "legacy" / "demo"
        stacks.write(legacy, stacks.JAVA_WEB)
        self.folder.save(profile.FILE, profile.profile_folder(legacy))

    def test_the_audit_asks_in_the_stacks_words(self):
        prompts = []

        class Seeing(Judge):
            def run(self, name, prompt, timeout=0, schema=None):
                prompts.append(prompt)
                return super().run(name, prompt, timeout, schema)

        judge = Seeing(self.root)
        audit.run(self.folder, judges={"opus": "o"}, say=lambda *_: None, make_claude=lambda model: judge)
        self.assertTrue(prompts)
        self.assertTrue(all("follow a call, an include, an import or an inherited method where the rule depends on it" in p for p in prompts))
        self.assertFalse(any("PERFORM" in p for p in prompts))

    def test_the_experts_pack_names_the_stack(self):
        judge = Judge(self.root)
        audit.run(self.folder, judges={"opus": "o", "sonnet": "s"}, say=lambda *_: None, make_claude=lambda model: judge)
        out = Path(tempfile.mkdtemp())
        self.addCleanup(lambda: __import__("shutil").rmtree(out, ignore_errors=True))
        expert.pack(self.folder, out)
        readme = (out / "README.md").read_text()
        self.assertIn("The source is Java and JSP (java).", readme)
        self.assertIn("The source is Java and JSP (java).", (out / "index.html").read_text())


def load_tests(loader, tests, pattern):
    suite = unittest.TestSuite()
    for case in (WordsTest, SourceFilesTest):
        suite.addTests(loader.loadTestsFromTestCase(case))
    suite.addTests(JavaAuditTest(name) for name in vars(JavaAuditTest) if name.startswith("test_"))
    return suite


if __name__ == "__main__":
    unittest.main()
