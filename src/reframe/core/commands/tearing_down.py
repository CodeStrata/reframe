"""`reframe teardown`: the run's AWS resources, deleted by their recorded IDs after consent (specification section 4, stage 9)."""

from __future__ import annotations

import sys

from reframe.core import commands
from reframe.core.errors import EXIT_CODES, NotSent, Outcome, Stop
from reframe.core.runfolder import claude_only


def teardown(args) -> int:
    from reframe.core import pipeline
    from reframe.core import teardown as stage
    try:
        folder = commands.find_run(args.run)
    except Stop as stop:
        return commands._fail(stop)
    if claude_only(folder.state):
        commands.say(f"Run {folder.root.name} is Claude-only: it created no AWS resources, so there is nothing to tear down.\n")
        return 0
    pid = folder.worker_pid("run") or folder.worker_pid("claude")
    if pid:
        return commands._fail(Stop(Outcome.REFUSED, f"a worker is still running this run (process {pid}); wait for it to stop, or stop it, first"))
    if not sys.stdin.isatty():
        return commands._fail(Stop(Outcome.REFUSED, "reframe teardown asks for consent, so it needs a terminal"))
    ctx = pipeline.Context.load(folder)
    try:
        folder.lock()
        consented = stage.ask(ctx, commands._prompt, commands.say)
        if consented is None:
            return 0
        commands.say("\nDeleting, in order. This takes about 15 minutes with a new Neptune graph"
            + (", and about 20 more while AWS releases the graph loader's network interfaces" if any(i["kind"].startswith("Lambda") for i in consented) else "")
            + ".\n")
        result = stage.delete(ctx, consented, commands.say)
    except Stop as stop:
        return commands._fail(stop)
    except NotSent as error:
        return commands._fail(Stop(Outcome.WAITING_SIGNIN, f"{error}. Sign in with aws sso login --profile {folder.state.get('profile')}, "
                                                  "then run reframe teardown again; nothing more was deleted"))
    finally:
        folder.unlock()
    left = result["leftovers"]
    commands.say("\n")
    if left["exists"]:
        commands.say("Still in AWS after teardown:\n" + "".join(f"  - {arn}\n" for arn in left["exists"]))
    if left["stale_index"]:
        commands.say(f"AWS's tag index still lists {len(left['stale_index'])} deleted resources; each is gone in its own service.\n")
    if left.get("unchecked"):
        commands.say("Tagged and not checked by Reframe:\n" + "".join(f"  - {arn}\n" for arn in left["unchecked"]))
    connector = [s for s in result["steps"] if s["step"] == "connector" and s["outcome"].startswith("left over")]
    if connector:
        commands.say(f"The connector {ctx.names()['connector']} is {connector[0]['outcome']}. Its IAM role is deleted, so it can reach nothing.\n")
    commands.say("Teardown finished.\n" if not left["exists"] else "Teardown finished with resources still in AWS; run reframe teardown again.\n")
    return 0 if not left["exists"] else EXIT_CODES[Outcome.FAILED]
