"""Pipeline 4, stages D1 and D2 for any stack: the general reader (L1-05, docs/any-legacy.md section 5.4).

For a codebase that is not a mainframe, the design reads its screens and the flow between them from the views, pages and
forms the stack profile found, and gives later stages the same shapes the BMS and CICS readers give (design/screens.json
and design/flow.json), so the journeys, the modern screens and the prototype work as they do on the mainframe.

- **Screens (D1):** one Claude step per batch of view files lists each screen's fields (name, label, kind, validation)
  and actions (buttons, links, submits), each citing its line. Reframe checks the answer: every screen names a file of
  the batch, every cited line exists. An answer that fails is asked again once with the reasons; then the file's screen
  is kept with no fields and the reasons, never guessed.
- **Flow (D2):** links read with no model where a pattern settles them: an `href`, a form's `action`, a redirect, a
  route annotation (`@RequestMapping` and its kin, `@UrlBinding`, `@Path`), the MVC conventions (a controller's action
  renders `Views/<controller>/<action>`, `return "orders/list"` renders that view), and a script page's own path. A link
  no pattern settles goes to one Claude step, checked the same way: its target must be a screen, a route or a file that
  exists, and its lines must exist. What fails twice stays unresolved.
- **Fragments:** a view another view includes (a JSP include, a Razor partial or layout, a Web Forms master page or user
  control, a PHP include), found by pattern, is folded into the screens that include it: they get its fields, actions
  and links, and it is no longer a screen of its own, so no journey starts on a shared header.

Every link and field cites `<path>:<line>` in the snapshot. Nothing here changes the source.
"""

from __future__ import annotations

import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path, PurePosixPath
from typing import Any

FILE = "design/general.json"
BATCH_FILES, BATCH_BYTES = 8, 60_000
METHOD = "general-1"

SCREENS_PROMPT = """Read {input}. It holds the view, page and form files of a legacy {languages} application, each with its lines numbered. The legacy source is under {legacy}/ if you need more; do not change anything.

For each file, give the screen it shows ("files", one entry per file, "file" exactly as listed): its "title" (what a user would call the screen), and
- "fields": every data field: "name" (the input's name or the property it binds, as written), "label" (the visible label, or empty), "kind" ("input" for what the person enters or chooses, "output" for what the screen only shows), "validation" (what the markup or the code checks for it: required, a length, a range, a pattern; empty if nothing) and "line" (the line it is on);
- "actions": every button, link and submit: "label" (as shown), "kind" ("button", "link" or "submit"), "target" (the URL, route, action or file it goes to, exactly as written, or empty) and "line".

Use only what the files show. Cite only lines that exist. A file that is a fragment or layout with no fields or actions of its own gets empty lists. Answer only with the JSON."""

LINKS_PROMPT = """Read {input}. It holds the links in a legacy {languages} application whose target Reframe could not settle from the code's patterns, each with the lines it was found on, and the screens and routes Reframe knows. The legacy source is under {legacy}/; do not change anything.

For each link ("links", one entry per link, "id" exactly as listed), say what it leads to: "to" is a screen id from "screens", a route from "routes", a source file path relative to {legacy}/, or empty if the source cannot show it; "lines" are the lines that show it, as "<path>:<line>". Answer only with the JSON."""

RETRY = """Your answer failed Reframe's checks. Answer again with the whole JSON, fixing these:

{problems}"""

SCREENS_SCHEMA = {"type": "object", "required": ["files"], "properties": {"files": {"type": "array", "items": {
    "type": "object", "required": ["file", "title", "fields", "actions"], "properties": {
        "file": {"type": "string"}, "title": {"type": "string"},
        "fields": {"type": "array", "items": {"type": "object", "required": ["name", "label", "kind", "validation", "line"], "properties": {
            "name": {"type": "string"}, "label": {"type": "string"}, "kind": {"type": "string", "enum": ["input", "output"]},
            "validation": {"type": "string"}, "line": {"type": "integer"}}}},
        "actions": {"type": "array", "items": {"type": "object", "required": ["label", "kind", "target", "line"], "properties": {
            "label": {"type": "string"}, "kind": {"type": "string", "enum": ["button", "link", "submit"]}, "target": {"type": "string"},
            "line": {"type": "integer"}}}}}}}}}
LINKS_SCHEMA = {"type": "object", "required": ["links"], "properties": {"links": {"type": "array", "items": {
    "type": "object", "required": ["id", "to", "lines"], "properties": {"id": {"type": "string"}, "to": {"type": "string"},
                                                                       "lines": {"type": "array", "items": {"type": "string"}}}}}}}


def _hash(value: Any) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True, default=str).encode()).hexdigest()[:16]


def _lines(legacy: Path, rel: str) -> list[str]:
    try:
        return (legacy / rel).read_text(errors="replace").splitlines()
    except OSError:
        return []


