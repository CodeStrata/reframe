"""L1-05: screens and flow from any stack (docs/any-legacy.md, section 5.4). The general reader lists each view's fields
and actions, and the routes and links between them, each citing lines and checked; patterns that settle a link need no
model; what fails twice is unresolved. The journeys, modern screens and prototype then work as on the mainframe."""
import os
import re
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from reframe.core.runfolder import new_run
from reframe.design import general, pipeline
from reframe.source import profile
from tests import stacks
from tests.design.test_specs import written
from tests.reconcile.test_decide import FakeClaude

FIELD = re.compile(r"<input[^>]*\bname=\"(\w+)\"[^>]*>|TextBoxFor\(m => m\.(\w+)")
ACTION = re.compile(r"<button[^>]*>([^<]+)</button>|<a href=\"([^\"]+)\">([^<]+)</a>|ActionLink\(\"([^\"]+)\", \"(\w+)\"")


def read_views(data):
    """What the reader's step answers: the fields and actions of each view, with the lines they are on."""
    files = []
    for f in data["files"]:
        fields, actions = [], []
        for row in f["lines"].splitlines():
            n, _, line = row.strip().partition(" ")
            for m in FIELD.finditer(line):
                name = m.group(1) or m.group(2)
                fields.append({"name": name, "label": name.title(), "kind": "input", "validation": "required" if "required" in line else "", "line": int(n)})
            for m in ACTION.finditer(line):
                if m.group(1):
                    actions.append({"label": m.group(1).strip(), "kind": "submit", "target": "", "line": int(n)})
                else:
                    actions.append({"label": m.group(3) or m.group(4), "kind": "link", "target": m.group(2) or m.group(5), "line": int(n)})
        files.append({"file": f["file"], "title": Path(f["file"]).stem.title(), "fields": fields, "actions": actions})
    return {"files": files}


def wrong_lines(data):
    answer = read_views(data)
    for f in answer["files"]:
        for x in f["fields"]:
            x["line"] = 999
    return answer


def journeys_for(data):
    screens = [s["screen"] for s in data["screens"]]
    return {"journeys": [{"name": f"Work with {data['domain']['name']}", "role": "user", "goal": "Get it done",
                          "steps": [{"screen": s, "action": "Use it"} for s in screens],
                          "capabilities": [c["key"] for c in data["capabilities"]],
                          "requirements": [c["requirements"][0]["key"] for c in data["capabilities"] if c["requirements"]]}] if screens else [],
            "unused": []}


def safe(text):
    return re.sub(r"[^A-Za-z0-9]+", "-", text).strip("-")


def screens_for(data):
    found, mapping = [], []
    for s in data["legacy_screens"]:
        sid = f"S-{s['screen']}"
        parts = [{"id": f"f-{safe(f['field'])}", "type": "text", "label": f["label"] or f["field"]} for f in s["fields"]]
        parts += [{"id": f"k-{safe(k['key'])}", "type": "button", "label": k["says"] or k["key"]} for k in s["keys"]]
        if parts:
            parts[0]["rules"] = [r["key"] for r in data["rules"] if r["kind"] == "validation" and r["program"] in s["programs"]]
        found.append({"id": sid, "title": s["title"], "purpose": "p", "journeys": [j["id"] for j in data["journeys"]][:1], "replaces": [s["screen"]],
                      "components": parts or [{"id": "c-page", "type": "text", "label": s["title"]}]})
        mapping.append({"legacy_screen": s["screen"], "legacy": s["screen"], "kind": "screen", "how": "kept", "becomes": sid, "why": "w"})
        mapping += [{"legacy_screen": s["screen"], "legacy": f["field"], "kind": "field", "how": "kept", "becomes": f"{sid}/f-{safe(f['field'])}", "why": "w"}
                    for f in s["fields"]]
        mapping += [{"legacy_screen": s["screen"], "legacy": k["key"], "kind": "key", "how": "kept", "becomes": f"{sid}/k-{safe(k['key'])}", "why": "w"}
                    for k in s["keys"]]
    return {"screens": found, "mapping": mapping}


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        env = mock.patch.dict(os.environ, {"REFRAME_HOME": self.tmp.name})
        env.start()
        self.addCleanup(env.stop)

    def run_for(self, name, reader=read_views):
        self.folder = new_run(name.replace("-", ""))
        self.folder.update(project="shop", tools="claude")
        self.legacy = stacks.write(self.folder.root / "claude" / "legacy" / "shop", stacks.FIXTURES[name])
        self.stack = profile.profile_folder(self.legacy)
        self.folder.save(profile.FILE, self.stack)
        from tests.design.test_schema import read_entities
        self.claude = FakeClaude(reader=reader, journeys=journeys_for, screens=screens_for, specs=written, schema=read_entities)
        self.claude.root = self.folder.root / "claude"
        views = profile.files_with(self.legacy, "ui")
        found = general.read_screens(self.folder, self.claude, self.legacy, views, self.stack["words"]["languages"])
        linked = general.read_flow(self.folder, self.claude, self.legacy, found, self.stack)
        return found, linked


