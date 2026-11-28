"""Pipeline 4, stage D11: the order of replacement (P4-12, docs/pipeline-4.md section 4 D11). No model.

Each capability has a risk and the list of what it touches (P3-24: money, card data, personal data, security, audit,
record updates, reporting only). Reframe orders the capabilities for replacement in three waves:

1. **Read-only:** it touches reporting only, or nothing on the list, and its risk is low: reports and inquiry screens.
2. **Updates:** it updates records or holds card or personal data, and touches no money, security or audit.
3. **Money, security and audit last:** it touches any of them, or its risk is high (a compliance rule).

Within a wave, lower risk comes first, then final capabilities before drafts, then the specification's own order. A
capability that shares a data contract or a screen with one already placed follows it at once, so what shares data
and screens is replaced together. Each place says why, in words.

    design/order.json: {"order": [{"key", "position", "wave", "reason", "with"}], "waves": {...}}
"""

from __future__ import annotations

from typing import Any

FILE = "design/order.json"
WAVES = {1: "read-only", 2: "updates", 3: "money, security and audit"}
LAST = {"money", "security", "audit"}
UPDATES = {"updates_records", "card_data", "personal_data"}
WORDS = {"money": "money", "card_data": "card data", "personal_data": "personal data", "security": "security", "audit": "audit",
         "updates_records": "record updates", "reporting_only": "reporting only"}
RISK = {"low": 0, "": 1, "medium": 1, "high": 2}


def wave(s: dict[str, Any]) -> int:
    touches = set(s.get("touches") or [])
    if touches & LAST or s.get("risk") == "high":
        return 3
    if touches & UPDATES or s.get("risk") == "medium":
        return 2
    return 1


def shared(a: dict[str, Any], b: dict[str, Any]) -> list[str]:
    """The data contracts and screens two capabilities share."""
    books = {c["copybook"] for c in a.get("contracts") or []} & {c["copybook"] for c in b.get("contracts") or []}
    screens = {x["id"] for x in a.get("screens") or []} & {x["id"] for x in b.get("screens") or []}
    return sorted(books) + sorted(screens)


def why(s: dict[str, Any], w: int) -> str:
    touches = [WORDS.get(t, t) for t in s.get("touches") or []]
    what = f"it touches {', '.join(touches)}" if touches else "it touches nothing on the list"
    risk = f"{s['risk']} risk" if s.get("risk") else "risk not rated"
    lead = {1: "Read-only, so first", 2: "It changes data, so after the read-only capabilities",
            3: "Money, security or audit, so last"}[w]
    return f"{lead}: {what}; {risk}."


def order(specs: list[dict[str, Any]]) -> dict[str, Any]:
    """The replacement order of the specifications, each place with its wave and reason."""
    index = {s["key"]: n for n, s in enumerate(specs)}
    base = sorted(specs, key=lambda s: (wave(s), RISK.get(s.get("risk") or "", 1), s.get("status") != "final", index[s["key"]]))
    placed: list[dict[str, Any]] = []
    done: set[str] = set()
    for s in base:
        if s["key"] in done:
            continue
        queue: list[tuple[dict[str, Any], dict[str, Any] | None]] = [(s, None)]
        while queue:
            x, after = queue.pop(0)
            if x["key"] in done:
                continue
            done.add(x["key"])
            w = wave(x)
            reason = why(x, w)
            if after:
                reason += f" Follows {after['title']}: they share {', '.join(shared(x, after))}."
            placed.append({"key": x["key"], "title": x["title"], "position": len(placed) + 1, "wave": w, "wave_name": WAVES[w],
                           "reason": reason, "with": after["key"] if after else ""})
            queue += [(y, x) for y in base if y["key"] not in done and wave(y) == w and shared(x, y)]
    return {"order": placed, "waves": {WAVES[w]: sum(1 for p in placed if p["wave"] == w) for w in WAVES}}