def screen_id(rel: str, taken: set[str]) -> str:
    """A screen's id from its file: the path without the usual view folders and the extension, in capitals."""
    p = PurePosixPath(rel)
    parts = [x for x in p.with_suffix("").parts if x.lower() not in {"src", "main", "webapp", "web-inf", "jsp", "views", "templates", "pages",
                                                                        "resources", "public", "app", "web"}] or [p.stem]
    for depth in (2, 3, len(parts)):  # the last two names, and more only where two screens would share them
        name = re.sub(r"[^A-Z0-9]+", "-", "-".join(parts[-depth:]).upper()).strip("-") or "SCREEN"
        if name not in taken:
            taken.add(name)
            return name
    base, n = name, 2
    while f"{base}-{n}" in taken:
        n += 1
    taken.add(f"{base}-{n}")
    return f"{base}-{n}"


def batches(views: list[str], legacy: Path) -> list[list[str]]:
    out: list[list[str]] = [[]]
    size = 0
    for v in views:
        n = (legacy / v).stat().st_size if (legacy / v).is_file() else 0
        if out[-1] and (len(out[-1]) >= BATCH_FILES or size + n > BATCH_BYTES):
            out.append([])
            size = 0
        out[-1].append(v)
        size += n
    return [b for b in out if b]


def screen_problems(answer: dict[str, Any] | None, batch: list[str], legacy: Path) -> list[str]:
    if not answer or not isinstance(answer.get("files"), list):
        return ["no answer"]
    found, seen = [], set()
    for f in answer["files"]:
        name = f.get("file")
        if name not in batch:
            found.append(f"{name}: not a file of this batch")
            continue
        seen.add(name)
        count = len(_lines(legacy, name))
        for what in ("fields", "actions"):
            for item in f.get(what) or []:
                if not 1 <= int(item.get("line") or 0) <= count:
                    found.append(f"{name}: {what[:-1]} {item.get('name') or item.get('label')!r} cites line {item.get('line')}, which {name} does not have ({count} lines)")
        if not str(f.get("title") or "").strip():
            found.append(f"{name}: no title")
    found += [f"{name}: missing from the answer" for name in batch if name not in seen]
    return found


def _numbered(legacy: Path, rel: str) -> str:
    return "\n".join(f"{n:5} {line}" for n, line in enumerate(_lines(legacy, rel), 1))


def read_screens(folder, claude, legacy: Path, views: list[str], words: str, plan_only: bool = False) -> dict[str, Any]:
    """D1 for any stack: the screens of the view files, in the inventory's shape, each made by a checked Claude step."""
    from reframe.claude.steps import stop_for
    from reframe.claude.workspace import paths
    from reframe.design import rounds
    places = paths(folder)
    project = folder.state["project"]
    saved = folder.load(FILE, {}) or {}
    kept, log = saved.get("screens") or {}, saved.get("log") or []
    todo, why, plan = [], [], {}
    for i, batch in enumerate(batches(views, legacy), 1):
        data = {"files": [{"file": v, "lines": _numbered(legacy, v)} for v in batch]}
        key, digest = f"b{i}", _hash([data, METHOD])
        if (kept.get(key) or {}).get("hash") != digest or (kept.get(key) or {}).get("problems"):
            todo.append((key, batch, data, digest))
            why.append((key, rounds.changed(kept.get(key), rounds.parts(data, METHOD))))
    plan = rounds.summary(why, [k for k in kept if k not in {t[0] for t in todo}])
    if plan_only:
        return {"round": plan}
    folder_in = places["analysis"] / "reframe" / "design"
    folder_in.mkdir(parents=True, exist_ok=True)
    for key, batch, data, digest in todo:
        path = folder_in / f"reader-screens-{key}.json"
        path.write_text(json.dumps(data, indent=1))
        prompt = SCREENS_PROMPT.format(input=f"analysis/{project}/{path.relative_to(places['analysis']).as_posix()}", legacy=f"legacy/{project}",
                                       languages=words)
        answer, wrong = None, ["no answer"]
        for attempt in (1, 2):
            step = claude.run(f"reader-screens-{key}{'-retry' if attempt == 2 else ''}", prompt if attempt == 1 else
                              prompt + "\n\n" + RETRY.format(problems="\n".join(f"- {p}" for p in wrong)), timeout=3600, schema=SCREENS_SCHEMA)
            log.append({"part": key, "attempt": attempt, **{k: v for k, v in step.as_json().items() if k in ("ok", "seconds", "tokens", "cost_usd", "problem")}})
            if not step.ok:
                if step.problem in ("limit", "signin"):
                    folder.save(FILE, {**saved, "screens": kept, "log": log})
                    raise stop_for(step, "the screens")
                wrong = [f"the step did not finish ({step.problem})"]
                continue
            answer = claude.structured(step)
            wrong = screen_problems(answer, batch, legacy)
            if not wrong:
                break
        good = [] if wrong else (answer or {}).get("files") or []
        kept[key] = {"hash": digest, "parts": rounds.parts(data, METHOD), "files": batch, "answer": good, "problems": wrong}
        folder.save(FILE, {**saved, "screens": kept, "log": log})
    taken: set[str] = set()
    screens = []
    for key in sorted(kept, key=lambda k: int(k[1:])):
        part = kept[key]
        answered = {f["file"]: f for f in part["answer"]}
        for rel in part["files"]:
            if rel not in views:
                continue
            f = answered.get(rel) or {"title": "", "fields": [], "actions": []}
            screens.append(as_screen(rel, f, screen_id(rel, taken), part["problems"]))
    value = {"reader": "general", "screens": screens, "maps": len(screens), "mapsets": len(screens), "fields": sum(len(s["fields"]) for s in screens),
             "problems": sum(len(s["problems"]) for s in screens), "steps": len(todo), "cost_usd": round(sum(x.get("cost_usd") or 0 for x in log), 2)}
    folder.save(FILE, {**(folder.load(FILE, {}) or {}), "screens": kept, "log": log})
    return {**value, "round": plan}


