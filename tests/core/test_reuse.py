"""P1-31: reframe run --reuse <run> makes its own bucket, roles, connector and job, and reuses the other run's AWS Transform
workspace, Neptune graph and network. The owner's decision of 1 December 2026: a new bucket each run, the rest shared."""
import re
import tempfile
import unittest
from importlib import resources
from pathlib import Path
from unittest import mock

from reframe.core import commands, pipeline, reuse, teardown
from reframe.core.errors import Outcome, Stop
from reframe.core.runfolder import Changes, find_run, new_run
from reframe.transform import workspace
from tests.core.test_commands import REFUSED, CommandsTest, ns
from tests.core.test_teardown import FakeTerraform
from tests.transform.fake_transform import FakeApi, FakeClient

ROLE = "arn:aws:iam::123456789012:role/reframe-demo-aaaaaa-kg-loader"
CLUSTER = "arn:aws:rds:us-east-1:123456789012:cluster:reframe-demo-aaaaaa-kg"
CONFIGURATION = {"s3BucketArn": "arn:aws:s3:::reframe-demo-aaaaaa-src", "neptuneClusterArn": CLUSTER, "neptuneClusterResourceId": "cluster-1",
                 "neptuneBulkUploadRoleArn": ROLE, "vpcSubnetIds": "subnet-1,subnet-2", "vpcSecurityGroupId": "sg-1"}


def lending_run(**state):
    folder = new_run("demo")
    folder.update(**{"project": "demo", "account": "123456789012", "region": "us-east-1", "graph": {"kind": "new"},
                     "transform": {"workspace_id": "ws-1", "connector_id": "con-1", "job_id": "job-1"}, **state})
    folder.save("changes/terraform-project-apply.receipt.json",
                {"created": [], "outputs": {"bucket": "reframe-demo-aaaaaa-src",
                                            "reimagine_connector": {"configuration": CONFIGURATION, "role_arn": "r", "graph": "new"}}})
    return folder


class Reader:
    def __init__(self, status="available"):
        self.status = status

    def clusters(self):
        return [{"DBClusterArn": CLUSTER, "DBClusterIdentifier": "reframe-demo-aaaaaa-kg", "Status": self.status}] if self.status else []


class LendTest(CommandsTest):
    def borrow(self, source, reader=None, workspaces=None, **k):
        values = {"account": "123456789012", "region": "us-east-1", "bucket": "reframe-demo-bbbbbb-src"}
        values.update(k)
        return reuse.borrow(source, values["account"], values["region"], values["bucket"], reader or Reader(),
                            [{"id": "ws-1", "name": "reframe-demo-aaaaaa"}] if workspaces is None else workspaces)

    def test_the_graph_and_workspace_are_borrowed_with_the_new_runs_bucket(self):
        lent = self.borrow(reuse.lender(lending_run().root.name))
        graph = lent["graph"]
        self.assertEqual((graph["kind"], graph["name"]), ("existing", "reframe-demo-aaaaaa-kg"))
        existing = graph["variables"]["existing_graph"]
        self.assertEqual(existing["configuration"]["s3BucketArn"], "arn:aws:s3:::reframe-demo-bbbbbb-src")  # the connector's bucket is the new one
        self.assertEqual({k: v for k, v in existing["configuration"].items() if k != "s3BucketArn"},
                         {k: v for k, v in CONFIGURATION.items() if k != "s3BucketArn"})
        self.assertEqual(graph["variables"]["source_readers"], [ROLE])  # the new bucket lets the graph's loader read it
        self.assertEqual(lent["reuse"], {"run": graph["from_run"], "workspace_id": "ws-1"})

    def test_a_run_that_cannot_lend_is_refused(self):
        cases = {"torn down": ({"torn_down": "2026-12-01T00:00:00Z"}, "torn down"),
                 "itself borrowing": ({"reuse": {"run": "cccccc"}}, "use --reuse cccccc"),
                 "no workspace yet": ({"transform": {}}, "has not made")}
        for name, (state, words) in cases.items():
            with self.assertRaises(Stop, msg=name) as raised:
                reuse.lender(lending_run(**state).root.name)
            self.assertIn(words, raised.exception.message, name)

    def test_its_resources_must_still_be_there_in_the_same_account_and_region(self):
        source = reuse.lender(lending_run().root.name)
        cases = {"another region": ({"region": "eu-west-1"}, "same ones"),
                 "another account": ({"account": "999999999999"}, "same ones"),
                 "graph gone": ({"reader": Reader(status=None)}, "not in this region any more"),
                 "graph stopped": ({"reader": Reader(status="stopped")}, "stopped, not available"),
                 "workspace gone": ({"workspaces": []}, "workspace is not there any more")}
        for name, (k, words) in cases.items():
            with self.assertRaises(Stop, msg=name) as raised:
                self.borrow(source, **k)
            self.assertEqual(raised.exception.outcome, Outcome.REFUSED)
            self.assertIn(words, raised.exception.message, name)


