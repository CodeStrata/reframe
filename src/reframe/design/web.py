"""Pipeline 4, stages D1 and D2 on a mainframe with a web front end (MP-09, found by MP-05 on Bank-of-Z).

Some mainframe codebases have browser pages beside their BMS maps: HTML pages whose scripts call the programs through an
API layer (Bank-of-Z's go through IBM z/OS Connect). The BMS and CICS readers read the maps; the pages are read by the
general reader (reframe.design.general, a checked Claude step per batch, each field and action citing its line) and its
links by pattern, then a checked step. The two sets of screens and links are joined into one inventory and one flow, so
the journeys, the modern screens and the prototype cover both.

A page's calls are followed to the programs with no model:

- the page's scripts call a method of the API client (`api.accounts.getAccount(...)`), or fetch a URL themselves;
- the client's method builds a URL (`${baseUrl}/accounts/${accountId}`) with an HTTP method (GET unless it says);
- a z/OS Connect operation (`operations/<the path, URL-encoded>/<method>/operation.yaml`) names its asset (`zasset:`);
- the asset (`zosAssets/<name>/zosAsset.yaml`) names its program (`program:`), or an IMS transaction code, which IMS's
  own definitions turn into its program: a type-2 command (`CREATE TRAN NAME(x) SET(PGM(y))`, often in JCL) or the
  stage 1 macros (`APPLCTN PSB=y` then `TRANSACT CODE=x`).

Each call cites every line on the way. A page reaching a program gets it among its programs, so the page joins the
domain of that program's rules, as a BMS map does. The calls a page makes itself count for that; the calls of a script
every page shares (a header's lookup) count only for a page that makes none of its own. A call nothing settles is listed,
never guessed.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any
from urllib.parse import unquote

PAGE = re.compile(r"<(?:html|body)\b", re.I)
ACTIVE = re.compile(r"<(?:script|form)\b", re.I)
SKIP = re.compile(r"(^|/)(docs?|_layouts|_includes|site|node_modules|vendor|dist|build|tests?)/", re.I)
VERBS = ("get", "post", "put", "patch", "delete")


def _rel(p: Path, legacy: Path) -> str:
    return p.relative_to(legacy).as_posix()


def _text(p: Path) -> str:
    try:
        return p.read_text(errors="replace")
    except OSError:
        return ""


def _line(text: str, at: int) -> int:
    return text.count("\n", 0, at) + 1


def pages(legacy: Path) -> list[str]:
    """The browser pages of the front end: HTML files with a page's body and a script or a form, outside documentation,
    site templates, tests and libraries."""
    from reframe.source import profile
    found = []
    for p in sorted(legacy.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in (".html", ".htm"):
            continue
        rel = _rel(p, legacy)
        if SKIP.search(rel) or profile.is_library(rel):
            continue
        head = _text(p)[:65536]
        if PAGE.search(head) and ACTIVE.search(head):
            found.append(rel)
    return found


# ---- z/OS Connect --------------------------------------------------------------------------------------------------------

def _value(text: str, key: str) -> tuple[str, int]:
    m = re.search(rf"^\s*{key}\s*:\s*[\"']?([^\"'\s#]+)", text, re.M)
    return (m.group(1), _line(text, m.start(1))) if m else ("", 0)


IMS_TRAN = re.compile(r"\bCREATE\s+TRAN(?:SACTION)?\s+NAME\(\s*([\w$#@]+)\s*\)\s*\+?\s*SET\s*\((?:[^()]|\([^()]*\))*?\bPGM\(\s*([\w$#@]+)", re.I | re.S)
APPLCTN = re.compile(r"^\S*\s+APPLCTN\b.*?\bPSB=\(?([\w$#@]+)", re.I | re.M)
TRANSACT = re.compile(r"^\S*\s+TRANSACT\b.*?\bCODE=\(?([\w$#@]+)", re.I | re.M)


def ims_programs(legacy: Path) -> dict[str, tuple[str, str]]:
    """IMS transaction code -> (program, the line that says so), from IMS's own definitions in the snapshot."""
    from reframe.design.contracts import ddl_files
    from reframe.source import kinds
    found: dict[str, tuple[str, str]] = {}
    for p in [*ddl_files(legacy), *kinds.files(legacy, "ims-stage1")]:
        text = _text(p)
        for m in IMS_TRAN.finditer(text):
            found.setdefault(m.group(1).upper(), (m.group(2).upper(), f"{_rel(p, legacy)}:{_line(text, m.start())}"))
        program = ""
        for m in sorted([*APPLCTN.finditer(text), *TRANSACT.finditer(text)], key=lambda x: x.start()):
            if m.re is APPLCTN:
                program = m.group(1).upper()
            elif program:
                found.setdefault(m.group(1).upper(), (program, f"{_rel(p, legacy)}:{_line(text, m.start())}"))
    return found