def as_screen(rel: str, answer: dict[str, Any], sid: str, problems: list[str]) -> dict[str, Any]:
    """One view in the inventory's shape (reframe.design.inventory): fields, keys (its actions), programs and problems."""
    fields = [{"name": str(f.get("name") or ""), "kind": f.get("kind", "input"), "label": str(f.get("label") or ""),
               "validation": str(f.get("validation") or ""), "line": int(f.get("line") or 0), "column": 1, "length": 0,
               "attributes": [f["validation"]] if f.get("validation") else [], "color": "", "highlight": "", "initial": "", "picin": "",
               "picout": "", "justify": "", "occurs": 0, "source_line": int(f.get("line") or 0)} for f in answer.get("fields") or []]
    shown, seen = [], set()
    for a in answer.get("actions") or []:
        key = str(a.get("label") or a.get("target") or "action").strip()[:60]
        if key in seen:
            continue
        seen.add(key)
        shown.append({"key": key, "says": key, "kind": a.get("kind", ""), "target": str(a.get("target") or ""), "line": int(a.get("line") or 0)})
    return {"reader": "general", "mapset": sid, "map": sid, "title": str(answer.get("title") or "") or sid.replace("-", " ").title(), "file": rel,
            "source_line": 1, "size": [0, 0], "symbolic": "", "programs": [{"name": rel, "file": rel}], "fields": fields,
            "counts": {k: sum(1 for f in fields if f["kind"] == k) for k in ("input", "output", "label", "stopper")},
            "keys": {"shown": shown, "handled": [], "shown_not_handled": [], "handled_not_shown": []},
            "problems": [f"the reader's answer failed twice: {p}" for p in problems]}


# ---- D2: the flow ------------------------------------------------------------------------------------------------------

JAVA_CLASS_ROUTE = re.compile(r"@(?:RequestMapping|Path|UrlBinding)\(\s*(?:value\s*=\s*|path\s*=\s*)?\"([^\"]*)\"")
JAVA_METHOD_ROUTE = re.compile(r"@(?:GetMapping|PostMapping|PutMapping|DeleteMapping|PatchMapping|RequestMapping|Path)(?:\(\s*(?:value\s*=\s*|path\s*=\s*)?\"([^\"]*)\")?")
RETURN_VIEW = re.compile(r"return\s+\"([^\":]+)\"\s*;")
RETURN_NAME = re.compile(r"return\s+([A-Z][A-Z0-9_]*)\s*;")  # return LIST_ORDERS_VIEW; with the constant in the class (JPetStore)
CONSTANT = re.compile(r"\bstatic\s+final\s+String\s+(\w+)\s*=\s*\"([^\"]*)\"|\bfinal\s+static\s+String\s+(\w+)\s*=\s*\"([^\"]*)\"")
PAGE_ROUTE = re.compile(r"MapPageRoute\(\s*\"([^\"]*)\"\s*,\s*\"([^\"]*)\"\s*,\s*\"~?/?([^\"]+)\"")  # ASP.NET Web Forms' route table
ROUTE_NAME = re.compile(r"<%\$\s*RouteUrl\s*:\s*RouteName\s*=\s*(\w+)|GetRouteUrl\(\s*\"(\w+)\"")
URL_ACTION = re.compile(r"Url\.Action\(\s*\"(\w+)\"(?:\s*,\s*\"(\w+)\")?")
REDIRECT = re.compile(r"\"redirect:([^\"?]+)|RedirectToAction\(\s*\"(\w+)\"(?:\s*,\s*\"(\w+)\")?|header\(\s*'Location:\s*([^'?]+)|Location:\s*([^\"'?\s]+)")
HREF = re.compile(r"\b(href|action)\s*=\s*[\"']([^\"'#]+)")
ACTION_LINK = re.compile(r"Html\.ActionLink\(\s*\"[^\"]*\"\s*,\s*\"(\w+)\"(?:\s*,\s*\"(\w+)\")?")  # (text, action[, controller])
BEGIN_FORM = re.compile(r"Html\.BeginForm\(\s*\"(\w+)\"(?:\s*,\s*\"(\w+)\")?")  # (action[, controller])
CS_ACTION = re.compile(r"public\s+(?:async\s+)?(?:ActionResult|IActionResult|Task<\w+>|ViewResult)\s+(\w+)\s*\(")


