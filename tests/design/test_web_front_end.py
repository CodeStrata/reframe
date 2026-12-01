"""MP-09: a mainframe's web front end in the design. Its pages are read by the general reader beside the BMS maps, each
field and action citing its line; each page's calls are followed with no model, through the API client and z/OS Connect,
to the programs they reach; the journeys and modern screens cover the pages with the maps."""
import tempfile
import unittest
from pathlib import Path

from reframe.design import pipeline, web
from tests.design.test_general import read_views
from tests.design.test_journeys import good as good_journeys
from tests.design.test_screens import design
from tests.design.test_specs import SpecsTest, written
from tests.reconcile.test_decide import FakeClaude

API = """/** the API client */
const SORT = '987654';
class Accounts {
    constructor(configuration) { this.configuration = configuration; }

    async getAccount(accountId, options = {}) {
        return this.request(`${this.configuration.baseUrl}/accounts/${accountId}`);
    }

    async deposit(accountId, data, system = 'CICS') {
        const url = system === 'IMS'
            ? `${this.configuration.baseUrl}/ims/accounts/${accountId}/deposit`
            : `${this.configuration.baseUrl}/accounts/${accountId}/deposit`;
        return this.request(url, { method: 'POST', body: JSON.stringify(data) });
    }

    async closeAccount(accountId) {
        return this.request(`${this.configuration.baseUrl}/accounts/${accountId}/close`, { method: 'POST' });
    }
}
export default { accounts: new Accounts({ baseUrl: '/bankz/v1' }) };
"""
HEADER = """import api from '../api.js';
export async function lookup(id) {
    return api.accounts.getAccount(id);
}
"""
DEPOSIT = """<!doctype html>
<html><head><title>Deposit</title><link rel="stylesheet" href="css/site.css"></head>
<body>
<form id="deposit">
  <input name="amount" required>
  <button>Deposit</button>
</form>
<a href="account.html">Back to the account</a>
<script type="module">
    import api from './js/api.js';
    import { lookup } from './js/components/header.js';
    document.getElementById('deposit').onsubmit = async () => {
        await api.accounts.deposit(id, { amount });
        await api.accounts.closeAccount(id);
    };
</script>
</body></html>
"""
ACCOUNT = """<!doctype html>
<html><body>
<a href="deposit.html">Deposit</a>
<script type="module">
    import { lookup } from './js/components/header.js';
    lookup(id);
</script>
</body></html>
"""
OPERATIONS = {
    "%2Faccounts%2F%7BaccountId%7D/get/operation.yaml": '---\nversion: "1.0"\nzasset: "ACCTINQ"\n',
    "%2Faccounts%2F%7BaccountId%7D%2Fdeposit/post/operation.yaml": '---\nversion: "1.0"\nzasset: "ACCTDEP"\n',
    "%2Fims%2Faccounts%2F%7BaccountId%7D%2Fdeposit/post/operation.yaml": '---\nversion: "1.0"\nzasset: "IMSDEP"\n',
    "%2Faccounts%2F%7BaccountId%7D/get/request.yaml": "---\nmappings: []\n",
}
ASSETS = {
    "ACCTINQ": '---\nversion: 1.0\ntype: "cicsCommarea-1.0"\nproviderProperties:\n  transid: "ACCT"\n  program: "ACCTV00C"\n',
    "ACCTDEP": '---\nversion: 1.0\ntype: "cicsCommarea-1.0"\nproviderProperties:\n  program: "ACCTV00C"\n',
    "IMSDEP": '---\nversion: 1.0\ntype: "imsTransaction-1.0"\nproviderProperties:\n  language: "COBOL"\n  transactionCode: "IBDEP"\n',
}
SPOC = """//IMSSPOC  JOB 'IMS',CLASS=A
//SPOC     EXEC PGM=CSLUSPOC
//SYSIN    DD *
  CREATE PGM NAME(SIGN00C) SET( BMPTYPE(N) DOPT(N) +
         RESIDENT(N) TRANSTAT(N))
  CREATE TRAN NAME(IBDEP) SET(PGM(SIGN00C) WFI(N) +
         EMHBSZ(0))
/*
"""


def front_end(legacy: Path) -> None:
    files = {"web/deposit.html": DEPOSIT, "web/account.html": ACCOUNT, "web/js/api.js": API, "web/js/components/header.js": HEADER,
             "web/plain.html": "<!doctype html><html><body><p>No script, no form.</p></body></html>\n",
             "docs/_layouts/default.html": "<html><body><script src='x.js'></script></body></html>\n",
             "jcl/IMSSPOC.jcl": SPOC}
    files.update({f"api/src/main/operations/{k}": v for k, v in OPERATIONS.items()})
    files.update({f"api/src/main/zosAssets/{k}/zosAsset.yaml": v for k, v in ASSETS.items()})
    for rel, text in files.items():
        (legacy / rel).parent.mkdir(parents=True, exist_ok=True)
        (legacy / rel).write_text(text)


def exists(legacy: Path, cite: str) -> bool:
    path, _, line = cite.rpartition(":")
    return (legacy / path).is_file() and 1 <= int(line) <= len((legacy / path).read_text().splitlines())


class CallsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.legacy = Path(self.tmp.name)
        front_end(self.legacy)

    def test_the_pages_are_the_front_ends_not_documents_or_static_pages(self):
        self.assertEqual(web.pages(self.legacy), ["web/account.html", "web/deposit.html"])

    def test_operations_name_their_programs_and_an_ims_transaction_its_program(self):
        ops = {(o["method"], o["path"]): o for o in web.operations(self.legacy)}
        self.assertEqual(set(ops), {("GET", "/accounts/{accountId}"), ("POST", "/accounts/{accountId}/deposit"), ("POST", "/ims/accounts/{accountId}/deposit")})
        self.assertEqual(ops[("GET", "/accounts/{accountId}")]["program"], "ACCTV00C")
        ims = ops[("POST", "/ims/accounts/{accountId}/deposit")]
        self.assertEqual((ims["transaction"], ims["program"]), ("IBDEP", "SIGN00C"))  # by IMS's own CREATE TRAN
        self.assertIn("jcl/IMSSPOC.jcl:6", ims["lines"])

    def test_each_call_reaches_its_program_citing_every_line_on_the_way(self):
        reached = web.calls(self.legacy, web.pages(self.legacy))
        deposit = reached["web/deposit.html"]
        own = {(c["call"], c["method"], c["path"], c["program"]) for c in deposit["calls"] if c["from"] == "web/deposit.html"}
        # both branches of the client's method, with the base path in front of the operation's path
        self.assertEqual(own, {("deposit", "POST", "/accounts/{accountId}/deposit", "ACCTV00C"), ("deposit", "POST", "/ims/accounts/{accountId}/deposit", "SIGN00C")})
        shared = [c for c in deposit["calls"] if c["from"] != "web/deposit.html"]
        self.assertEqual([(c["from"], c["program"]) for c in shared], [("web/js/components/header.js", "ACCTV00C")])
        for c in deposit["calls"]:
            self.assertTrue(all(exists(self.legacy, x) for x in c["lines"]), c["lines"])
        first = next(c for c in deposit["calls"] if c["program"] == "SIGN00C")
        self.assertEqual(first["lines"][0], "web/deposit.html:13")
        self.assertTrue(first["lines"][1].startswith("web/js/api.js:"))
        # a call no operation serves is listed with its lines, never guessed
        self.assertEqual([(c["call"], c["method"], c["url"]) for c in deposit["open"]],
                         [("closeAccount", "POST", "${this.configuration.baseUrl}/accounts/${accountId}/close")])

    def test_a_page_that_only_uses_the_shared_header_gets_its_call(self):
        account = web.calls(self.legacy, ["web/account.html"])["web/account.html"]
        self.assertEqual([(c["call"], c["from"], c["program"]) for c in account["calls"]], [("getAccount", "web/js/components/header.js", "ACCTV00C")])


class WebDesignTest(SpecsTest):
    def test_the_pages_join_the_maps_in_the_inventory_the_flow_and_the_journeys(self):
        legacy = self.folder.root / "claude" / "legacy" / "demo"
        front_end(legacy)
        claude = FakeClaude(reader=read_views, journeys=good_journeys, screens=design, specs=written)
        claude.root = self.folder.root / "claude"
        pipeline.run(self.folder, claude)
        found = self.folder.load("design/screens.json")
        pages = {s["file"]: s for s in found["screens"] if s.get("reader") == "general"}
        self.assertEqual(set(pages), {"web/account.html", "web/deposit.html"})
        self.assertTrue(any(s.get("reader") != "general" for s in found["screens"]))  # the BMS maps are still there
        self.assertEqual(found["web"]["pages"], 2)
        deposit = pages["web/deposit.html"]
        self.assertEqual([f["name"] for f in deposit["fields"]], ["amount"])
        # the page's own calls decide its programs; the shared header's lookup does not add to them
        self.assertEqual([p["name"] for p in deposit["programs"]], ["web/deposit.html", "ACCTV00C", "SIGN00C"])
        self.assertEqual([p["name"] for p in pages["web/account.html"]["programs"]], ["web/account.html", "ACCTV00C"])
        linked = self.folder.load("design/flow.json")
        self.assertIn(("href", "web/deposit.html", "web/account.html"), {(x["kind"], x["from"], x["to"]) for x in linked["links"]})
        self.assertEqual(sorted({c["program"] for c in linked["calls"]}), ["ACCTV00C", "SIGN00C"])
        self.assertEqual(linked["problems"], [])
        self.assertNotIn("ACCTV00C", {k for k, v in linked["screens_of_programs"].items() if deposit["map"] in v})
        # the journeys stage saw the pages, each in the domain of the rules of the programs it reaches
        from reframe.design import journeys
        domains = journeys.domains_of_screens(found, self.folder.load("outputs/reconcile/rules.json")["rules"],
                                              self.folder.load("outputs/reconcile/requirements.json"))
        self.assertIn(pages["web/account.html"]["map"], domains["accounts"])
        from reframe.design import legacy as legacy_pages
        page = self.folder.path(legacy_pages.FOLDER) / f"{deposit['map']}.html"
        self.assertIn("Calls to the mainframe", page.read_text())
        self.assertIn("web front end's 2 pages", (self.folder.path(legacy_pages.FOLDER) / "index.html").read_text())


def load_tests(loader, tests, pattern):
    suite = unittest.TestSuite(CallsTest(n) for n in vars(CallsTest) if n.startswith("test_"))
    suite.addTests(WebDesignTest(n) for n in vars(WebDesignTest) if n.startswith("test_"))
    return suite
