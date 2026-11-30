"""P4-14: a house design system in the modern screens, the prototype and the modern-screens page."""
import shutil
import tempfile
import unittest
from pathlib import Path

from reframe.design import modernpage, prototype, screens

COMPONENTS_MD = """# Components

- **Primary button**: starts the screen's main action
- `Data table`: rows and columns
- **Lookup field:** a text input with a search
- __Summary card__: a read-only group of values
- Status badge: a short state
"""


def house_screen(sid, replaces, parts):
    return {"id": sid, "title": sid, "purpose": "", "journeys": [], "replaces": replaces, "components": parts}


class HouseDesignSystemTest(unittest.TestCase):
    def setUp(self):
        self.context = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.context, True)
        (self.context / "design-system").mkdir()
        (self.context / "design-system" / "components.md").write_text(COMPONENTS_MD)

    def test_names_are_read_without_markdown(self):
        parts = screens.components(self.context)
        self.assertEqual(sorted(parts), ["data table", "lookup field", "primary button", "status badge", "summary card"])
        self.assertEqual(parts["lookup field"], "a text input with a search")  # the bold's closing marks after the colon are gone too
        self.assertEqual(screens.components(None), screens.COMPONENTS)  # with no context, Reframe's own

    def test_the_step_is_asked_for_each_components_kind_and_checked(self):
        data = {"components": screens.components(self.context), "kinds": screens.COMPONENTS, "rules": [], "requirements": [], "journeys": [],
                "legacy_screens": [{"screen": "A", "programs": ["P"], "fields": [], "keys": []}]}
        answer = {"screens": [house_screen("S-A", ["A"], [{"id": "go", "type": "Primary button", "kind": "button", "label": "Go"},
                                                         {"id": "rows", "type": "**data table**", "label": "Rows"},
                                                         {"id": "x", "type": "Data table", "kind": "spreadsheet", "label": "X"}])],
                  "mapping": [{"legacy_screen": "A", "legacy": "A", "kind": "screen", "how": "kept", "becomes": "S-A", "why": ""}]}
        found = screens.problems(answer, data)
        self.assertNotIn('S-A/go: kind "button" is not one of the "kinds"', found)
        self.assertIn('S-A/rows: kind "" is not one of the "kinds"', found)  # a house component needs its kind
        self.assertIn('S-A/x: kind "spreadsheet" is not one of the "kinds"', found)
        self.assertFalse([p for p in found if "is not a component of the design system" in p])  # "**data table**" is "data table"
        self.assertIn('"kinds"', screens.PROMPT)
        self.assertIn("kind", screens.SCHEMA["properties"]["screens"]["items"]["properties"]["components"]["items"]["properties"])

    def test_kinds_from_a_recorded_kind_a_type_or_the_types_words(self):
        cases = {("**primary button**", ""): "button", ("**data table**", ""): "table", ("**lookup field**", ""): "text",
                 ("**summary card**", ""): "display", ("**status badge**", ""): "display", ("Menu button", ""): "button",
                 ("Date picker", ""): "date", ("Search field", ""): "search", ("tile", "link"): "link", ("text", ""): "text"}
        for (kind_type, kind), expected in cases.items():
            self.assertEqual(screens.kind_of({"type": kind_type, "kind": kind}), expected, kind_type)
        self.assertEqual(screens.kind_of({"type": "Hero"}), "display")
        self.assertEqual(screens.kind_of({"type": "Hero", "goes_to": "S-B"}), "button")  # it opens a screen

    def test_the_prototype_draws_a_house_design_by_kind_and_starts_home_after_sign_in(self):
        modern = {"domains": {}, "screens": [
            house_screen("S-SIGN-IN", ["COSGN0A"], [{"id": "user", "type": "**lookup field**", "label": "User ID"},
                                                    {"id": "go", "type": "**primary button**", "label": "Sign in", "goes_to": "S-HOME"}]),
            house_screen("S-HOME", ["COMEN1A"], [{"id": "users", "type": "**primary button**", "label": "Users", "goes_to": "S-USERS"}]),
            house_screen("S-USERS", ["COUSR0A"], [{"id": "list", "type": "**data table**", "label": "Users", "shows": "User ID, Name"},
                                                  {"id": "edit", "type": "**primary button**", "label": "Edit", "goes_to": "S-USER-EDIT"},
                                                  {"id": "add", "type": "**primary button**", "label": "Add", "goes_to": "S-USER-EDIT"},
                                                  {"id": "home", "type": "**primary button**", "label": "Home", "goes_to": "S-HOME"}]),
            house_screen("S-USER-EDIT", ["COUSR2A"], [{"id": "name", "type": "**lookup field**", "label": "Name"},
                                                      {"id": "back", "type": "**primary button**", "label": "Back", "goes_to": "S-USERS"},
                                                      {"id": "home", "type": "**primary button**", "label": "Home", "goes_to": "S-HOME"}]),
            house_screen("S-SHELL", [], [{"id": "n", "type": "Nav link", "label": "Users", "goes_to": "S-USERS"}])]}
        data = prototype.build({"screens": []}, modern, {}, [], "demo")
        self.assertEqual((data["start"], data["home"]), ("S-SIGN-IN", "S-HOME"))  # not S-USERS, which has the most links out
        by_id = {s["id"]: {c["id"]: c for c in s["components"]} for s in data["screens"]}
        self.assertEqual(by_id["S-SIGN-IN"]["go"]["type"], "button")
        self.assertEqual(by_id["S-SIGN-IN"]["go"]["goes_to"], "S-HOME")
        self.assertEqual(by_id["S-SIGN-IN"]["go"]["component"], "primary button")  # the house's name, for reviewers
        self.assertEqual(by_id["S-SIGN-IN"]["user"]["type"], "text")
        self.assertEqual(by_id["S-USERS"]["list"]["type"], "table")
        self.assertEqual(by_id["S-USERS"]["list"]["columns"], ["User ID", "Name"])
        self.assertEqual([n["to"] for n in data["nav"]], ["S-USERS"])  # the shell's nav link is navigation

    def test_the_modern_screens_page_shows_the_house_name_and_draws_by_kind(self):
        drawn = modernpage._component({"type": "**primary button**", "label": "Sign in", "goes_to": "S-HOME"}, {"S-HOME": "Home"})
        self.assertIn('<span class="ctype">primary button</span>', drawn)
        self.assertIn('<span class="btn">Sign in</span>', drawn)
        self.assertNotIn("**", drawn)


if __name__ == "__main__":
    unittest.main()
