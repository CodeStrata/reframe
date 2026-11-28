"""MP-01: one table of source kinds, by extension or, for a member with none, by content; and the design and the
reconciliation reading a package laid out as AWS Transform documents it as they read the usual layout."""
import tempfile
import unittest
from pathlib import Path

from reframe.design import contracts, flow, inventory
from reframe.reconcile import inputs
from reframe.source import kinds
from tests.design.test_flow import ACCOUNT, CSD, MENU, MENU_TABLE, SIGNON, bms, cobol

JCL = "//BUILDJOB JOB (ACCT),'BUILD',CLASS=A\n//STEP1    EXEC PGM=IEFBR14\n"
PROC = "//BUILD    PROC\n//STEP1    EXEC PGM=IEBGENER\n//         PEND\n"
DBD = "         DBD   NAME=ACCOUNT,ACCESS=(HIDAM,OSAM)\n         SEGM  NAME=ACCOUNT,BYTES=100\n         DBDGEN\n         FINISH\n         END\n"
PSB = "         PCB    TYPE=DB,DBDNAME=ACCOUNT,PROCOPT=A,KEYLEN=10\n         PSBGEN LANG=COBOL,PSBNAME=IBACSUM\n         END\n"
STAGE1 = "         APPLCTN PSB=IBACSUM,PGMTYPE=TP\n         TRANSACT CODE=IBSUM,MSGTYPE=(SNGLSEG,RESPONSE)\n"
DDL = "CREATE TABLE ACCOUNT\n  (ACCOUNT_ID CHAR(10) NOT NULL,\n   BALANCE DECIMAL(12,2));\n"
DCLGEN = cobol("EXEC SQL DECLARE ACCOUNT TABLE", "( ACCOUNT_ID CHAR(10) NOT NULL )", "END-EXEC.", "01 DCLACCOUNT.", "   10 ACCOUNT-ID PIC X(10).")
LISTCAT = "1IDCAMS  SYSTEM SERVICES                                           TIME: 10:00:00\n0  LISTCAT ENT('AWS.M2.*') ALL\n"
REXX = "/* REXX */\nsay 'hello'\n"
PLI = "HELLO: PROC OPTIONS(MAIN);\n  PUT LIST('HELLO');\nEND HELLO;\n"


class TableTest(unittest.TestCase):
    def test_extensions_in_any_case(self):
        for name, kind in [("A.cbl", "cobol"), ("A.CBL", "cobol"), ("A.cob", "cobol"), ("A.cobol", "cobol"), ("A.cpy", "copybook"),
                           ("A.BMS", "bms"), ("A.jcl", "jcl"), ("A.prc", "proc"), ("A.PROC", "proc"), ("A.csd", "csd"), ("A.pl1", "pli"),
                           ("A.pli", "pli"), ("A.pl1_copy", "pli-copybook"), ("A.dbd", "dbd"), ("A.psb", "psb"), ("A.ims", "ims-stage1"),
                           ("A.sql", "ddl"), ("A.ddl", "ddl"), ("A.dcl", "dclgen"), ("A.ca7", "ca7"), ("A.rexx", "rexx"), ("A.ctl", "control-card")]:
            self.assertEqual(kinds.classify(name, b""), kind, name)

    def test_another_extension_is_not_classed_by_content(self):
        self.assertIsNone(kinds.classify("deploy/build.jcl.j2", JCL.encode()))  # a template: the package check reports it
        self.assertIsNone(kinds.classify("README.md", cobol("IDENTIFICATION DIVISION.").encode()))

    def test_content_of_a_member_with_no_extension_or_txt(self):
        cases = [(SIGNON, "cobol"), (MENU_TABLE, "copybook"), (bms("M", "MA", "F3=Exit"), "bms"), (CSD, "csd"), (JCL, "jcl"),
                 (PROC, "proc"), (DBD, "dbd"), (PSB, "psb"), (STAGE1, "ims-stage1"), (DDL, "ddl"), (DCLGEN, "dclgen"),
                 (LISTCAT, "catalog"), (REXX, "rexx"), (PLI, "pli")]
        for text, kind in cases:
            self.assertEqual(kinds.classify("MEMBER", text.encode()), kind, kind)
            self.assertEqual(kinds.classify("MEMBER.txt", text.encode()), kind, kind)

    def test_what_shows_nothing_is_nothing(self):
        self.assertIsNone(kinds.classify("LICENSE", b"Apache License\nVersion 2.0, January 2004\n\n1. Definitions.\n"))
        self.assertIsNone(kinds.classify("NOTES.txt", b"1 apple\n2 pears\n"))  # numbered lines, no PIC or VALUE
        self.assertIsNone(kinds.classify("DATA", b"\x00\x01\x02binary"))


