"""P4-12: risk and replacement order (docs/pipeline-4.md, section 4 D11). Capabilities are ordered for replacement from
their risk and what they touch, read-only first and money, security and audit last, shared data and screens kept
together; the order and its reasons are on the design page and in the package's constitution and tasks."""
import unittest
from pathlib import Path

from reframe.design import order, pipeline
from tests.design.test_pipeline import RoundsTest


def cap(key, risk="", touches=(), books=(), screens=(), status="draft"):
    return {"key": key, "title": key.title(), "risk": risk, "touches": list(touches), "status": status,
            "contracts": [{"copybook": b} for b in books], "screens": [{"id": s} for s in screens]}


class OrderTest(unittest.TestCase):
    def test_read_only_first_then_updates_then_money_security_and_audit(self):
        found = order.order([cap("pay", "high", ["money"]), cap("report", "low", ["reporting_only"]), cap("update", "medium", ["updates_records"]),
                             cap("signon", "high", ["security"]), cap("inquiry", "low")])
        self.assertEqual([(p["key"], p["wave_name"]) for p in found["order"]],
                         [("report", "read-only"), ("inquiry", "read-only"), ("update", "updates"),
                          ("pay", "money, security and audit"), ("signon", "money, security and audit")])
        self.assertEqual(found["waves"], {"read-only": 2, "updates": 1, "money, security and audit": 2})
        first = found["order"][0]["reason"]
        self.assertEqual(first, "Read-only, so first: it touches reporting only; low risk.")
        self.assertIn("Money, security or audit, so last: it touches money; high risk.", found["order"][3]["reason"])

    def test_within_a_wave_lower_risk_then_final_first(self):
        found = order.order([cap("b", "medium", ["card_data"]), cap("a", "low", ["personal_data"], status="draft"),
                             cap("c", "low", ["personal_data"], status="final")])
        self.assertEqual([p["key"] for p in found["order"]], ["c", "a", "b"])

    def test_shared_data_and_screens_follow_at_once(self):
        found = order.order([cap("view", "low", books=["ACCT"]), cap("list", "low", screens=["S-LIST"]), cap("detail", "low", books=["ACCT"]),
                             cap("other", "low", screens=["S-LIST"])])
        self.assertEqual([p["key"] for p in found["order"]], ["view", "detail", "list", "other"])
        detail = next(p for p in found["order"] if p["key"] == "detail")
        self.assertEqual(detail["with"], "view")
        self.assertTrue(detail["reason"].endswith("Follows View: they share ACCT."))

    def test_sharing_never_pulls_a_capability_into_an_earlier_wave(self):
        found = order.order([cap("view", "low", books=["ACCT"]), cap("pay", "high", ["money"], books=["ACCT"]), cap("report", "low")])
        self.assertEqual([p["key"] for p in found["order"]], ["view", "report", "pay"])


class InThePackageTest(RoundsTest):
    """On the design fixture (sign-on, high risk for security; the account view, not rated): the page and the package."""

    def test_the_order_on_the_page_and_in_the_package(self):
        value = pipeline.run(self.folder, self.claude)
        placed = self.folder.load(order.FILE)["order"]
        self.assertEqual([p["key"] for p in placed], ["rec/Accounts/View#1", "rec/Access/SignOn#1"])  # security last
        page = self.folder.path("outputs/design/index.html").read_text()
        self.assertIn('<h2 id="order">Order of replacement</h2>', page)
        self.assertIn("Money, security or audit, so last: it touches security; high risk.", page)
        root = Path(value["package"]["path"])
        constitution = (root / "spec-kit/.specify/memory/constitution.md").read_text()
        self.assertIn("## Order of replacement", constitution)
        self.assertIn("6. Order of replacement: the order below", constitution)
        self.assertNotIn("will replace this when it exists", constitution)
        tasks = (root / "claude-code/tasks.md").read_text()
        self.assertLess(tasks.index("## VA-C01 View an account"), tasks.index("## SIG-C01 Sign on"))  # the account view's tasks come first
        self.assertIn("**Order of replacement:** 1 of 2, read-only. Read-only, so first: it touches nothing on the list; risk not rated.", tasks)
        kiro = next((root / "kiro/.kiro/specs").glob("*sign*/tasks.md")).read_text()
        self.assertIn("**Order of replacement:** 2 of 2, money, security and audit.", kiro)
        speckit = next((root / "spec-kit/specs").glob("*sign*/tasks.md")).read_text()
        self.assertIn("**Order of replacement:** 2 of 2", speckit)


def load_tests(loader, tests, pattern):
    suite = loader.loadTestsFromTestCase(OrderTest)
    suite.addTest(InThePackageTest("test_the_order_on_the_page_and_in_the_package"))
    return suite


if __name__ == "__main__":
    unittest.main()
