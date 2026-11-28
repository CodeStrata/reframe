"""L1-07: "runs as" for any stack (docs/any-legacy.md, section 5.4): online, scheduled job, service or library from the
screens, routes and job definitions, for each fixture. The mainframe's rule is unchanged."""
import os
import tempfile
import unittest
from unittest import mock

from reframe.core.runfolder import new_run
from reframe.design import general, specs
from reframe.source import profile
from tests import stacks
from tests.design.test_general import read_views
from tests.reconcile.test_decide import FakeClaude

SERVICE = {  # a REST service with no screens, and a helper nothing runs
    "src/main/java/org/demo/rates/RateResource.java": """package org.demo.rates;

import javax.ws.rs.GET;
import javax.ws.rs.Path;

@Path("/rates")
public class RateResource {
    private final RateTable table = new RateTable();

    @GET
    public String rate() {
        return table.current();
    }
}
""",
    "src/main/java/org/demo/rates/RateTable.java": """package org.demo.rates;

public class RateTable {
    public String current() {
        return "4.25";
    }
}
""",
    "src/main/java/org/demo/rates/Rounding.java": """package org.demo.rates;

public class Rounding {
    public static double half(double x) {
        return Math.round(x * 100) / 100.0;
    }
}
""",
}


def rule(program, entry=()):
    return {"key": f"rec/{program}", "program": program.upper(), "entry": list(entry)}


class RunsAsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        env = mock.patch.dict(os.environ, {"REFRAME_HOME": self.tmp.name})
        env.start()
        self.addCleanup(env.stop)

    def context(self, files, name="fixture"):
        """The online programs (behind the general reader's screens), and the jobs and routes, as assemble works them out."""
        folder = new_run(name)
        folder.update(project="x", tools="claude")
        legacy = stacks.write(folder.root / "claude" / "legacy" / "x", files)
        stack = profile.profile_folder(legacy)
        folder.save(profile.FILE, stack)
        claude = FakeClaude(reader=read_views)
        claude.root = folder.root / "claude"
        found = general.read_screens(folder, claude, legacy, profile.files_with(legacy, "ui"), "x")
        general.read_flow(folder, claude, legacy, found, stack)
        folder.save("design/screens.json", found)
        online = {p["name"].upper() for s in found["screens"] for p in s["programs"]}  # as assemble reads it from design/screens.json
        jobs, routes = specs.what_runs(legacy)
        return lambda *rules: specs.runs_as(list(rules), online, jobs, routes)

    def test_java_web_online_and_a_scheduled_job(self):
        runs = self.context(stacks.JAVA_WEB)
        self.assertEqual(runs(rule("src/main/java/org/demo/shop/service/OrderService.java")), "online")  # behind the order screens
        self.assertEqual(runs(rule("src/main/java/org/demo/shop/jobs/NightlyReport.java")), "scheduled job")  # @Scheduled
        self.assertEqual(runs(rule("src/main/java/org/demo/shop/service/OrderService.java"), rule("src/main/java/org/demo/shop/jobs/NightlyReport.java")),
                         "online and scheduled job")

    def test_dotnet_online(self):
        runs = self.context(stacks.DOTNET)
        self.assertEqual(runs(rule("Shop/Controllers/OrdersController.cs")), "online")

    def test_php_the_form_handler_is_online(self):
        runs = self.context(stacks.PHP)
        self.assertEqual(runs(rule("orders.php")), "online")  # the page's form posts to it

    def test_batch_a_scheduled_job(self):
        runs = self.context(stacks.BATCH)
        self.assertEqual(runs(rule("src/main/java/org/demo/billing/InvoiceProcessor.java")), "scheduled job")  # the batch job uses it
        self.assertEqual(runs(rule("src/main/java/org/demo/billing/X.java", ["deploy/crontab:1"])), "scheduled job")  # an entry in the crontab

    def test_a_service_with_no_screens_and_a_library(self):
        runs = self.context(SERVICE)
        self.assertEqual(runs(rule("src/main/java/org/demo/rates/RateTable.java")), "service")  # a route reaches it, no screen does
        self.assertEqual(runs(rule("src/main/java/org/demo/rates/Rounding.java")), "library")  # nothing in the source runs it

    def test_the_mainframe_rule_is_unchanged(self):
        self.assertEqual(specs.runs_as([{"program": "PROG1", "entry": ["app/jcl/RUN.jcl:3"]}], set()), "scheduled job")
        self.assertEqual(specs.runs_as([{"program": "PROG1", "entry": []}], set()), "service")  # no "library" on the mainframe
        self.assertEqual(specs.runs_as([{"program": "PROG1", "entry": []}], {"PROG1"}), "online")


if __name__ == "__main__":
    unittest.main()
