"""MP-03: the package check, after the snapshot and before the upload: what AWS Transform will make of the files,
changing nothing."""
import contextlib
import io
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from reframe.core import commands
from reframe.core.runfolder import RunFolder
from reframe.report import build
from reframe.source import package_check, snapshot
from tests.design.test_flow import CSD, MENU_TABLE, SIGNON
from tests.source.test_kinds import DBD, JCL, LISTCAT, PSB

EBCDIC = "       IDENTIFICATION DIVISION.".encode("cp037")


class CheckTest(unittest.TestCase):
    def check(self, files):
        return package_check.check_members([(name, data if isinstance(data, bytes) else data.encode()) for name, data in files.items()])

    def test_a_package_laid_out_as_aws_documents_it(self):
        found = self.check({"cobol/SIGN00C.cbl": SIGNON, "copybooks/MENU02Y.cpy": MENU_TABLE, "cics/DEMO.csd": CSD, "jcl/BUILD.jcl": JCL,
                            "catalog/LISTCAT.txt": LISTCAT, "ca7/JOBS.ca7": "1LJOB report\n", "ims/STAGE1.ims": "  APPLCTN PSB=X\n"})
        self.assertEqual(found["unnamed"]["count"], 0)
        self.assertEqual(found["disagree_count"], 0)
        self.assertEqual(found["binary_count"], 0)
        self.assertEqual({k: bool(v) for k, v in found["extracts"].items()}, {"catalog": True, "cics": True, "ims-stage1": True, "ca7": True})
        self.assertEqual(found["kinds"]["cobol"], 1)
        self.assertNotIn("Not present", " ".join(found["notes"]))

    def test_what_bank_of_z_shows(self):
        """The shapes found in IBM's Bank-of-Z: IMS DBDs and PSBs kept as .asm, JCL kept as Jinja templates, PL/I as .pli,
        CICS definitions as resource-builder YAML, pictures, and no system extracts."""
        found = self.check({"src/ims/DBD/ACCOUNT.asm": DBD, "src/ims/PSB/IBACSUM.asm": PSB, ".setup/deploy/ims_acbgen.jcl.j2": JCL,
                            "src/batch/pli/BNKSTMTP.pli": "BNKSTMTP: PROC OPTIONS(MAIN);\nEND BNKSTMTP;\n",
                            ".setup/zconfig/defs.yaml": "resourceDefinitions:\n  - transaction:\n      name: OMEN\n      program: BNKMENU\n",
                            "docs/logo.png": b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR", "src/cics/cobol/BNKMENU.cbl": SIGNON})
        self.assertEqual([(d["file"], d["content"], d["aws_takes_it_as"]) for d in found["disagree"]],
                         [("src/ims/DBD/ACCOUNT.asm", "IMS DBD", "Assembler"), ("src/ims/PSB/IBACSUM.asm", "IMS PSB", "Assembler")])
        self.assertEqual(found["unnamed"]["extensions"], {".j2": 1, ".pli": 1, ".yaml": 1, ".png": 1})
        self.assertEqual(found["unnamed"]["looks_like_source"], [{"file": ".setup/deploy/ims_acbgen.jcl.j2", "looks_like": "JCL"},
                                                                 {"file": "src/batch/pli/BNKSTMTP.pli", "looks_like": "PL/I"}])
        self.assertEqual(found["binary"], ["docs/logo.png"])
        self.assertEqual(found["extracts"]["cics"], [".setup/zconfig/defs.yaml"])
        notes = " ".join(found["notes"])
        self.assertIn("IMS DBD, which AWS Transform takes as Assembler", notes)
        self.assertIn("1 .pli files are PL/I: Reframe reads them, but AWS Transform's table names .pl1", notes)
        self.assertIn("SMF data goes in its own folder", notes)
        self.assertIn("Not present: catalog listing (LISTCAT), IMS Stage 1 definitions, CA-7 job reports", notes)
        self.assertEqual(package_check.summary(found), "7 files, 4 mainframe source; 4 with extensions AWS Transform does not name; "
                                                       "2 whose content and extension disagree; 1 not text; one encoding")

    def test_mixed_encodings(self):
        self.assertEqual(package_check.encoding(EBCDIC), "ebcdic")
        self.assertEqual(package_check.encoding("café".encode()), "utf-8")
        self.assertEqual(package_check.encoding("café".encode("latin-1") + b" " * 10), "other")
        self.assertEqual(package_check.encoding(b"\x00\x01"), "binary")
        found = self.check({"cobol/A.cbl": SIGNON, "cobol/B.cbl": EBCDIC})
        self.assertEqual(found["encodings"], {"ascii": 1, "ebcdic": 1})
        self.assertIn("not in one encoding", " ".join(found["notes"]))
        self.assertTrue(package_check.summary(found).endswith("mixed encodings"))

    def test_a_character_cut_off_at_the_end_of_what_was_read_is_still_utf8(self):
        self.assertEqual(package_check.encoding(("a" * 10 + "é").encode()[:-1]), "utf-8")


class SnapshotRecordsItTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        self.source = root / "source"
        (self.source / "ims").mkdir(parents=True)
        (self.source / "ims/ACCOUNT.asm").write_text(DBD)
        (self.source / "MENU00C.cbl").write_text(SIGNON)
        self.folder = RunFolder(root / "run")
        self.folder.update(project="demo", source=str(self.source), mode="autonomous", status="RUNNING", stage="snapshot")

    def test_the_snapshot_writes_the_check_and_leaves_the_archive_as_it_is(self):
        before = sorted(p.read_bytes() for p in self.source.rglob("*") if p.is_file())
        record = snapshot.take(self.folder, str(self.source), None, runner=lambda argv, env, timeout, data: subprocess.CompletedProcess(argv, 1, "", ""))
        checked = self.folder.load(package_check.FILE)
        self.assertEqual(checked["disagree"][0]["file"], "ims/ACCOUNT.asm")
        self.assertEqual(record["files"], 2)  # the archive has both files, unchanged
        self.assertEqual(sorted(p.read_bytes() for p in self.source.rglob("*") if p.is_file()), before)
        events = [json.loads(line) for line in self.folder.path("events.jsonl").read_text().splitlines()]
        self.assertIn("package_checked", [e["event"] for e in events])

        out = io.StringIO()
        with mock.patch.object(commands, "find_run", return_value=self.folder), contextlib.redirect_stdout(out):
            commands.status(type("Args", (), {"run": None})())
        self.assertIn("Package check", out.getvalue())
        self.assertIn("which AWS Transform takes as Assembler", out.getvalue().replace("\n", " "))
        self.assertEqual(build._package(self.folder)["summary"], package_check.summary(checked))


if __name__ == "__main__":
    unittest.main()
