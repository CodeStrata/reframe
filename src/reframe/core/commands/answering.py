"""`reframe answer`: a waiting question from AWS Transform or the Claude assessment (specification section 5)."""

from __future__ import annotations

import sys
from typing import Any

from reframe.core import commands
from reframe.core.errors import Stop
from reframe.core.runfolder import RunFolder, iso


def answer(args) -> int:
    from reframe.transform import answers
    try:
        folder = commands.find_run(args.run)
    except Stop as stop:
        return commands._fail(stop)
    pending = folder.load("question.json")
    if not pending:
        claude_pending = folder.load("claude-question.json")  # pipeline 1's question comes first
        if claude_pending:
            return _answer_claude(folder, claude_pending, args)
        commands.say("Nothing is waiting for an answer.\n")
        return 0
    if pending.get("kind") == "claude":
        return _answer_claude(folder, pending, args)
    question = answers.Question(pending["id"], pending["kind"], pending["text"], tuple(pending.get("options") or ()),
                                tuple(pending.get("replies") or ()), pending.get("interaction_origin_id"), pending.get("schema") or {})
    if not args.choices and not args.text:
        commands.say(f"AWS asks ({question.kind}, since {pending.get('asked_at')}):\n\n{question.text.strip()}\n\n")
        for number, label in enumerate(question.options, 1):
            commands.say(f"  {number}. {label}\n")
        hint = ("reframe answer <number> [<number>...]" if question.kind in ("catalog", "select") else "reframe answer <number>")
        commands.say("\nAnswer with " + (f"{hint}, or " if question.options else "") + "reframe answer --text \"...\"\n")
        return 0
    try:
        choices = [int(c) for c in args.choices]
        reply = answers.interactive(question, choices, args.text)
    except ValueError as error:
        sys.stderr.write(f"{error}\n")
        return 2
    folder.save("answer.json", {"id": question.id, "text": reply.text, "reason": reply.reason, "at": iso()})
    folder.event("answer_given", id=question.id)
    commands.say(f"Answer recorded: {reply.text[:300]}\n")
    commands.say("The worker sends it within a minute." if folder.worker_pid() else "Run reframe resume to send it.")
    commands.say("\n")
    return 0


def _answer_claude(folder: RunFolder, pending: dict[str, Any], args) -> int:
    """A pipeline 2 question (the plugin's preflight answers, the rule-extraction estimate, loading an existing cluster)."""
    options = pending.get("options") or []
    if not args.choices and not args.text:
        commands.say(f"The Claude assessment asks (since {pending.get('asked_at')}):\n\n{pending['text'].strip()}\n\n")
        for number, label in enumerate(options, 1):
            commands.say(f"  {number}. {label}\n")
        commands.say("\nAnswer with reframe answer <number>" + (", or reframe answer --text \"...\"" if pending["id"].startswith("claude-preflight") else "") + "\n")
        return 0
    if args.text and not pending["id"].startswith("claude-preflight"):
        sys.stderr.write("this question takes one of the numbered options\n")
        return 2
    if args.choices:
        if len(args.choices) != 1 or not args.choices[0].isdigit() or not 1 <= int(args.choices[0]) <= len(options):
            sys.stderr.write(f"choose one number from 1 to {len(options)}\n")
            return 2
        text = options[int(args.choices[0]) - 1]
        text = text.removeprefix("Reframe's answer: ")
    else:
        text = args.text.strip()
    folder.save("claude-answer.json", {"id": pending["id"], "text": text, "reason": "answered with reframe answer", "at": iso()})
    folder.event("answer_given", id=pending["id"])
    commands.say(f"Answer recorded: {text[:300]}\n")
    commands.say("The worker uses it within a minute.\n" if folder.worker_pid("claude") else "Run reframe resume to continue.\n")
    return 0