class PrepareTest(CommandsTest):
    def test_prepare_records_the_borrowed_resources_and_lists_no_clusters(self):
        source = lending_run()
        folder = new_run("demo")
        folder.update(project="demo", profile="p", region="us-east-1", terraform="terraform", source="/src", mode="autonomous",
                      reuse_arg=source.root.name)
        ctx = pipeline.Context(folder, mock.Mock(), Changes(folder, "test"))
        client = mock.Mock(call=lambda name, args: {"items": [{"id": "ws-1"}]})
        said = []
        with mock.patch.object(pipeline.Context, "client", return_value=client), \
                mock.patch("reframe.core.preflight.check", return_value=mock.Mock(account="123456789012", terraform="1.9.8", as_json=dict)), \
                mock.patch("reframe.core.preflight.require"), \
                mock.patch("reframe.infrastructure.neptune.Reader", return_value=Reader()), \
                mock.patch("reframe.infrastructure.neptune.candidates") as listed, \
                mock.patch("reframe.infrastructure.network.need_a_vpc") as vpc:
            pipeline.prepare(ctx, prompt=None, say=said.append)
        listed.assert_not_called()
        vpc.assert_not_called()  # the other run's VPC is used
        state = folder.state
        self.assertEqual(state["graph"]["from_run"], source.root.name)
        self.assertEqual(state["reuse"]["workspace_id"], "ws-1")
        self.assertIn(f"reuses run {source.root.name}", "".join(said))


