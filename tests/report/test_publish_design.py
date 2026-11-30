"""P4-10: a published copy includes the design pages, the prototype and the latest package, under design/; AWS Transform's
own pages, under aws/transform/; and a bar on every page that says where it is and links to the other parts."""
import html
import re
import tempfile
import unittest
from pathlib import Path

from reframe.core.runfolder import RunFolder
from reframe.report.publish import AWS_LINKS, _aws_pages, _design_pages, breadcrumb


class PublishDesignTest(unittest.TestCase):
    def test_the_design_and_the_latest_package(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = RunFolder(Path(tmp) / "run")
            self.assertEqual(_design_pages(folder), {})  # no design yet
            files = {"outputs/design/index.html": "design", "outputs/design/prototype/index.html": "proto", "outputs/design/legacy/A.html": "a",
                     "outputs/design/package/v1/kiro/x.md": "old", "outputs/design/package/v2/kiro/x.md": "new",
                     "outputs/design/package/v2/CHANGES.md": "c", "outputs/design/prototype/data.bin": "skip"}
            for name, text in files.items():
                (folder.root / name).parent.mkdir(parents=True, exist_ok=True)
                (folder.root / name).write_text(text)
            found = _design_pages(folder)
            self.assertEqual(sorted(found), ["design/index.html", "design/legacy/A.html", "design/package/CHANGES.md", "design/package/kiro/x.md",
                                             "design/prototype/index.html"])
            self.assertEqual(found["design/package/kiro/x.md"], "new")

    def test_every_page_says_where_it_is_and_links_to_the_other_parts(self):
        names = ["index.html", "aws/index.html", "aws/transform/catalog/index.html", "aws/transform/spec/coverage-summary/coverage-report.html",
                 "aws/transform/spec/coverage-summary/x.html", "claude/index.html", "claude/plugin/REPORT.html", "claude/plugin/TOPOLOGY.html",
                 "comparison/index.html", "design/index.html", "design/modern.html", "design/legacy/index.html", "design/legacy/A.html",
                 "design/prototype/index.html", "design/package/kiro/x.html"]
        page = '<html><head><title>{}</title></head><body class="x"><main>page</main></body></html>'

        def trail(name, title="Page"):
            bar = breadcrumb(name, page.format(title), names)
            found = re.search(r'<nav class="rf-crumbs"[^>]*><span>(.*?)</span><span>(.*?)</span></nav>', bar)
            return html.unescape(re.sub(r"<[^>]+>", "", found.group(1))), found.group(2), bar

        self.assertEqual(trail("index.html")[0], "Overview")
        self.assertEqual(trail("aws/index.html")[0], "Overview › AWS Transform's review")
        self.assertEqual(trail("aws/transform/catalog/index.html")[0], "Overview › AWS Transform's review › AWS Transform's catalog")
        self.assertEqual(trail("aws/transform/spec/coverage-summary/x.html", "A spec")[0],
                         "Overview › AWS Transform's review › AWS Transform's coverage report › A spec")
        self.assertEqual(trail("claude/plugin/TOPOLOGY.html")[0], "Overview › Claude's review › The plugin's map")  # not under the report
        self.assertEqual(trail("design/legacy/A.html", "Sign-on &amp; menu")[0], "Overview › The design › Legacy screens › Sign-on & menu")
        self.assertEqual(trail("design/modern.html", "Modern screens")[0], "Overview › The design › Modern screens")
        self.assertEqual(trail("design/prototype/index.html")[0], "Overview › The design › Prototype")
        _, links, bar = trail("design/legacy/A.html")
        self.assertIn('<body class="x"><nav class="rf-crumbs"', bar)
        for href in ("../../index.html", "../../aws/index.html", "../../aws/transform/catalog/index.html", "../../claude/index.html",
                     "../../comparison/index.html", "../../design/index.html", "../../design/prototype/index.html"):
            self.assertIn(f'href="{href}"', bar)
        self.assertIn("<b>The design</b>", links)  # the part you are in, not a link
        self.assertNotIn("The plugin&#x27;s map", links)  # a level of the breadcrumb only
        _, links, _ = trail("claude/index.html")
        self.assertIn('<a href="../aws/transform/spec/coverage-summary/coverage-report.html">AWS Transform&#x27;s coverage report</a>', links)
        self.assertNotIn("Reconciled review", links)  # not in this copy
        once = breadcrumb("design/index.html", page.format("x"), names)
        self.assertEqual(breadcrumb("design/index.html", once, names), once)  # published again: still one bar
        self.assertEqual(breadcrumb("design/package/kiro/x.html", page, names), page)  # the package as it is
        self.assertEqual(breadcrumb("design/package/kiro/x.md", "x", names), "x")

    def test_aws_transforms_own_pages_are_copied(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = RunFolder(Path(tmp) / "run")
            self.assertEqual(_aws_pages(folder), {})
            files = {"outputs/catalog/index.html": "c", "outputs/catalog/app/app.js": "js", "outputs/catalog/app/serve.py": "skip",
                     "outputs/requirements/spec/coverage-summary/coverage-report.html": "r", "outputs/requirements/spec/D/traceability.yaml": "y",
                     "outputs/requirements/other.html": "not AWS's pages"}
            for name, text in files.items():
                (folder.root / name).parent.mkdir(parents=True, exist_ok=True)
                (folder.root / name).write_text(text)
            self.assertEqual(sorted(_aws_pages(folder)), ["aws/transform/catalog/app/app.js", "aws/transform/catalog/index.html",
                                                          "aws/transform/spec/D/traceability.yaml",
                                                          "aws/transform/spec/coverage-summary/coverage-report.html"])
            self.assertEqual(set(AWS_LINKS.values()) <= {n[4:] for n in _aws_pages(folder)}, True)  # the review links to both


if __name__ == "__main__":
    unittest.main()