def operations(legacy: Path) -> list[dict[str, Any]]:
    """z/OS Connect's operations: each path and method with the asset it runs and the program (or IMS transaction) the
    asset names, citing the lines that say so."""
    found = []
    ims: dict[str, tuple[str, str]] | None = None
    for op in sorted(legacy.rglob("operation.yaml")):
        verb, path_dir = op.parent.name.lower(), op.parent.parent
        if verb not in VERBS or path_dir.parent.name != "operations":
            continue
        text = _text(op)
        asset, line = _value(text, "zasset")
        if not asset:
            continue
        entry: dict[str, Any] = {"method": verb.upper(), "path": unquote(path_dir.name), "asset": asset, "program": "", "transaction": "",
                 "lines": [f"{_rel(op, legacy)}:{line}"]}
        definition = path_dir.parent.parent / "zosAssets" / asset / "zosAsset.yaml"
        if definition.is_file():
            body = _text(definition)
            for key, slot in (("program", "program"), ("transactionCode", "transaction")):
                value, n = _value(body, key)
                if value:
                    entry[slot] = value.upper()
                    entry["lines"].append(f"{_rel(definition, legacy)}:{n}")
        if entry["transaction"] and not entry["program"]:
            ims = ims_programs(legacy) if ims is None else ims
            if entry["transaction"] in ims:
                entry["program"], cite = ims[entry["transaction"]]
                entry["lines"].append(cite)
        found.append(entry)
    return found


# ---- the pages' calls ----------------------------------------------------------------------------------------------------

URL = re.compile(r"`([^`]*/[^`]*)`|'(/[^'\s]*)'|\"(/[^\"\s]*)\"")
METHOD_DEF = re.compile(r"^\s*(?:async\s+)?(\w+)\s*\([^)]*\)\s*\{|^\s*(\w+)\s*[:=]\s*(?:async\s+)?(?:function\b[^(]*)?\([^)]*\)\s*(?:=>\s*)?\{", re.M)
CALL = re.compile(r"\bapi(?:\.\w+)*\.(\w+)\s*\(")
FETCH = re.compile(r"\bfetch\s*\(\s*(`[^`]*`|'[^']*'|\"[^\"]*\")")
VERB = re.compile(r"\bmethod\s*:\s*['\"](\w+)['\"]", re.I)
SCRIPT = re.compile(r"<script\b[^>]*\bsrc\s*=\s*[\"']([^\"']+)[\"']|\bimport\s+[\w{}\s,*]*\s*from\s*[\"']([^\"']+)[\"']", re.I)
KEYWORDS = {"if", "for", "while", "switch", "catch", "function", "return", "constructor"}


def shape(url: str) -> str:
    """A URL as a path with its parameters blank: `${base}/accounts/${id}?x` and `/accounts/{accountId}` both give
    `/accounts/{}`."""
    url = re.sub(r"^\$\{[^}]*\}", "", url.strip()).split("?")[0]
    url = re.sub(r"\$\{[^}]*\}|\{[^}]*\}|:\w+", "{}", url)
    return "/" + url.strip("/")