class ReaderTest(Base):
    def test_java_screens_fields_and_actions_each_citing_its_line(self):
        found, _ = self.run_for("java")
        by = {s["map"]: s for s in found["screens"]}
        self.assertEqual(sorted(by), ["ORDERS-LIST", "ORDERS-NEW"])
        form = by["ORDERS-NEW"]
        self.assertEqual([(f["name"], f["kind"], f["validation"], f["line"]) for f in form["fields"]],
                         [("customer", "input", "required", 4), ("quantity", "input", "", 5)])
        self.assertEqual([k["key"] for k in form["keys"]["shown"]], ["Place order", "Back"])
        self.assertEqual(found["steps"], 1)  # one batch of view files, one step
        self.assertEqual([c[0] for c in self.claude.other_calls], ["reader-screens-b1"])

    def test_java_links_by_pattern_with_no_model(self):
        found, linked = self.run_for("java")
        links = {(x["kind"], x["from"], x["to"]) for x in linked["links"]}
        jsp = "src/main/webapp/WEB-INF/jsp/orders/"
        self.assertIn(("href", jsp + "list.jsp", "/orders/new"), links)  # an href to a route
        self.assertIn(("renders", "/orders/new", jsp + "new.jsp"), links)  # the route's handler returns "orders/new"
        self.assertIn(("form", jsp + "new.jsp", "/orders/new"), links)  # the form's action
        self.assertIn(("redirect", "/orders/new", "/orders"), links)  # "redirect:/orders"
        self.assertEqual(linked["counts"]["by_model"], 0)
        self.assertEqual(linked["unresolved"], [])
        self.assertEqual(general.check(linked, self.legacy), [])  # every line exists, every end is a route or a file
        self.assertEqual(linked["screens_of_programs"]["/orders"], ["ORDERS-LIST"])
        self.assertEqual({r["screen"]: r["reached"] for r in linked["reach"]}, {"ORDERS-LIST": "navigated", "ORDERS-NEW": "navigated"})
        new = next(s for s in found["screens"] if s["map"] == "ORDERS-NEW")  # the code behind the form: its controller and the service it uses
        self.assertEqual([p["name"] for p in new["programs"]], [jsp + "new.jsp", "src/main/java/org/demo/shop/web/OrderController.java",
                                                                "src/main/java/org/demo/shop/model/Order.java",
                                                                "src/main/java/org/demo/shop/service/OrderService.java"])
        keys = {(k["screen"], k["key"]): k["to"] for k in linked["keys"]}
        self.assertEqual(keys[("ORDERS-NEW", "Back")], ["/orders"])

    def test_dotnet_by_its_conventions(self):
        found, linked = self.run_for("dotnet")
        self.assertEqual(sorted(s["map"] for s in found["screens"]), ["ORDERS-CREATE", "ORDERS-INDEX"])
        links = {(x["kind"], x["from"], x["to"]) for x in linked["links"]}
        self.assertIn(("renders", "/Orders/Index", "Shop/Views/Orders/Index.cshtml"), links)  # View() renders Views/Orders/Index
        self.assertIn(("href", "Shop/Views/Orders/Index.cshtml", "/Orders/Create"), links)  # Html.ActionLink("New order", "Create")
        self.assertIn(("redirect", "/Orders/Create", "/Orders/Index"), links)  # RedirectToAction("Index")
        self.assertEqual(general.check(linked, self.legacy), [])

    def test_php_pages_and_a_redirect(self):
        found, linked = self.run_for("web-script")
        self.assertEqual([s["map"] for s in found["screens"]], ["INDEX"])
        links = {(x["kind"], x["from"], x["to"]) for x in linked["links"]}
        self.assertIn(("form", "index.php", "/orders.php"), links)
        self.assertIn(("redirect", "/orders.php", "/index.php"), links)  # header('Location: index.php')
        self.assertEqual(linked["screens_of_programs"]["/orders.php"], ["INDEX"])  # a handler that renders nothing leads where it redirects

    def test_an_answer_that_fails_twice_is_kept_unresolved_never_guessed(self):
        found, _ = self.run_for("java", reader=wrong_lines)
        self.assertEqual([c[0] for c in self.claude.other_calls], ["reader-screens-b1", "reader-screens-b1-retry"])
        retry = self.claude.other_calls[1][2]
        self.assertIn("does not have", retry)  # asked again with the reasons
        self.assertTrue(all(s["fields"] == [] and s["problems"] for s in found["screens"]))

    def test_a_link_no_pattern_settles_goes_to_a_checked_step(self):
        self.folder = new_run("shopx")
        self.folder.update(project="shop", tools="claude")
        files = {**stacks.JAVA_WEB, "src/main/webapp/WEB-INF/jsp/orders/list.jsp": stacks.JAVA_WEB["src/main/webapp/WEB-INF/jsp/orders/list.jsp"]
                 .replace('<a href="/orders/new">', '<a href="${ctx}/legacy/start.do">')}
        self.legacy = stacks.write(self.folder.root / "claude" / "legacy" / "shop", files)
        stack = profile.profile_folder(self.legacy)
        answers = []

        def reader(data):
            if "links" in data:
                answers.append(data)
                return {"links": [{"id": x["id"], "to": "ORDERS-NEW", "lines": [x["lines"][0]]} for x in data["links"]]}
            return read_views(data)

        claude = FakeClaude(reader=reader)
        claude.root = self.folder.root / "claude"
        found = general.read_screens(self.folder, claude, self.legacy, profile.files_with(self.legacy, "ui"), "Java and JSP")
        linked = general.read_flow(self.folder, claude, self.legacy, found, stack)
        self.assertEqual([x["written"] for x in answers[0]["links"]], ["${ctx}/legacy/start.do"])
        model = [x for x in linked["links"] if x["how"] == "model"]
        self.assertEqual([(x["from"], x["to"]) for x in model], [("src/main/webapp/WEB-INF/jsp/orders/list.jsp", "src/main/webapp/WEB-INF/jsp/orders/new.jsp")])
        self.assertEqual(linked["counts"]["by_model"], 1)