# A view that other views include is a part of theirs, not a screen: a JSP include, a Razor partial or layout, a Web Forms
# master page or user control, a PHP include. Found with no model (L1-09: JPetStore's IncludeTop.jsp was read as a screen).
INCLUDE = re.compile(r"<%@\s*include\s+file\s*=\s*\"([^\"]+)\"|<jsp:include\s+page\s*=\s*\"([^\"]+)\""
                     r"|Html\.(?:Render)?Partial(?:Async)?\(\s*\"([^\"]+)\"|<partial\s+name\s*=\s*\"([^\"]+)\"|\bLayout\s*=\s*\"([^\"]+)\""
                     r"|MasterPageFile\s*=\s*\"([^\"]+)\"|<%@\s*Register\b[^>]*\bSrc\s*=\s*\"([^\"]+)\""
                     r"|\b(?:include|require)(?:_once)?\s*\(?\s*['\"]([^'\"]+\.(?:php|inc|phtml))['\"]", re.I)


# Parts by their kind, by ASP.NET's own conventions: a Razor view named with a leading underscore (_Layout, _ViewStart, a
# partial), a master page and a user control are never pages (L1-09: eShop's _ViewStart and Site.Mobile.Master).
PART_BY_KIND = re.compile(r"(^|/)_[^/]*\.(cshtml|vbhtml)$|\.(master|ascx)$", re.I)


def _included(raw: str, where: str, files: list[str]) -> str | None:
    """An include as written -> the view file it names: relative to the including file, from the root (`/`, `~/`), or by
    its name (a Razor partial or layout named without its folder)."""
    raw = raw.strip()
    if not raw or "$" in raw or "<%" in raw:
        return None
    by_root = raw.lstrip("~").lstrip("/")
    candidates = [(PurePosixPath(where).parent / raw).as_posix(), by_root]
    for c in candidates:
        parts: list[str] = []
        for p in c.split("/"):
            if p == "..":
                parts = parts[:-1]
            elif p not in ("", "."):
                parts.append(p)
        joined = "/".join(parts).lower()
        hit = next((f for f in files if f.lower() == joined or f.lower().endswith("/" + joined)), None)
        if hit:
            return hit
    name = PurePosixPath(by_root).name.lower()
    stem = PurePosixPath(name).stem if "." in name else name
    named = [f for f in files if PurePosixPath(f).stem.lower() == stem and f != where]
    return named[0] if len(named) == 1 else next((f for f in named if "/shared/" in f.lower()), None)


def includes(legacy: Path, files: list[str]) -> dict[str, list[str]]:
    """Each view file -> the view files it includes, and a Razor `_ViewStart` layout for every view under its folder."""
    found: dict[str, list[str]] = defaultdict(list)
    starts = {}
    for rel in files:
        for line in _lines(legacy, rel):
            for m in INCLUDE.finditer(line):
                to = _included(next(g for g in m.groups() if g), rel, files)
                if to and to != rel and to not in found[rel]:
                    found[rel].append(to)
        if PurePosixPath(rel).stem.lower() == "_viewstart":
            starts[str(PurePosixPath(rel).parent)] = found.pop(rel, [])
    for folder, layouts in starts.items():
        for rel in files:
            if (folder == "." or rel.startswith(folder + "/")) and PurePosixPath(rel).stem.lower() != "_viewstart":
                found[rel] += [x for x in layouts if x != rel and x not in found[rel]]
    return {k: v for k, v in found.items() if v}


