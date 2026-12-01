"""P1-31: a run that reuses another run's AWS resources (reframe run --reuse <run>; docs/specification.md, section 4, stage 2).

The run makes its own source bucket, sandbox and reimagine roles, reimagine connector and AWS Transform job. It reuses
the other run's AWS Transform workspace, its Neptune graph and the graph's network (VPC, subnets, security group, bulk-loader
role). The owner's decision (1 December 2026): a new bucket each run and the rest shared, so a run neither waits for a new
graph nor uses up a VPC.

AWS Transform's reimagine connector is created with one bucket (s3BucketArn), so each run has its own connector in the
shared workspace. The graph's bulk-loader role reads only the bucket it was made for, so the new run's bucket policy lets
that role read the new bucket: nothing of the other run's is changed.

The lending run is found from its own records: its Terraform receipt (the connector values) and its AWS Transform IDs.
Before anything is made, read-only calls check that its graph is still available and its workspace still there. Teardown
never lists what was reused, and a run whose resources another run still uses is not torn down until that run is.
"""

from __future__ import annotations

from typing import Any

from reframe.core.errors import NotSent, Outcome, Stop
from reframe.core.runfolder import RunFolder, find_run


def lender(run: str) -> RunFolder:
    """The run whose resources are reused, refused when it cannot lend them."""
    folder = find_run(run)
    state = folder.state
    if state.get("torn_down"):
        raise Stop(Outcome.REFUSED, f"run {run} is torn down; its AWS resources are gone. Start without --reuse for new ones")
    if state.get("reuse"):
        raise Stop(Outcome.REFUSED, f"run {run} reuses run {state['reuse']['run']}'s resources itself; use --reuse {state['reuse']['run']}")
    applied = folder.load("changes/terraform-project-apply.receipt.json") or {}
    connector = (applied.get("outputs") or {}).get("reimagine_connector") or {}
    if not connector.get("configuration") or not (state.get("transform") or {}).get("workspace_id"):
        raise Stop(Outcome.REFUSED, f"run {run} has not made its graph and AWS Transform workspace yet (no receipts for them)")
    return folder


def borrow(source: RunFolder, account: str, region: str, bucket: str, reader, workspaces: list[dict[str, Any]]) -> dict[str, Any]:
    """What the new run records: the graph's Terraform values with the new run's bucket, the workspace, and the loader role
    the new bucket lets read. `reader` is a neptune.Reader; `workspaces` is AWS Transform's listing of workspaces."""
    state, run = source.state, source.root.name
    if state.get("account") != account or state.get("region") != region:
        raise Stop(Outcome.REFUSED, f"run {run} is in another AWS account or region ({state.get('region')}); --reuse needs the same ones")
    connector = source.load("changes/terraform-project-apply.receipt.json")["outputs"]["reimagine_connector"]
    configuration = {**connector["configuration"], "s3BucketArn": f"arn:aws:s3:::{bucket}"}
    arn = configuration.get("neptuneClusterArn")
    try:
        cluster = next((c for c in reader.clusters() if c.get("DBClusterArn") == arn), None)
    except NotSent as error:
        raise Stop(Outcome.WAITING_SIGNIN, f"the Neptune clusters could not be read ({str(error)[:200]})") from error
    if cluster is None:
        raise Stop(Outcome.REFUSED, f"run {run}'s Neptune graph is not in this region any more")
    if cluster.get("Status") != "available":
        raise Stop(Outcome.REFUSED, f"run {run}'s Neptune graph is {cluster.get('Status') or 'in an unknown state'}, not available")
    workspace_id = state["transform"]["workspace_id"]
    if not any((w.get("id") or w.get("workspaceId")) == workspace_id for w in workspaces):
        raise Stop(Outcome.REFUSED, f"run {run}'s AWS Transform workspace is not there any more")
    name = str(cluster.get("DBClusterIdentifier") or arn)
    variables = {"existing_graph": {"name": name, "cluster_arn": arn, "cluster_resource_id": configuration["neptuneClusterResourceId"],
                                    "configuration": configuration},
                 "source_readers": [configuration["neptuneBulkUploadRoleArn"]]}
    return {"reuse": {"run": run, "workspace_id": workspace_id},
            "graph": {"kind": "existing", "name": name, "from_run": run, "variables": variables}}


def borrowers(folder: RunFolder) -> list[str]:
    """The runs, not torn down, that reuse this run's resources: in the same runs folder (<runs>/<project>/<run>)."""
    found = []
    for path in sorted(folder.root.parent.parent.glob("*/*/run.json")):
        state = RunFolder(path.parent).state
        if (state.get("reuse") or {}).get("run") == folder.root.name and not state.get("torn_down"):
            found.append(path.parent.name)
    return found