class PatternsFoundLiveTest(unittest.TestCase):
    """Link patterns found on JPetStore 6 and eShopModernizing (L1-09), each settled with no model."""

    def flow(self, files):
        root = stacks.write(Path(tempfile.mkdtemp()), files)
        self.addCleanup(lambda: __import__("shutil").rmtree(root, ignore_errors=True))
        stack = profile.profile_folder(root)
        taken = set()
        views = profile.files_with(root, "ui")
        screens = {"screens": [general.as_screen(v, {"title": v, "fields": [], "actions": []}, general.screen_id(v, taken), []) for v in views]}
        return general.read_flow(None, None, root, screens, stack, plan_only=True), root

    def test_a_view_returned_through_a_constant_from_a_long_method(self):
        filler = "\n".join(f"    int step{n} = {n};" for n in range(60))
        found, root = self.flow({
            "src/main/java/demo/web/OrderController.java": "package demo.web;\n@Controller\n@RequestMapping(\"/order\")\npublic class OrderController {\n"
            "  private static final String CONFIRM_VIEW = \"order/ConfirmOrder\";\n  @PostMapping(\"/new\")\n  public String create() {\n"
            + filler + "\n    return CONFIRM_VIEW;\n  }\n}\n",
            "src/main/webapp/WEB-INF/jsp/order/ConfirmOrder.jsp": "<html><body><form action=\"/order/new\"></form></body></html>\n"})
        self.assertIn(("renders", "/order/new", "src/main/webapp/WEB-INF/jsp/order/ConfirmOrder.jsp"),
                      {(x["kind"], x["from"], x["to"]) for x in found["links"]})

    def test_web_forms_routes_by_name_the_application_root_and_url_action(self):
        found, root = self.flow({
            "Shop/App_Start/RouteConfig.cs": "public class RouteConfig {\n  public static void Register(RouteCollection routes) {\n"
            "    routes.MapPageRoute(\"EditProductRoute\", \"Catalog/Edit/{id}\", \"~/Catalog/Edit.aspx\");\n  }\n}\n",
            "Shop/Default.aspx": "<html><body><form runat=\"server\"><a href='<%# GetRouteUrl(\"EditProductRoute\", new {id = 1}) %>'>Edit</a></form></body></html>\n",
            "Shop/Catalog/Edit.aspx": "<html><body><form runat=\"server\"><a href=\"~\">Back</a></form></body></html>\n",
            "Mvc/Controllers/CatalogController.cs": "public class CatalogController : Controller {\n  public ActionResult Index() {\n    return View();\n  }\n}\n",
            "Mvc/Views/Catalog/Index.cshtml": "<a href=\"@Url.Action(\"index\", \"catalog\")\">Home</a>\n<form></form>\n"})
        links = {(x["kind"], x["from"], x["to"]) for x in found["links"]}
        self.assertIn(("href", "Shop/Default.aspx", "/Catalog/Edit/{id}"), links)  # GetRouteUrl by the route's name
        self.assertIn(("renders", "/Catalog/Edit/{id}", "Shop/Catalog/Edit.aspx"), links)
        self.assertIn(("href", "Shop/Catalog/Edit.aspx", "/"), links)  # ~ is the application's root, Default.aspx
        self.assertIn(("href", "Mvc/Views/Catalog/Index.cshtml", "/Catalog/Index"), links)  # Url.Action, matched in any case
        self.assertEqual(found["unresolved"], [])
        self.assertEqual(general.check(found, root), [])

    def test_an_included_header_is_part_of_each_page_not_a_screen(self):
        jsp = "src/main/webapp/WEB-INF/jsp/"
        files = {
            "src/main/java/demo/web/CatalogController.java": "package demo.web;\n@Controller\n@RequestMapping(\"/catalog\")\npublic class CatalogController {\n"
            "  @GetMapping(\"\")\n  public String home() {\n    return \"catalog/Main\";\n  }\n}\n",
            "src/main/java/demo/web/AccountController.java": "package demo.web;\n@Controller\n@RequestMapping(\"/account\")\npublic class AccountController {\n"
            "  @GetMapping(\"/new\")\n  public String form() {\n    return \"account/NewAccountForm\";\n  }\n}\n",
            jsp + "common/IncludeTop.jsp": "<div id=\"header\">\n<a href=\"/catalog\">Home</a>\n<a href=\"/account/new\">Register</a>\n</div>\n",
            jsp + "catalog/Main.jsp": "<%@ include file=\"../common/IncludeTop.jsp\"%>\n<h2>Pick a category</h2>\n",
            jsp + "account/IncludeAccountFields.jsp": "<input name=\"firstName\"/>\n",
            jsp + "account/NewAccountForm.jsp": "<%@ include file=\"../common/IncludeTop.jsp\"%>\n<form action=\"/account/new\">\n"
            "<%@ include file=\"IncludeAccountFields.jsp\"%>\n</form>\n"}
        root = stacks.write(Path(tempfile.mkdtemp()), files)
        self.addCleanup(lambda: __import__("shutil").rmtree(root, ignore_errors=True))
        views = profile.files_with(root, "ui")
        self.assertEqual(general.includes(root, views), {jsp + "catalog/Main.jsp": [jsp + "common/IncludeTop.jsp"],
                                                         jsp + "account/NewAccountForm.jsp": [jsp + "common/IncludeTop.jsp", jsp + "account/IncludeAccountFields.jsp"]})
        taken: set[str] = set()
        answers = {jsp + "common/IncludeTop.jsp": {"title": "Header", "fields": [], "actions": [{"label": "Register", "kind": "link", "target": "/account/new", "line": 3}]},
                   jsp + "account/IncludeAccountFields.jsp": {"title": "Fields", "fields": [{"name": "firstName", "kind": "input", "line": 1}], "actions": []}}
        screens = {"screens": [general.as_screen(v, answers.get(v, {"title": v, "fields": [], "actions": []}), general.screen_id(v, taken), []) for v in views]}
        found = general.read_flow(None, None, root, screens, profile.profile_folder(root), plan_only=True)
        self.assertEqual(sorted(s["map"] for s in screens["screens"]), ["ACCOUNT-NEWACCOUNTFORM", "CATALOG"])  # no screen for a fragment
        self.assertEqual(found["fragments"], {jsp + "account/IncludeAccountFields.jsp": ["ACCOUNT-NEWACCOUNTFORM"],
                                              jsp + "common/IncludeTop.jsp": ["ACCOUNT-NEWACCOUNTFORM", "CATALOG"]})
        form = next(s for s in screens["screens"] if s["map"] == "ACCOUNT-NEWACCOUNTFORM")
        self.assertEqual([(f["name"], f["from"]) for f in form["fields"]], [("firstName", jsp + "account/IncludeAccountFields.jsp")])
        self.assertEqual(found["screens_of_programs"][jsp + "common/IncludeTop.jsp"], ["ACCOUNT-NEWACCOUNTFORM", "CATALOG"])  # its links leave every page
        self.assertEqual({(k["screen"], k["key"]): k["to"] for k in found["keys"]}[("CATALOG", "Register")], ["/account/new"])
        self.assertEqual({r["screen"] for r in found["reach"]}, {"ACCOUNT-NEWACCOUNTFORM", "CATALOG"})
        self.assertEqual(general.check(found, root), [])

    def test_layouts_partials_master_pages_user_controls_and_php_includes(self):
        files = {
            "Mvc/Views/_ViewStart.cshtml": "@{\n    Layout = \"~/Views/Shared/_Layout.cshtml\";\n}\n",
            "Mvc/Views/Shared/_Layout.cshtml": "<html><body>@RenderBody()</body></html>\n",
            "Mvc/Views/Shared/_pagination.cshtml": "<a href=\"?page=2\">Next</a>\n",
            "Mvc/Views/Catalog/Index.cshtml": "@Html.Partial(\"_pagination\")\n<form></form>\n",
            "Shop/Site.Master": "<html><body><asp:ContentPlaceHolder ID=\"Main\" runat=\"server\"/></body></html>\n",
            "Shop/Default.aspx": "<%@ Page MasterPageFile=\"~/Site.Master\" %>\n<%@ Register Src=\"~/Pager.ascx\" TagPrefix=\"uc\" TagName=\"Pager\" %>\n<form runat=\"server\"></form>\n",
            "Shop/Pager.ascx": "<a href=\"Default.aspx\">First</a>\n",
            "site/index.php": "<?php include 'header.php'; ?>\n<form action=\"index.php\"></form>\n",
            "site/header.php": "<a href=\"index.php\">Home</a>\n"}
        root = stacks.write(Path(tempfile.mkdtemp()), files)
        self.addCleanup(lambda: __import__("shutil").rmtree(root, ignore_errors=True))
        found = general.includes(root, sorted(files))
        self.assertEqual(found["Mvc/Views/Catalog/Index.cshtml"], ["Mvc/Views/Shared/_pagination.cshtml", "Mvc/Views/Shared/_Layout.cshtml"])
        self.assertEqual(found["Shop/Default.aspx"], ["Shop/Site.Master", "Shop/Pager.ascx"])
        self.assertEqual(found["site/index.php"], ["site/header.php"])
        self.assertNotIn("Mvc/Views/_ViewStart.cshtml", found)  # its layout goes to the views under it

    def test_layouts_partials_master_pages_and_controls_are_never_screens(self):  # L1-09: eShop's _ViewStart and Site.Mobile.Master
        files = {"Mvc/Views/_ViewStart.cshtml": "@{\n    Layout = \"~/Views/Shared/_Layout.cshtml\";\n}\n",
                 "Mvc/Views/Shared/_Layout.cshtml": "<html><body><a href=\"/\">Home</a>@RenderBody()</body></html>\n",
                 "Mvc/Views/Catalog/Index.cshtml": "<h2>Catalog</h2>\n",
                 "Shop/Site.Mobile.Master": "<html><body></body></html>\n",
                 "Shop/Default.aspx": "<form runat=\"server\"></form>\n"}
        root = stacks.write(Path(tempfile.mkdtemp()), files)
        self.addCleanup(lambda: __import__("shutil").rmtree(root, ignore_errors=True))
        taken: set[str] = set()
        screens = {"screens": [general.as_screen(v, {"title": v, "fields": [], "actions": []}, general.screen_id(v, taken), []) for v in sorted(files)]}
        found = general.read_flow(None, None, root, screens, profile.profile_folder(root), plan_only=True)
        self.assertEqual(sorted(s["file"] for s in screens["screens"]), ["Mvc/Views/Catalog/Index.cshtml", "Shop/Default.aspx"])
        self.assertEqual(found["fragments"]["Shop/Site.Mobile.Master"], [])  # a part of no page: switched in at run time
        self.assertEqual(found["fragments"]["Mvc/Views/Shared/_Layout.cshtml"], ["CATALOG-INDEX"])

    def test_short_screen_ids_longer_only_where_two_share_a_name(self):
        taken = set()
        self.assertEqual(general.screen_id("eShopLegacyMVCSolution/src/eShopLegacyMVC/Views/Shared/_Layout.cshtml", taken), "SHARED-LAYOUT")
        self.assertEqual(general.screen_id("eShopLegacyMVCSolution/src/eShopLegacyMVC/Views/Catalog/Create.cshtml", taken), "CATALOG-CREATE")
        self.assertEqual(general.screen_id("eShopLegacyWebFormsSolution/src/eShopLegacyWebForms/Catalog/Create.aspx", taken),
                         "ESHOPLEGACYWEBFORMS-CATALOG-CREATE")