def fold_fragments(screens: list[dict[str, Any]], included: dict[str, list[str]], rendered: set[str]) -> dict[str, list[str]]:
    """Fold each fragment (a view another view includes and no route renders) into the screens that include it: they get
    its fields and actions, each marked with the fragment's file, and it is no longer a screen. Returns each fragment's
    file and the screens it is part of. `screens` is changed in place."""
    by_file = {s["file"]: s for s in screens}
    fragments = {f for parts in included.values() for f in parts if f in by_file and f not in rendered}
    fragments |= {f for f in by_file if PART_BY_KIND.search(f) and f not in rendered}  # a layout, partial or control even if nothing names it
    def parts_of(rel: str, seen: frozenset[str] = frozenset()) -> list[str]:
        out = []
        for f in included.get(rel, []):
            if f in fragments and f not in seen:
                out += [f] + parts_of(f, seen | {f})
        return list(dict.fromkeys(out))
    part_of: dict[str, list[str]] = defaultdict(list)
    for s in screens:
        if s["file"] in fragments:
            continue
        for f in parts_of(s["file"]):
            part = by_file[f]
            part_of[f].append(s["map"])
            s["fields"] += [{**x, "from": f} for x in part["fields"]]
            have = {k["key"] for k in s["keys"]["shown"]}
            s["keys"]["shown"] += [{**k, "from": f} for k in part["keys"]["shown"] if k["key"] not in have]
            s["problems"] += [p for p in part["problems"] if p not in s["problems"]]
        s["counts"] = {k: sum(1 for x in s["fields"] if x["kind"] == k) for k in ("input", "output", "label", "stopper")}
    screens[:] = [s for s in screens if s["file"] not in fragments]
    return {f: sorted(set(part_of.get(f, []))) for f in sorted(fragments)}


def _clean(url: str) -> str:
    if url.strip() in ("~", "~/"):  # ASP.NET's application root
        return "/"
    url = re.sub(r"\$\{[^}]*\}|<%=?[^%]*%>|@\{[^}]*\}|~", "", url.strip())
    url = re.sub(r"/+", "/", url.split("?")[0].split("#")[0].strip())
    return "/" + url.strip("/") if url else ""


def routes(legacy: Path, files: list[str]) -> dict[str, dict[str, Any]]:
    """Route -> {handler file, line, renders: [view names], redirects: [targets]}: read from the code with no model."""
    found: dict[str, dict[str, Any]] = {}
    for rel in files:
        lines = _lines(legacy, rel)
        suffix = PurePosixPath(rel).suffix.lower()
        if suffix in (".cs", ".vb"):
            for pr in PAGE_ROUTE.finditer("\n".join(lines)):  # routes.MapPageRoute("Name", "Catalog/Edit/{id}", "~/Catalog/Edit.aspx")
                project = PurePosixPath(rel).parent.parent if PurePosixPath(rel).parent.name == "App_Start" else PurePosixPath(rel).parent
                page = next((f for f in files if f == (project / pr.group(3)).as_posix() or f.endswith("/" + pr.group(3))), pr.group(3))
                at = "\n".join(lines)[:pr.start()].count("\n") + 1
                found.setdefault("/" + pr.group(2).strip("/"), {"handler": page, "line": 1, "renders": [page], "redirects": [], "name": pr.group(1),
                                                            "declared": f"{rel}:{at}"})
        if suffix in (".java", ".kt", ".groovy"):
            text = "\n".join(lines)
            constants = {a or c: b if a else d for a, b, c, d in CONSTANT.findall(text)}
            base = ""
            cls = re.search(r"^\s*(?:public\s+)?(?:final\s+)?class\s", text, re.M)
            head = text[:cls.start()] if cls else ""
            top = JAVA_CLASS_ROUTE.search(head)
            if top:
                base = _clean(top.group(1))
            for n, line in enumerate(lines, 1):
                mm = JAVA_METHOD_ROUTE.search(line)
                if mm and (not cls or n > text[:cls.start()].count("\n") + 1):
                    route = _clean(base + "/" + (mm.group(1) or "")) or base or "/"
                    body = "\n".join(lines[n:n + 400])  # the method, up to the next mapping
                    body = re.split(r"@(?:Get|Post|Put|Delete|Patch|Request)Mapping\b|@Path\b", body)[0]
                    found.setdefault(route, {"handler": rel, "line": n, "renders": [], "redirects": []})
                    named = RETURN_NAME.findall(body)
                    found[route]["renders"] += [v for v in RETURN_VIEW.findall(body)] + [
                        constants[k] for k in named if k in constants and not constants[k].startswith("redirect:")]
                    found[route]["redirects"] += [_clean(constants[k][len("redirect:"):]) for k in named if constants.get(k, "").startswith("redirect:")]
                    found[route]["redirects"] += [_clean(r[0]) for r in REDIRECT.findall(body) if r[0]]
        elif suffix in (".cs", ".vb") and re.search(r"Controller\.(cs|vb)$", rel):
            controller = re.sub(r"Controller\.(cs|vb)$", "", PurePosixPath(rel).name)
            for n, line in enumerate(lines, 1):
                m = CS_ACTION.search(line)
                if not m:
                    continue
                action = m.group(1)
                body = "\n".join(lines[n:n + 40])
                nxt = CS_ACTION.search(body)
                body = body[:nxt.start()] if nxt else body
                route = f"/{controller}/{action}"
                renders = [f"{controller}/{action}"] if re.search(r"\bView\((?!\s*\")", body) else []  # View() or View(model): the action's own view
                renders += [f"{controller}/{v}" for v in re.findall(r"\bView\(\s*\"(\w+)\"", body)]
                redirects = [f"/{(r[2] or controller)}/{r[1]}" for r in REDIRECT.findall(body) if r[1]]
                found.setdefault(route, {"handler": rel, "line": n, "renders": [], "redirects": []})
                found[route]["renders"] += renders
                found[route]["redirects"] += redirects
                if action == "Index":
                    found.setdefault(f"/{controller}", found[route])
        elif suffix in (".php", ".asp", ".pl", ".cgi", ".rb", ".py", ".aspx") or (suffix in (".jsp", ".html", ".htm") and "WEB-INF/" not in rel):  # a page at its own path
            redirects = [_clean(r[3] or r[4]) for r in REDIRECT.findall("\n".join(lines)) if (r[3] or r[4])]
            found.setdefault("/" + rel, {"handler": rel, "line": 1, "renders": [rel] if suffix != ".py" else [], "redirects": redirects})
            if PurePosixPath(rel).name.lower() == "default.aspx":  # ~ is the application's root, and Default.aspx its default page
                found.setdefault("/", found["/" + rel])
    return found


