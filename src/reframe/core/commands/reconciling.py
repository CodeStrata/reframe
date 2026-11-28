"""`reframe reconcile` and `reframe review` (pipeline 3, docs/pipeline-3.md)."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from reframe.core import commands
from reframe.core.errors import Outcome, Stop


def reconcile(args) -> int:
    """Pipeline 3 on a run where both pipelines are done: record the request, then the worker runs stages R0 to R7."""
    from reframe.core import ui
    from reframe.reconcile import pipeline as reconcile_pipeline
    try:
        folder = commands.find_run(args.run)
        if getattr(args, "open", False):
            from reframe.report.reconciled import PAGE
            if not folder.exists(PAGE):
                raise Stop(Outcome.REFUSED, f"run {folder.root.name} has no reconciliation page yet; reframe reconcile makes it")
            commands.say(f"Reconciliation: {folder.path(PAGE)}\n")
            subprocess.run(["open" if sys.platform == "darwin" else "xdg-open", str(folder.path(PAGE))], check=False)
            return 0
        context = str(Path(args.context).expanduser().resolve()) if args.context else None
        if context and not Path(context).is_dir():
            raise Stop(Outcome.REFUSED, f"the context folder {args.context} does not exist")
    except Stop as stop:
        return commands._fail(stop)
    pid = folder.worker_pid("reconcile")
    if pid:
        ui.ok(f"Run {folder.root.name}: the reconciliation is already running (process {pid}).")
        return 0
    settings = reconcile_pipeline.request(folder, context=context, auth=args.auth, max_batches=args.max_batches)
    ui.section(f"Run {folder.root.name} · reconciliation, round {settings['round']}")
    kept = settings.get("context")  # a context folder given before is kept when this request names none
    ui.hint(f"sign-in: {settings['auth']} · batch limit {settings['max_batches']}" + (f" · context: {kept}" if kept else " · no context folder"))
    if args.foreground:
        return commands.worker(type("Args", (), {"folder": str(folder.root), "task": "reconcile"})())
    pid = commands._start_worker(folder, "reconcile")
    ui.panel(f"The reconciliation runs in the background (process {pid}). It needs no AWS resources.\n"
             "Follow it:  reframe status   ·   reframe events --follow", "Started", "green")
    return 0


def review(args) -> int:
    """Several reviewers' files (docs/pipeline-3.md, section 8.11): coverage, sign-offs and disagreements; runs nothing."""
    from reframe.core import ui
    from reframe.reconcile import reviews
    try:
        folder = commands.find_run(args.run)
        context = Path(args.context).expanduser().resolve()
        if not context.is_dir():
            raise Stop(Outcome.REFUSED, f"the context folder {args.context} does not exist")
    except Stop as stop:
        return commands._fail(stop)
    value = reviews.summary(folder, context)
    ui.section(f"Run {folder.root.name} · reviews in {context}")
    if not value["reviewers"]:
        ui.warn("No review download of this run's snapshot in the folder. Download your marks from a review page (Your review) into it.")
    else:
        short = {"aws": "AWS Transform", "claude": "Claude", "reconciled": "Reconciled"}
        ui.table(["Reviewer", "Page and file", "Agree / change / question", "Coverage", "Signed off"],
                 [[r["reviewer"] or "(no name)", f"{short[r['page']]}: {r['file']}",
                   f"{r['marks'].get('agree', 0)} / {r['marks'].get('change', 0)} / {r['marks'].get('question', 0)}",
                   f"{r['marked']} of {r['items']} ({round(100 * r['coverage'])}%)", ", ".join(x["name"] or x["function"] for x in r["signoffs"]) or "–"]
                  for r in value["reviewers"]])
    if value["disagreements"]:
        ui.state("Disagreements", f"{len(value['disagreements'])} item(s) marked differently; the next round takes Needs change or Question over Agree", "bold yellow")
        names = {"agree": "Agree", "change": "Needs change", "question": "Question"}
        ui.table(["Item", "Marks", "Next round"],
                 [[d["key"], "; ".join(f"{m['reviewer'] or 'a reviewer'}: {names.get(m['status'], m['status'])}" + (f" ({m['comment']})" if m["comment"] else "")
                                      for m in d["marks"]), names.get(d["combined"], d["combined"])] for d in value["disagreements"]])
    elif value["reviewers"]:
        ui.ok("No two reviewers marked an item differently.")
    for i in value["ignored"]:
        ui.hint(f"ignored {i['file']}: {i['why']}")
    ui.state("Next", f"reframe reconcile --context {context} combines these marks in the next round", "bright_cyan")
    return 0