class WordsTest(unittest.TestCase):
    def test_the_designs_prompts_in_the_stacks_words(self):
        from reframe.design import journeys, screens, specs
        java = {"family": "java", "words": {"languages": "Java and JSP", "follow": "a call", "program": "source file"}}
        for name, text in (("journeys", journeys.PROMPT), ("screens", screens.PROMPT), ("specs", specs.PROMPT)):
            self.assertIs(profile.in_words(text, {"family": "mainframe"}), text, name)  # the mainframe's prompts are as before
            out = profile.in_words(text, java)
            for word in ("3270", "mainframe", "F3", "COSGN0A", "function key", "VSAM", "map name"):
                self.assertNotIn(word, out, name)


class RoundTest(Base):
    """A whole design round on the Java fixture: the journeys, modern screens, prototype and specifications work from the
    screens and flow the general reader gives them."""

    def test_a_design_round_on_java(self):
        self.run_for("java")
        fee = "rec/u:order/1"
        self.folder.save("outputs/reconcile/rules.json", {"rules": [{
            "key": fee, "program": "src/main/java/org/demo/shop/service/OrderService.java", "function": "Orders/Place", "kind": "validation",
            "name": "Customer required", "confidence": "high", "text": "WHEN no customer is given, THE order SHALL be refused with 'A customer is required'",
            "covers": ["u/c"], "evidence": ["src/main/java/org/demo/shop/service/OrderService.java:20"], "entry": [], "examples": []}]})
        self.folder.save("outputs/reconcile/requirements.json", {"complete": True, "domains": [{"key": "orders", "name": "Orders", "functions": ["Orders/Place"]}],
                                                                 "names": {"Orders/Place": {"name": "Place orders"}},
                                                                 "functions": {"Orders/Place": {"capabilities": [{
                                                                     "number": 1, "title": "Place an order", "story": "As a customer, I want to order", "risk": "",
                                                                     "touches": [], "questions": [], "tables": [],
                                                                     "requirements": [{"code": "REQ-F-001", "kind": "functional", "pattern": "unwanted behaviour",
                                                                                       "rules": [fee], "text": "If no customer is given, then the system shall refuse the order."}]}]}}})
        self.folder.save("reconcile/questions.json", {"questions": []})
        self.folder.save("snapshot.json", {"sha256": "abc"})
        value = pipeline.run(self.folder, self.claude)
        self.assertEqual(value["reader"]["links"]["unresolved"], 0)
        modern = self.folder.load("design/modern.json")
        self.assertEqual(sorted(s["id"] for s in modern["screens"]), ["S-ORDERS-LIST", "S-ORDERS-NEW"])
        journeys = self.folder.load("design/journeys.json")["journeys"]
        self.assertEqual(journeys[0]["domain"], "orders")  # the screens reach the domain through their controller's service
        self.assertTrue(self.folder.path("outputs/design/prototype/index.html").is_file())
        self.assertIn("general reader", self.folder.path("outputs/design/legacy/index.html").read_text())
        self.assertIn("Customer", self.folder.path("outputs/design/legacy/ORDERS-NEW.html").read_text())
        self.assertIn("Read by Reframe's general reader", self.folder.path("outputs/design/flow.html").read_text())
        page = self.folder.path("outputs/design/index.html").read_text()
        self.assertIn("general reader", page)
        self.assertIn("the tables read from the SQL DDL with no model", page)  # L1-06: the service behind the rule names the Order entity
        self.assertIn('id="contract-ORDER"', page)
        package = self.folder.path("outputs/design/package/v1/claude-code")  # L1-09: what the build of JPetStore's slice found missing
        self.assertTrue((package / ".claude/agents/data.md").is_file())  # the roles the tasks name, in the Claude Code form too
        contracts = (package / "data-contracts.md").read_text()
        self.assertIn("Entity `Order`:\n\n| Field | Key | Declared as |", contracts)
        self.assertIn("| id | primary | Long |", contracts)
        self.assertNotIn("| PIC |", contracts)
        spec = next(p for p in (package / "specs").glob("*.md")).read_text()
        self.assertIn("Entity of src/main/java/org/demo/shop/service/OrderService.java.", spec)  # the path as written, not upper case
        self.assertIn("| Field | Key | Declared as |", spec)


if __name__ == "__main__":
    unittest.main()