def resolve_view(name: str, views: dict[str, str]) -> str | None:
    """A view name (`orders/list`, `Orders/Index`, or a page's path) -> the screen id whose file it names."""
    name = name.strip("/").lower()
    if not name:
        return None
    for rel, sid in views.items():
        stem = PurePosixPath(rel).with_suffix("").as_posix().lower()
        if rel.lower() == name or stem.endswith("/" + name) or stem == name:
            return sid
    return None


def used_files(legacy: Path, rel: str, stems: dict[str, list[str]]) -> list[str]:
    """The codebase's own files a handler uses, one level deep: the classes it names whose file is in the source."""
    text = "\n".join(_lines(legacy, rel))
    names = set(re.findall(r"\b([A-Z][A-Za-z0-9_]{2,})\b", text))
    return sorted({f for n in names for f in stems.get(n, []) if f != rel})


def read_flow(folder, claude, legacy: Path, screens: dict[str, Any], stack: dict[str, Any], plan_only: bool = False) -> dict[str, Any]:
    """D2 for any stack: the links between screens, by pattern where one settles it and by a checked Claude step for the rest.
    The ends of a link are view files and routes; each route stands for the screens it renders, or those it redirects to."""
    from reframe.source import profile
    views = {s["file"]: s["map"] for s in screens["screens"]}
    code = sorted({p.relative_to(legacy).as_posix() for p in legacy.rglob("*") if p.is_file()
                   and not profile.is_library(p.relative_to(legacy).as_posix())
                   and profile.language(p.relative_to(legacy).as_posix(), p.read_bytes()[:4096]) not in (None, "SQL")})
    stems: dict[str, list[str]] = defaultdict(list)
    for rel in code:
        stems[PurePosixPath(rel).stem].append(rel)
    table = routes(legacy, code)
    screens_of: dict[str, set[str]] = defaultdict(set)
    for rel, sid in views.items():
        screens_of[rel].add(sid)
    links: list[dict[str, Any]] = []
    unsettled: list[dict[str, Any]] = []
    keys: list[dict[str, Any]] = []

    lower = {k.lower(): k for k in table}  # ASP.NET matches routes in any case
    named = {v["name"]: k for k, v in table.items() if v.get("name")}

    def target_of(raw: str, where: str) -> str | None:
        """A link as written -> a route Reframe knows, or a view file."""
        url = _clean(raw)
        if url.lower() in lower:
            return lower[url.lower()]
        relative = "/" + (PurePosixPath(where).parent / raw.split("?")[0]).as_posix().lstrip("/") if raw and not raw.startswith("/") else url
        for candidate in (url, relative):
            if candidate in table:
                return candidate
        sid = resolve_view(url, views) or resolve_view(relative, views)
        return next(rel for rel, s in views.items() if s == sid) if sid else None

    for route, r in table.items():
        for v in r["renders"]:
            sid = resolve_view(v, views)
            if sid:
                screens_of[route].add(sid)
                links.append({"kind": "renders", "from": route, "to": next(rel for rel, x in views.items() if x == sid),
                              "lines": [f"{r['handler']}:{r['line']}"], "how": "pattern"})
        for red in r["redirects"]:
            to = target_of(red, r["handler"])
            link = {"kind": "redirect", "from": route, "to": to or red, "lines": [f"{r['handler']}:{r['line']}"], "how": "pattern"}
            (links if to else unsettled).append(link)
    for _ in range(3):  # a route that renders nothing stands for the screens its redirects reach
        for link in links:
            if link["kind"] == "redirect" and not any(x["kind"] == "renders" and x["from"] == link["from"] for x in links):
                screens_of[link["from"]] |= screens_of.get(link["to"], set())
    for s in screens["screens"]:
        rel = s["file"]
        targets: dict[str, list[str]] = defaultdict(list)
        for n, line in enumerate(_lines(legacy, rel), 1):
            helpers = [(m.group(1), m.group(2)) for m in URL_ACTION.finditer(line)] + [(m.group(1) or m.group(2), None) for m in ROUTE_NAME.finditer(line)]
            found = [("form" if kind == "action" else "href", raw) for kind, raw in HREF.findall(line)
                     if not raw.startswith(("http:", "https:", "mailto:", "javascript:")) and not re.search(r"\.(css|js|png|jpe?g|gif|svg|ico)$", raw)
                     and not (helpers and raw.lstrip().startswith(("@", "<%")))]  # a helper's link is read from the helper, below
            for m in URL_ACTION.finditer(line):
                found.append(("href", f"/{m.group(2) or PurePosixPath(rel).parent.name}/{m.group(1)}"))
            for m in ROUTE_NAME.finditer(line):
                if (m.group(1) or m.group(2)) in named:
                    found.append(("href", named[m.group(1) or m.group(2)]))
            for kind, pattern in (("href", ACTION_LINK), ("form", BEGIN_FORM)):
                for m in pattern.finditer(line):
                    found.append((kind, f"/{m.group(2) or PurePosixPath(rel).parent.name}/{m.group(1)}"))
            for kind, raw in found:
                to = target_of(raw, rel)
                link = {"kind": kind, "from": rel, "to": to or raw, "lines": [f"{rel}:{n}"], "how": "pattern"}
                (links if to else unsettled).append(link)
                if to:
                    targets[raw].append(to)
                    targets[raw.rsplit("/", 1)[-1]].append(to)
        for k in s["keys"]["shown"]:
            written = str(k.get("target") or "")
            direct = target_of(written, rel) if written else None
            leads = list(targets.get(written) or ([direct] if direct else []))
            keys.append({"screen": s["map"], "key": k["key"], "to": sorted(set(leads))})
    resolved, unresolved = settle(folder, claude, legacy, unsettled, views, table, stack, plan_only)
    links += resolved
    rendered = {x["to"] for x in links if x["kind"] == "renders"}
    fragments = fold_fragments(screens["screens"], includes(legacy, sorted(views)), rendered)
    screens["fragments"] = fragments
    for rel, parents in fragments.items():  # a fragment's links and actions are those of every screen it is part of
        sid = views[rel]
        screens_of[rel] = set(parents)
        for other in screens_of.values():
            if sid in other:
                other.discard(sid)
                other |= set(parents)
        keys = [k for k in keys if k["screen"] != sid] + [{**k, "screen": p, "from": rel} for k in keys if k["screen"] == sid for p in parents]
    for s in screens["screens"]:  # the code behind a screen: the handlers that render it and what they use
        handlers = sorted({table[x["from"]]["handler"] for x in links if x["kind"] == "renders" and x["to"] == s["file"] and x["from"] in table}
                          | {table[x["to"]]["handler"] for x in links if x["kind"] == "form" and x["from"] == s["file"] and x["to"] in table})
        used = sorted({f for h in handlers for f in used_files(legacy, h, stems)})
        s["programs"] = [{"name": p, "file": p} for p in dict.fromkeys([s["file"], *handlers, *used])]
    reached = {sid for link in links if link["kind"] != "renders" for sid in screens_of.get(link["to"], set())}
    entries = {sid for r in ("/", "/index.php", "/index.html", "/index.jsp") for sid in screens_of.get(r, set())}
    reach = [{"screen": s["map"], "reached": "navigated" if s["map"] in reached else "entry" if s["map"] in entries else "unreached"}
             for s in screens["screens"]]
    return {"reader": "general", "links": links, "keys": keys, "reach": reach, "unresolved": unresolved, "transactions": [], "fragments": fragments,
            "routes": {k: {"handler": v["handler"], "line": v["line"]} for k, v in sorted(table.items())},
            "screens_of_programs": {k: sorted(v) for k, v in screens_of.items() if v},
            "counts": {"by_pattern": sum(1 for x in links if x.get("how") == "pattern"), "by_model": sum(1 for x in links if x.get("how") == "model"),
                       "unresolved": len(unresolved)}}