class WorkspaceTest(unittest.TestCase):
    def test_a_connector_is_made_in_the_other_runs_workspace_and_no_workspace_is_made(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = new_run("demo", {"REFRAME_HOME": tmp})
            client = FakeClient()
            ids = workspace.set_up(client, folder, Changes(folder, "t"), workspace_name="reframe-demo-bbbbbb",
                                   connector_name="reframe-demo-bbbbbb-reimagine", connector={"role_arn": "r", "configuration": CONFIGURATION},
                                   account="123456789012", project="demo", sleep=lambda s: None, workspace_id="ws-lent")
        self.assertEqual(ids, {"workspace_id": "ws-lent", "connector_id": "con-1"})
        self.assertEqual(client.changed("create_workspace"), [])
        self.assertEqual(client.changed("create_connector")[0]["workspaceId"], "ws-lent")


class TeardownTest(CommandsTest):
    def ctx(self, folder):
        folder.save("terraform/bootstrap/terraform.tfstate", {})
        ctx = pipeline.Context.load(folder)
        tf = FakeTerraform()
        tf.project = [i for i in tf.project if i["type"] != "aws_vpc"]
        ctx.terraform = lambda: tf
        ctx.client = lambda: self.client
        ctx.api = lambda: FakeApi(connectors=[{"connectorId": "con-2"}])
        return ctx

    def setUp(self):
        super().setUp()
        self.client = FakeClient()
        patcher = mock.patch.multiple("reframe.infrastructure.network", transform_interfaces=lambda aws, vpc: [],
                                      delete_interfaces=lambda aws, changes, vpc: [],
                                      leftovers=lambda aws, run, project: {"exists": [], "stale_index": [], "unchecked": []})
        patcher.start()
        self.addCleanup(patcher.stop)
        self.lender = lending_run(profile="p", terraform="terraform")
        self.borrower = new_run("demo")
        self.borrower.update(project="demo", profile="p", region="us-east-1", terraform="terraform",
                             reuse={"run": self.lender.root.name, "workspace_id": "ws-1"},
                             graph={"kind": "existing", "name": "reframe-demo-aaaaaa-kg", "from_run": self.lender.root.name},
                             transform={"workspace_id": "ws-1", "connector_id": "con-2", "job_id": "job-2"})
        self.borrower.save("changes/terraform-project-apply.receipt.json", {})

    def test_the_borrowers_teardown_leaves_the_workspace_and_graph_alone(self):
        ctx, said = self.ctx(self.borrower), []
        consented = teardown.ask(ctx, lambda prompt: "yes", said.append)
        kinds = [i["kind"] for i in consented]
        self.assertIn("AWS Transform job", kinds)
        self.assertIn("AWS Transform connector", kinds)
        self.assertNotIn("AWS Transform workspace", kinds)
        self.assertIn(f"Run {self.lender.root.name}'s AWS Transform workspace, Neptune graph and network are reused", "".join(said))
        teardown.delete(ctx, consented, said.append)
        self.assertEqual([a["jobId"] for a in self.client.changed("delete_job")], ["job-2"])
        self.assertEqual(self.client.changed("delete_workspace"), [])

    def test_the_lender_is_not_torn_down_while_a_run_reuses_it(self):
        with self.assertRaises(Stop) as raised:
            teardown.ask(self.ctx(self.lender), lambda prompt: "yes", lambda text: None)
        self.assertIn(f"run {self.borrower.root.name} reuses this run's", raised.exception.message)
        self.borrower.update(torn_down="2026-12-02T00:00:00Z")
        self.assertIsNotNone(teardown.ask(self.ctx(self.lender), lambda prompt: "yes", lambda text: None))


class RunCommandTest(CommandsTest):
    def args(self, **k):
        return ns(**{"source": "/src", "tools": "both", "profile": "p", "ref": None, "mode": "autonomous", "region": None, "project": None,
                     "graph": None, "terraform": None, "foreground": False, "reuse": None, **k})

    def test_reuse_is_checked_before_anything_is_made(self):
        lender = lending_run(torn_down="2026-12-01T00:00:00Z")
        with mock.patch.object(commands, "start") as start, mock.patch.object(commands, "claude_signin", return_value=None):
            self.assertEqual(self.call(commands.run, self.args(reuse=lender.root.name)), REFUSED)
            self.assertEqual(self.call(commands.run, self.args(reuse=lending_run().root.name, graph="new")), REFUSED)
            self.assertEqual(self.call(commands.run, self.args(reuse=lending_run().root.name, tools="claude")), REFUSED)
        start.assert_not_called()

    def test_the_run_records_what_it_reuses(self):
        lender = lending_run()
        with mock.patch("reframe.core.setup.load_config", return_value={}), \
                mock.patch.object(commands, "claude_signin", return_value=None), mock.patch.object(commands, "aws_signin", return_value=None), \
                mock.patch.object(commands, "start", return_value=0) as start:
            self.assertEqual(self.call(commands.run, self.args(reuse=lender.root.name)), 0)
        self.assertEqual(start.call_args.kwargs["reuse"], lender.root.name)
        source = Path(self.tmp.name) / "legacy-source"
        source.mkdir()
        (source / "A.cbl").write_text("       PROGRAM-ID. A.\n")
        def prepare(ctx, prompt, say):
            ctx.folder.update(graph={"kind": "existing", "name": "g", "from_run": lender.root.name, "variables": {}})
        with mock.patch("reframe.core.pipeline.prepare", side_effect=prepare), mock.patch.object(commands, "_start_worker", return_value=1):
            self.call(commands.start, source=str(source), profile="p", ref=None, mode="autonomous", region="us-east-1", project=None,
                      graph=None, terraform="terraform", foreground=False, reuse=lender.root.name)
        self.assertEqual(find_run(None).state["reuse_arg"], lender.root.name)


class ClaudeGraphTest(unittest.TestCase):
    def test_claude_graph_is_loaded_into_a_reused_graph_unless_told_not_to(self):
        from reframe.claude import load
        ctx = mock.Mock(state={"graph": {"kind": "existing", "from_run": "aaaaaa"}, "claude": {}})
        self.assertTrue(load.should_load(ctx)[0])
        ctx.state["claude"] = {"graph_load": "no"}
        self.assertFalse(load.should_load(ctx)[0])
        ctx.state = {"graph": {"kind": "existing", "name": "theirs"}, "claude": {}}
        self.assertFalse(load.should_load(ctx)[0])  # a client's cluster still needs the person's yes


class TerraformTest(unittest.TestCase):
    def test_the_new_bucket_lets_the_reused_graphs_loader_read_it(self):
        root = resources.files("reframe.infrastructure") / "terraform"
        project, repo = (root / "project" / "main.tf").read_text(), (root / "modules" / "repo" / "main.tf").read_text()
        self.assertIn("readers       = var.source_readers", project)
        policy = re.search(r'data "aws_iam_policy_document" "readers" \{.*?\n\}', repo, re.S).group(0)
        self.assertIn('actions   = ["s3:GetObject", "s3:ListBucket", "s3:GetBucketLocation"]', policy)
        self.assertIn("identifiers = var.readers", policy)
        self.assertIn("count = length(var.readers) > 0 ? 1 : 0", policy)  # no policy on an ordinary run


if __name__ == "__main__":
    unittest.main()