class AwsLayoutTest(unittest.TestCase):
    """The same programs, copybooks, maps and transactions from the usual layout and from AWS Transform's package layout,
    with upper-case extensions, members with no extension and `.txt`."""

    USUAL = {"app/bms/SIGN00.bms": bms("SIGN00", "SIGN0A", "ENTER=Sign-on  F3=Exit"), "app/bms/MENU00.bms": bms("MENU00", "MENU0A", "ENTER=Go  F3=Exit"),
             "app/bms/ACCTV00.bms": bms("ACCTV00", "ACCTV0A", "F3=Back  F7=Up"), "app/cpy/MENU02Y.cpy": MENU_TABLE,
             "app/cbl/SIGN00C.cbl": SIGNON, "app/cbl/MENU00C.cbl": MENU, "app/cbl/ACCTV00C.cbl": ACCOUNT, "app/csd/DEMO.csd": CSD}
    AWS = {"bms/SIGN00.BMS": USUAL["app/bms/SIGN00.bms"], "bms/MENU00": USUAL["app/bms/MENU00.bms"], "bms/ACCTV00.txt": USUAL["app/bms/ACCTV00.bms"],
           "copybooks/MENU02Y": MENU_TABLE, "cobol/SIGN00C": SIGNON, "cobol/MENU00C.txt": MENU, "cobol/ACCTV00C.CBL": ACCOUNT,
           "cics/DEMO": CSD, "jcl/BUILDJOB": JCL}

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.usual, self.aws = Path(self.tmp.name) / "usual", Path(self.tmp.name) / "aws"
        for root, files in ((self.usual, self.USUAL), (self.aws, self.AWS)):
            for name, text in files.items():
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                (root / name).write_text(text)

    def read(self, legacy):
        screens = inventory.inventory(legacy)
        found = flow.flow(legacy, screens)
        return {"programs": sorted(contracts.programs(legacy)), "copybooks": sorted(contracts.copybooks(legacy)),
                "flow copybooks": sorted(flow._copybooks(legacy)),
                "maps": sorted((s["mapset"], s["map"], tuple(p["name"] for p in s["programs"])) for s in screens["screens"]),
                "transactions": sorted((t["transaction"], t["program"]) for t in flow.transactions(legacy)),
                "links": sorted({(x["kind"], x["from"], x["to"]) for x in found["links"]}),
                "keys": sorted((k["screen"], k["key"], tuple(sorted(k["to"]))) for k in found["keys"]), "unresolved": found["unresolved"]}

    def test_the_same_reading(self):
        usual, aws = self.read(self.usual), self.read(self.aws)
        self.assertEqual(usual["programs"], ["ACCTV00C", "MENU00C", "SIGN00C"])
        self.assertEqual(usual["transactions"], [("MN00", "MENU00C"), ("SG00", "SIGN00C")])
        self.assertIn(("xctl", "MENU00C", "ACCTV00C"), usual["links"])  # the menu table, read through the copybook
        self.assertEqual(aws, usual)

    def test_the_reconciliation_reads_the_same_source(self):
        usual, aws = inputs.source_files(self.usual), inputs.source_files(self.aws)
        self.assertEqual(sorted(aws.keys() - {"BUILDJOB"}), sorted(usual))
        self.assertEqual(aws["SIGN00C"], ["cobol/SIGN00C"])
        self.assertEqual(aws["BUILDJOB"], ["jcl/BUILDJOB"])

    def test_copybooks_outside_a_cpy_folder(self):
        """Bank-of-Z keeps them in `copy/`; the flow followed COPY only into folders named cpy before MP-01."""
        root = Path(self.tmp.name) / "copy-folder"
        (root / "src/cics/copy").mkdir(parents=True)
        (root / "src/cics/copy/MENU02Y.cpy").write_text(MENU_TABLE)
        self.assertEqual(list(flow._copybooks(root)), ["MENU02Y"])


if __name__ == "__main__":
    unittest.main()