def link_problems(answer: dict[str, Any] | None, asked: list[dict[str, Any]], legacy: Path, views: dict[str, str], table: dict[str, Any]) -> list[str]:
    if not answer or not isinstance(answer.get("links"), list):
        return ["no answer"]
    from reframe.reconcile.decide import missing_evidence
    known, found, seen = {a["id"] for a in asked}, [], set()
    for x in answer["links"]:
        if x.get("id") not in known:
            found.append(f"{x.get('id')}: not a link listed")
            continue
        seen.add(x["id"])
        to = str(x.get("to") or "")
        if to and to not in views.values() and to not in table and not (legacy / to).is_file():
            found.append(f"{x['id']}: {to!r} is not a screen, a route or a file in the source")
        bad = missing_evidence([str(c) for c in x.get("lines") or []], legacy)
        if bad:
            found.append(f"{x['id']}: lines that do not exist: {', '.join(bad)}")
    found += [f"{i}: missing from the answer" for i in sorted(known - seen)]
    return found


def settle(folder, claude, legacy: Path, unsettled: list[dict[str, Any]], views: dict[str, str], table: dict[str, Any], stack: dict[str, Any],
           plan_only: bool) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """The links no pattern settled, by one checked Claude step; asked again once, then left unresolved."""
    from reframe.claude.steps import stop_for
    from reframe.claude.workspace import paths
    if not unsettled or plan_only or claude is None:
        return [], [{**x, "why": "no pattern settles it"} for x in unsettled]
    asked = [{"id": f"L{n:03d}", "from": x["from"], "written": x["to"], "kind": x["kind"], "lines": x["lines"]} for n, x in enumerate(unsettled, 1)]
    data = {"links": asked, "screens": [{"id": sid, "file": rel} for rel, sid in views.items()], "routes": sorted(table)}
    saved = folder.load(FILE, {}) or {}
    digest = _hash([data, METHOD])
    before = saved.get("links") or {}
    if before.get("hash") == digest and not before.get("problems"):
        answer, wrong = before.get("answer"), []
    else:
        places, project = paths(folder), folder.state["project"]
        folder_in = places["analysis"] / "reframe" / "design"
        folder_in.mkdir(parents=True, exist_ok=True)
        path = folder_in / "reader-links.json"
        path.write_text(json.dumps(data, indent=1))
        prompt = LINKS_PROMPT.format(input=f"analysis/{project}/{path.relative_to(places['analysis']).as_posix()}", legacy=f"legacy/{project}",
                                     languages=stack["words"]["languages"])
        answer, wrong = None, ["no answer"]
        log = saved.get("log") or []
        for attempt in (1, 2):
            step = claude.run(f"reader-links{'-retry' if attempt == 2 else ''}", prompt if attempt == 1 else
                              prompt + "\n\n" + RETRY.format(problems="\n".join(f"- {p}" for p in wrong)), timeout=3600, schema=LINKS_SCHEMA)
            log.append({"part": "links", "attempt": attempt, **{k: v for k, v in step.as_json().items() if k in ("ok", "seconds", "tokens", "cost_usd", "problem")}})
            if not step.ok:
                if step.problem in ("limit", "signin"):
                    folder.save(FILE, {**saved, "log": log})
                    raise stop_for(step, "the screen flow")
                wrong = [f"the step did not finish ({step.problem})"]
                continue
            answer = claude.structured(step)
            wrong = link_problems(answer, asked, legacy, views, table)
            if not wrong:
                break
        folder.save(FILE, {**(folder.load(FILE, {}) or {}), "links": {"hash": digest, "answer": answer if not wrong else None, "problems": wrong}, "log": log})
    if wrong:
        return [], [{**x, "why": "; ".join(wrong)} for x in unsettled]
    by_id = {x["id"]: x for x in (answer or {}).get("links") or []}
    resolved, unresolved = [], []
    sid_file = {sid: rel for rel, sid in views.items()}
    for a, x in zip(asked, unsettled):
        got = by_id.get(a["id"]) or {}
        to = str(got.get("to") or "")
        if not to:
            unresolved.append({**x, "why": "the source cannot show where it leads"})
            continue
        to = sid_file.get(to) or to
        resolved.append({**x, "to": to, "lines": x["lines"] + [c for c in got.get("lines") or [] if c not in x["lines"]], "how": "model"})
    return resolved, unresolved


def check(found: dict[str, Any], legacy: Path) -> list[str]:
    """Every link's lines exist and it joins two things that exist (as reframe.design.flow.check does for the mainframe)."""
    from reframe.reconcile.decide import missing_evidence
    problems = []
    for link in found["links"]:
        bad = missing_evidence(link["lines"], legacy)
        if bad:
            problems.append(f"{link['kind']} {link['from']} -> {link['to']}: lines that do not exist: {', '.join(bad)}")
        for end in (link["from"], link["to"]):
            if end not in found.get("routes", {}) and not (legacy / end).is_file():
                problems.append(f"{link['kind']} {link['from']} -> {link['to']}: {end} is not a route or a file in the source")
    return problems
