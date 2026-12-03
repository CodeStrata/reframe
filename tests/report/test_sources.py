"""Review pages show where each requirement and rule comes from: its programs and cited lines, linked to the file at the
run's commit when the source is a public Git host, and plain text otherwise."""
import tempfile
import unittest
import zipfile

from reframe.core.runfolder import new_run
from reframe.report import build, sources

SHA = "59cc6c2fd7ebd7ef7925cad552a01a4b8b6e4d5e"


def snap(source: str, form: str = "git-url", commit: str = SHA) -> dict:
    return {"source": source, "form": form, "commit": commit, "archive": "source/archive.zip"}


class BrowseTest(unittest.TestCase):
    def test_a_public_host_links_to_the_commit(self):
        for url in ("https://github.com/aws-samples/carddemo.git", "https://github.com/aws-samples/carddemo", "git@github.com:aws-samples/carddemo.git",
                    "https://github.com/aws-samples/carddemo/"):
            self.assertEqual(sources.browse(snap(url)), {"url": f"https://github.com/aws-samples/carddemo/blob/{SHA}/", "style": "github"}, url)
        self.assertEqual(sources.browse(snap("https://gitlab.com/group/sub/app.git")),
                         {"url": f"https://gitlab.com/group/sub/app/-/blob/{SHA}/", "style": "gitlab"})

    def test_a_token_in_the_url_never_reaches_the_page(self):
        found = sources.browse(snap("https://x-access-token:ghp_secret@github.com/acme/app.git"))
        self.assertEqual(found["url"], f"https://github.com/acme/app/blob/{SHA}/")

    def test_no_link_for_a_folder_a_zip_another_host_or_no_commit(self):
        self.assertIsNone(sources.browse(snap("/Users/someone/app", form="folder")))
        self.assertIsNone(sources.browse(snap("/Users/someone/app.zip", form="zip", commit="")))
        self.assertIsNone(sources.browse(snap("https://git.internal.example/acme/app.git")))
        self.assertIsNone(sources.browse(snap("https://github.com/acme/app.git", commit="main")))


class ProgramFilesTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = new_run("demo", {"REFRAME_HOME": self.tmp.name})
        self.folder.path("source").mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(self.folder.path("source/archive.zip"), "w") as z:
            for name in ("app/cbl/PAY01C.cbl", "app/cpy/PAY01C.cpy", "app/jcl/PAYJOB.jcl", "app/cbl/TWICE.cbl", "lib/TWICE.cbl", "docs/PAY01C.md"):
                z.writestr(name, "x")
        self.folder.save("snapshot.json", snap("https://github.com/acme/app.git"))

    def test_each_program_gets_its_own_file_and_a_tie_gets_none(self):
        found = sources.program_files(self.folder, snap(""), {"PAY01C", "payjob", "TWICE", "GONE"})
        self.assertEqual(found, {"PAY01C": "app/cbl/PAY01C.cbl", "PAYJOB": "app/jcl/PAYJOB.jcl"})

    def test_the_page_data_carries_the_links(self):
        data = build.collect(self.folder)
        self.assertEqual(data["source"]["browse"]["url"], f"https://github.com/acme/app/blob/{SHA}/")
        self.assertEqual(data["source"]["programs"], {})  # no rule names a program here
        linked = sources.linked(self.folder, snap(""), {"source": {}, "rules": [{"program": "PAY01C", "originals": [{"program": "PAYJOB"}]}],
                                                        "requirements": [{"programs": ["TWICE"]}]})
        self.assertEqual(linked["source"]["programs"], {"PAY01C": "app/cbl/PAY01C.cbl", "PAYJOB": "app/jcl/PAYJOB.jcl"})

    def test_the_template_shows_programs_and_citations_on_every_card(self):
        page = build.TEMPLATE
        for piece in ("function citeLink(", "function programLink(", "function ruleCites(", "whereLine(r.programs", "'<h4>Evidence in the source</h4>' + ruleCites(r)"):
            self.assertIn(piece, page)


def load_tests(loader, tests, pattern):
    suite = unittest.TestSuite()
    for case in (BrowseTest, ProgramFilesTest):
        suite.addTests(case(n) for n in vars(case) if n.startswith("test_"))
    return suite