def _body(text: str, start: int) -> str:
    depth, i = 0, text.index("{", start)
    for j in range(i, len(text)):
        depth += {"{": 1, "}": -1}.get(text[j], 0)
        if depth == 0:
            return text[i:j + 1]
    return text[i:]


def urls_in(text: str, rel: str, base: int = 0, offset_text: str | None = None) -> list[dict[str, Any]]:
    """The URLs a piece of script builds, with the HTTP method it names (GET when it names none)."""
    whole = offset_text if offset_text is not None else text
    named = VERB.search(text)
    verb = named.group(1).upper() if named else "GET"
    found = []
    for m in URL.finditer(text):
        raw = next(g for g in m.groups() if g is not None)
        if re.search(r"\.(html?|js|css|png|svg|jpe?g|gif|ico)(\?|$)", raw) or "/" not in raw or raw.startswith(("http:", "https:")) and "${" not in raw:
            continue
        found.append({"method": verb, "url": raw, "shape": shape(raw), "line": f"{rel}:{_line(whole, base + m.start())}"})
    return found


def client_methods(legacy: Path, scripts: list[str]) -> dict[str, list[dict[str, Any]]]:
    """Each method of the scripts that builds a URL: its name -> the URLs it builds."""
    found: dict[str, list[dict[str, Any]]] = {}
    for rel in scripts:
        text = _text(legacy / rel)
        for m in METHOD_DEF.finditer(text):
            name = m.group(1) or m.group(2)
            if name in KEYWORDS:
                continue
            body = _body(text, m.end() - 1)  # from the brace that opens the body, past any default value's braces
            urls = urls_in(body, rel, m.end() - 1, text)
            if urls:
                found.setdefault(name, []).extend({**u, "method_line": f"{rel}:{_line(text, m.start(1) if m.group(1) else m.start(2))}"} for u in urls)
    return found


def scripts_of(legacy: Path, rel: str, seen: set[str] | None = None) -> list[str]:
    """The page's own scripts: those it loads or imports, and theirs, within the snapshot."""
    seen = seen if seen is not None else set()
    out = []
    for m in SCRIPT.finditer(_text(legacy / rel)):
        raw = (m.group(1) or m.group(2) or "").split("?")[0]
        if raw.startswith(("http:", "https:", "//")):
            continue
        p = (legacy / rel).parent / raw
        if not p.suffix:
            p = p.with_suffix(".js")
        try:
            target = _rel(p.resolve(), legacy.resolve())
        except ValueError:
            continue
        if target in seen or not (legacy / target).is_file():
            continue
        seen.add(target)
        out += [target, *scripts_of(legacy, target, seen)]
    return out


def calls(legacy: Path, page_rels: list[str]) -> dict[str, dict[str, Any]]:
    """For each page, the calls its scripts make and the program each reaches: {"calls": [...], "open": [...]}."""
    from reframe.source import profile
    ops = operations(legacy)
    by_shape: dict[tuple[str, str], list[dict[str, Any]]] = {}
    for o in ops:
        by_shape.setdefault((o["method"], shape(o["path"])), []).append(o)

    def reach(u: dict[str, Any]) -> list[dict[str, Any]]:
        exact = by_shape.get((u["method"], u["shape"])) or []
        if exact:
            return exact
        # the client may put a base path in front: the operation's path is the end of the URL
        return [o for (verb, s), found in by_shape.items() if verb == u["method"] and u["shape"].endswith(s) and s != "/" for o in found]

    out: dict[str, dict[str, Any]] = {}
    for page in page_rels:
        scripts = [s for s in scripts_of(legacy, page) if not profile.is_library(s)]
        methods = client_methods(legacy, scripts)
        text = _text(legacy / page)
        made: list[tuple[str, list[dict[str, Any]], str]] = []
        for rel, body in [(page, text)] + [(s, _text(legacy / s)) for s in scripts]:
            for m in CALL.finditer(body):
                if m.group(1) in methods:
                    made.append((m.group(1), methods[m.group(1)], f"{rel}:{_line(body, m.start())}"))
            for m in FETCH.finditer(body):
                made.append(("fetch", urls_in(m.group(1), rel, m.start(1), body), f"{rel}:{_line(body, m.start())}"))
        found, left, seen = [], [], set()
        for name, urls, where in made:
            for u in urls:
                targets = reach(u)
                if not targets:
                    left.append({"call": name, "method": u["method"], "url": u["url"], "lines": [where, u["line"]]})
                    continue
                for o in targets:
                    mark = (name, o["method"], o["path"], o["asset"])
                    if mark in seen:
                        continue
                    seen.add(mark)
                    found.append({"call": name, "from": where.rsplit(":", 1)[0], "method": o["method"], "path": o["path"], "asset": o["asset"], "program": o["program"],
                                  "transaction": o["transaction"], "lines": list(dict.fromkeys([where, u.get("method_line", u["line"]), u["line"], *o["lines"]]))})
        if found or left:
            out[page] = {"calls": found, "open": left}
    return out


