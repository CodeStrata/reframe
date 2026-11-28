"""`reframe design` and `reframe export` (pipeline 4 and the exports, docs/pipeline-4.md and docs/sharing.md)."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from reframe.core import commands
from reframe.core.errors import Outcome, Stop


def design(args) -> int:
    """`reframe design` (docs/pipeline-4.md): a design round, its plan, the package copied out, or a copy's readiness."""
    from reframe.core import ui
    from reframe.design import handover, package, pipeline
    if args.check:
        found = handover.readiness(Path(args.check).expanduser())
        ui.section(f"Package copy {args.check}")
        ui.table(["File", "Placeholders left"], [[k, str(len(v))] for k, v in found["files"].items()] or [["–", "0"]])
        if found["drafts"]:
            ui.hint(f"{len(found['drafts'])} draft capabilities: confirm them with the owner before building them")
        (ui.ok if found["ready"] else ui.hint)("ready for forward engineering" if found["ready"] else f"{found['placeholders']} placeholders to fill in; START-HERE.md says how")
        return 0 if found["ready"] else 1
    try:
        folder = commands.find_run(args.run)
        if args.package:
            done = package.copy_out(folder, Path(args.package).expanduser().resolve(), args.form)
            if done["left"]:
                raise Stop(Outcome.REFUSED, "; ".join(done["left"][:5]))
            ui.ok(f"Package v{done['version']} copied to {done['path']}: {done['written']} files. Open START-HERE.md there.")
            return 0
        context = Path(args.context).expanduser().resolve() if args.context else None
        claude = None
        if not args.plan:
            from reframe.claude import preflight
            from reframe.reconcile.pipeline import claude_code
            report = preflight.check(args.auth, aws_identity=preflight.run_identity(folder) if args.auth == "bedrock" else None)
            if not report.ok:
                raise Stop(Outcome.REFUSED, report.problems())
            claude = claude_code(folder, args.auth)
        if args.plan:
            value = pipeline.run(folder, claude, context, args.stack, args.plan)
        else:
            folder.lock("design")  # one round at a time: two at once write the same parts and pay Claude twice (26 November 2026)
            try:
                value = pipeline.run(folder, claude, context, args.stack, args.plan)
            finally:
                folder.unlock("design")
    except (Stop, ValueError) as stop:
        return commands._fail(stop if isinstance(stop, Stop) else Stop(Outcome.REFUSED, str(stop)))
    ui.section(f"Run {folder.root.name} · the design" + (" · plan" if args.plan else f" · round {value['round']}"))
    ui.table(["Stage", "Redone", "Kept"], [[k, ", ".join(x["name"] or "No domain" for x in v["redone"]) or "–", str(len(v["kept"]))]
                                            for k, v in value["stages"].items()])
    if args.plan:
        ui.hint(value["note"])
        return 0
    ui.ok(f"What changed: {value['changes']}")
    ui.ok(f"Package v{value['package']['version']}" + (" (new)" if value["package"]["new"] else " (unchanged)") + f": {value['package']['path']}")
    page = folder.path("outputs/design/index.html")
    ui.ok(f"The design page: {page}")
    if value.get("problems"):
        ui.hint(f"{len(value['problems'])} problems the checks still found; they are on the design page")
    if args.open:
        subprocess.run(["open" if sys.platform == "darwin" else "xdg-open", str(page)], check=False)
    return 0


def export(args) -> int:
    """`reframe export --to xlsx` (docs/sharing.md, section 7): the reconciled results as one workbook; `--to jira` or
    `--to azure-devops` (section 8): the design's backlog as that tool's CSV import file. Runs nothing."""
    from reframe.core import ui
    from reframe.report import export as exporter
    if args.to in ("jira", "azure-devops"):
        return _export_backlog(args)
    try:
        folder = commands.find_run(args.run)
        given = args.context or (folder.state.get("reconcile") or {}).get("context")
        context = Path(given).expanduser().resolve() if given else None
        if context and not context.is_dir():
            raise Stop(Outcome.REFUSED, f"the context folder {given} does not exist")
        target = Path(args.out).expanduser().resolve() if args.out else None
        value = exporter.export(folder, target, context)
    except Stop as stop:
        return commands._fail(stop)
    ui.section(f"Run {folder.root.name} · export to Excel")
    ui.table(["Sheet", "Rows"], [[k, str(v)] for k, v in value["counts"].items()])
    if context:
        ui.hint(f"review downloads read from {context}: {len(value['read'])}, with marks on {value['marks']} item(s)")
        for i in value["ignored"]:
            ui.hint(f"ignored {i['file']}: {i['why']}")
    else:
        ui.hint("no context folder: the workbook has no reviewers' marks")
    ui.ok(f"Workbook: {value['path']}")
    if args.open:
        subprocess.run(["open" if sys.platform == "darwin" else "xdg-open", str(value["path"])], check=False)
    return 0


def _export_backlog(args) -> int:
    from reframe.core import ui
    from reframe.report import backlog
    try:
        folder = commands.find_run(args.run)
        if args.context:
            raise Stop(Outcome.REFUSED, "--context adds reviewers' marks to the xlsx workbook; a backlog is built from the design's final specifications")
        value = backlog.export(folder, args.to, Path(args.out).expanduser().resolve() if args.out else None)
    except Stop as stop:
        return commands._fail(stop)
    c = value["counts"]
    ui.section(f"Run {folder.root.name} · backlog for {value['tool']}")
    rows = [["Epics", str(c["epics"])]] + ([["Features", str(c["features"])]] if args.to == "azure-devops" else []) + [
        ["Stories", f"{c['stories']} ({c['final']} final)"], ["Requirements", str(c["requirements"])], ["Acceptance criteria", str(c["criteria"])]]
    ui.table(["Item", "Count"], rows)
    ui.ok(f"Import file: {value['path']}")
    ui.hint("Import it with " + ("Jira's CSV import; map Issue ID and Parent so the stories join their epics, and Acceptance Criteria to your field "
                                 "for it (the description holds them too)." if args.to == "jira" else
                                 "Azure DevOps's Import work items (Boards, Queries); the Title 1 to 3 columns make the hierarchy."))
    if args.open:
        subprocess.run(["open" if sys.platform == "darwin" else "xdg-open", str(value["path"])], check=False)
    return 0