# ---- joining them to the mainframe's inventory and flow --------------------------------------------------------------------

def join(found: dict[str, Any], linked: dict[str, Any], web_found: dict[str, Any], web_linked: dict[str, Any],
         reached: dict[str, dict[str, Any]], programs: dict[str, str]) -> None:
    """Adds the pages to the BMS inventory and their links to the CICS flow, in place. A page's programs are the page
    and the programs its calls reach (by name, as the rules name them), so it joins those programs' domain."""
    for s in web_found["screens"]:
        mine = reached.get(s["file"]) or {}
        s["calls"] = mine.get("calls") or []
        s["open_calls"] = mine.get("open") or []
        own = [c for c in s["calls"] if c["from"] == s["file"]] or s["calls"]  # a shared header's lookup counts only for a page with no call of its own
        names = sorted({c["program"] for c in own if c["program"]})
        s["programs"] = s["programs"] + [{"name": n, "file": programs.get(n, n)} for n in names if n not in {p["name"] for p in s["programs"]}]
    found["screens"] = list(found.get("screens") or []) + web_found["screens"]
    found["problems"] = found.get("problems", 0) + web_found.get("problems", 0)
    found["web"] = {"pages": len(web_found["screens"]), "steps": web_found.get("steps", 0), "cost_usd": web_found.get("cost_usd", 0),
                    "calls": sum(len(s["calls"]) for s in web_found["screens"]), "open": sum(len(s["open_calls"]) for s in web_found["screens"])}
    titles = {s["map"]: s["title"] for s in web_found["screens"]}
    linked["links"] = linked["links"] + web_linked["links"]
    linked["keys"] = linked["keys"] + web_linked["keys"]
    linked["unresolved"] = list(linked.get("unresolved") or []) + list(web_linked.get("unresolved") or [])
    linked["reach"] = linked["reach"] + [{"screen": r["screen"], "title": titles.get(r["screen"], ""), "reached": r["reached"],
                                          "programs": [p["name"] for s in web_found["screens"] if s["map"] == r["screen"] for p in s["programs"]],
                                          "transactions": []} for r in web_linked["reach"]]
    for k, v in web_linked["screens_of_programs"].items():  # the pages' own files and routes; never a COBOL program's name
        linked["screens_of_programs"][k] = sorted(set(linked["screens_of_programs"].get(k) or []) | set(v))
    linked["calls"] = [{"screen": s["map"], **c} for s in web_found["screens"] for c in s["calls"]]
    linked["web"] = {"routes": web_linked.get("routes") or {}, "counts": web_linked.get("counts") or {}, "fragments": web_linked.get("fragments") or {}}
    linked["counts"] = {**linked.get("counts", {}), "web links": len(web_linked["links"]), "calls": len(linked["calls"])}
