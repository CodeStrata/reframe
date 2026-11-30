"""The stack profile (L1-01, docs/any-legacy.md section 4): what the codebase is, worked out after the snapshot with no
model, and recorded in `stack-profile.json` in the run folder.

- **languages,** counted by file and by line: by extension, and by content where an extension is shared (`.inc`, `.h`,
  `.prc`); a mainframe member with no extension is classed as `reframe.source.kinds` classes it;
- **family,** from the languages that carry most of the code (more than half its lines; SQL counts toward none, since
  every stack has a schema). JavaScript and TypeScript count
  toward `front-end` only when no other family has a quarter of the code: a web application's scripts belong to it.
  Libraries kept in the tree (`node_modules`, `vendor`, `packages`, minified files) are not counted;
- **what it has,** each with the files that show it: user interface, routes, jobs and data;
- **words,** for the prompts: the languages' names and what an agent follows through the code.

`reframe run --legacy <family>` overrides the family; the profile records both what was found and what was told.
"""

from __future__ import annotations

import re
import zipfile
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath
from typing import Any

from reframe.source import kinds

FILE = "stack-profile.json"
FAMILIES = ("mainframe", "java", "dotnet", "web-script", "front-end", "native", "4gl", "mixed")
SAMPLE = 50
READ = 1 << 20  # bytes of each file searched for the patterns below

MAINFRAME_LANGUAGES = {"cobol": "COBOL", "copybook": "COBOL", "dclgen": "COBOL", "bms": "BMS", "jcl": "JCL", "proc": "JCL",
                       "include": "JCL", "csd": "CICS CSD", "assembler": "HLASM", "macro": "HLASM", "pli": "PL/I",
                       "pli-copybook": "PL/I", "rexx": "REXX", "easytrieve": "Easytrieve", "ddl": "SQL", "ims-stage1": "IMS",
                       "dbd": "IMS", "psb": "IMS", "mfs": "IMS", "control-card": "JCL", "natural": "Natural"}
"""Reframe's mainframe kinds -> the language they are written in. Natural is a 4GL (section 4); the rest are mainframe."""

OTHER = {
    ".java": ("Java", "java"), ".jsp": ("JSP", "java"), ".jspx": ("JSP", "java"), ".jsf": ("JSF", "java"), ".xhtml": ("JSF", "java"),
    ".groovy": ("Groovy", "java"), ".kt": ("Kotlin", "java"), ".kts": ("Kotlin", "java"),
    ".cs": ("C#", "dotnet"), ".vb": ("VB.NET", "dotnet"), ".aspx": ("ASP.NET", "dotnet"), ".ascx": ("ASP.NET", "dotnet"),
    ".master": ("ASP.NET", "dotnet"), ".asax": ("ASP.NET", "dotnet"), ".ashx": ("ASP.NET", "dotnet"), ".cshtml": ("Razor", "dotnet"),
    ".vbhtml": ("Razor", "dotnet"), ".razor": ("Razor", "dotnet"),
    ".php": ("PHP", "web-script"), ".phtml": ("PHP", "web-script"), ".pl": ("Perl", "web-script"), ".pm": ("Perl", "web-script"),
    ".cgi": ("Perl", "web-script"), ".rb": ("Ruby", "web-script"), ".erb": ("Ruby", "web-script"), ".py": ("Python", "web-script"),
    ".asp": ("classic ASP", "web-script"),
    ".js": ("JavaScript", "front-end"), ".jsx": ("JavaScript", "front-end"), ".mjs": ("JavaScript", "front-end"),
    ".ts": ("TypeScript", "front-end"), ".tsx": ("TypeScript", "front-end"), ".vue": ("Vue", "front-end"),
    ".c": ("C", "native"), ".cpp": ("C++", "native"), ".cc": ("C++", "native"), ".cxx": ("C++", "native"), ".hpp": ("C++", "native"),
    ".rpg": ("RPG", "4gl"), ".rpgle": ("RPG", "4gl"), ".sqlrpgle": ("RPG", "4gl"), ".p": ("Progress 4GL", "4gl"), ".w": ("Progress 4GL", "4gl"),
    ".srw": ("PowerBuilder", "4gl"), ".sru": ("PowerBuilder", "4gl"), ".srd": ("PowerBuilder", "4gl"), ".frm": ("VB6", "4gl"),
    ".bas": ("VB6", "4gl"), ".cls": ("VB6", "4gl"), ".vbp": ("VB6", "4gl"), ".pas": ("Delphi", "4gl"), ".dfm": ("Delphi", "4gl"),
    ".dpr": ("Delphi", "4gl"), ".fmb": ("Oracle Forms", "4gl"), ".fmt": ("Oracle Forms", "4gl"),
}
"""Extension -> (language, family) outside the mainframe table."""

SHARED = {".inc", ".h", ".prc"}  # extensions more than one stack uses: classed by content
SKIPPED_FOLDERS = {"node_modules", "bower_components", "vendor", "packages", "third_party", "thirdparty", ".git", ".svn", ".idea",
                   ".vscode", "target", "bin", "obj", "dist", "build", ".gradle", "__pycache__", "umd", "esm"}
# Libraries a web application keeps beside its own scripts, by name (found on eShopModernizing, L1-09): jQuery and its plugins,
# Bootstrap, Modernizr, Popper, Respond and the like, their Visual Studio IntelliSense files and type definitions, ASP.NET's
# own WebForms scripts, and the `lib` folder of wwwroot.
LIBRARY_FILES = re.compile(r"^(jquery|bootstrap|modernizr|popper|respond|knockout|angular|react|react-dom|vue|lodash|underscore|moment|"
                           r"require|backbone|handlebars|mustache|toastr|select2|signalr|_references)([.\-_].*)?\.(js|ts|css)$"
                           r"|(-vsdoc|\.intellisense)\.js$|\.d\.ts$", re.I)
LIBRARY_PATHS = re.compile(r"(^|/)(Scripts/WebForms|wwwroot/lib)/", re.I)
BUILD_WRAPPERS = re.compile(r"(^|/)(mvnw|gradlew|build|restore|setup|install|clean|publish)\.(cmd|bat)$", re.I)
"""Batch files that build or install the code, not jobs of the system."""

LANGUAGE_FAMILY = {lang: family for lang, family in OTHER.values()} | {lang: "mainframe" for lang in MAINFRAME_LANGUAGES.values()} \
    | {"Natural": "4gl", "PHP": "web-script", "C": "native", "C++": "native", "JCL": "mainframe", "SQL": "data"}
"""Language -> family. SQL is `data`: every stack has a schema, so it counts toward no family."""

# what the codebase has: (pattern on the path, pattern on the content, or None), each shown by the files that match
UI = [(r"\.(bms|mfs|jsp|jspx|xhtml|jsf|aspx|ascx|master|cshtml|vbhtml|razor|erb|phtml|vue|frm|dfm|fmb|srw)$", None),
      (r"(^|/)(templates|views|pages|WEB-INF/jsp)/.+\.html?$", None),
      (r"\.php$", r"<(html|form|input|body)\b"), (r"\.(jsx|tsx)$", r"<[A-Z]?\w+[^>]*>")]
ROUTES = [(r"\.csd$", None), (r"\.ya?ml$", r"resourceDefinitions:"), (r"(^|/)web\.xml$", r"<servlet-mapping>"),
          (r"(^|/)struts[\w-]*\.xml$", r"<action\b"), (r"(^|/)(RouteConfig|Startup|Program)\.cs$", r"MapRoute|MapControllerRoute|app\.Map"),
          (r"(^|/)Global\.asax(\.cs)?$", None), (r"(^|/)config/routes\.rb$", None), (r"(^|/)urls\.py$", r"\bpath\(|\burl\("),
          (r"\.java$", r"@(Controller|RestController|RequestMapping|GetMapping|PostMapping|WebServlet|Path|UrlBinding)\b|extends\s+\w*ActionBean\b|implements\s+ActionBean\b"),
          (r"Controller\.(cs|vb)$", r"\bclass\s+\w+Controller\b"),
          (r"\.php$", r"\$(app|router)->(get|post|map)\(|Route::(get|post)"), (r"\.(js|ts)$", r"\$routeProvider|\bcreateRouter\(|<Route\b|RouterModule\.for")]
JOBS = [(r"\.(jcl|prc|proc|ca7)$", None), (r"(^|/)(crontab|cron\.d/.+)$", None), (r"\.(bat|cmd)$", None),
        (r"\.java$", r"@Scheduled\b|implements\s+(org\.quartz\.)?Job\b|@EnableBatchProcessing\b"), (r"\.xml$", r"<batch:job\b|<job\s+id=|<Task\s+xmlns=")]
DATA = [(r"\.(sql|ddl|dcl|dbd|psb|hbm\.xml|edmx)$", None), (r"\.cpy$", None),
        (r"\.java$", r"@(Entity|Table)\b"), (r"\.xml$", r"<mapper\s+namespace=|<hibernate-mapping\b"),
        (r"\.(cs|vb)$", r":\s*DbContext\b|\bInherits\s+DbContext\b|\[Table\("), (r"(^|/)db/(schema|structure)\.rb$|(^|/)db/migrate/.+\.rb$", None),
        (r"(^|/)models\.py$", r"models\.Model\b")]

WORDS = {
    "mainframe": {"follow": "a PERFORM, CALL or copybook", "program": "program"},
    "other": {"follow": "a call, an include, an import or an inherited method", "program": "source file"},
}


def is_library(name: str) -> bool:
    parts = PurePosixPath(name).parts
    return (any(p in SKIPPED_FOLDERS for p in parts[:-1]) or bool(re.search(r"\.min\.(js|css)$", name)) or parts[-1].startswith(".")
            or bool(LIBRARY_FILES.search(parts[-1])) or bool(LIBRARY_PATHS.search(name)))


def language(name: str, head: bytes) -> str | None:
    """The language of one file, or None for a file that is not code (documentation, data, configuration, pictures)."""
    suffix = PurePosixPath(name).suffix.lower()
    if suffix in OTHER:
        return OTHER[suffix][0]
    if suffix in SHARED:
        text = head.decode("utf-8", errors="replace")
        if suffix == ".h":
            return "C"
        if re.search(r"<\?php", text):
            return "PHP"
        if re.search(r"^\s*#\s*(include|define|ifndef)\b", text, re.M):
            return "C"
        if re.search(r"^//\S*\s+(EXEC|DD|PROC|PEND|SET|IF|INCLUDE)\b", text, re.M):
            return "JCL"
        return None
    kind = kinds.classify(name, head)
    return MAINFRAME_LANGUAGES.get(kind) if kind else None


def family_of(lines: dict[str, int]) -> str:
    """The family that carries most of the code's lines. Front-end scripts count only when no other family has a quarter."""
    by_family: Counter[str] = Counter()
    for lang, n in lines.items():
        if LANGUAGE_FAMILY.get(lang) != "data":
            by_family[LANGUAGE_FAMILY.get(lang, "mixed")] += n
    total = sum(by_family.values())
    if not total:
        return "mixed"
    servers = {f: n for f, n in by_family.items() if f != "front-end"}
    if servers and max(servers.values()) >= total / 4:
        top, n = max(servers.items(), key=lambda kv: kv[1])
        return top if n > sum(servers.values()) / 2 else "mixed"
    top, n = by_family.most_common(1)[0]
    return top if n > total / 2 else "mixed"


def _matches(rules: list[tuple[str, str | None]], name: str, text: str) -> bool:
    if rules is JOBS and BUILD_WRAPPERS.search(name):
        return False
    for path_pattern, content_pattern in rules:
        if re.search(path_pattern, name, re.I) and (content_pattern is None or re.search(content_pattern, text)):
            return True
    return False


def profile_members(members: list[tuple[str, bytes, int]], told: str | None = None) -> dict[str, Any]:
    """The profile of a list of (path in the snapshot, the file's first bytes, its line count)."""
    files: Counter[str] = Counter()
    lines: Counter[str] = Counter()
    has: dict[str, list[str]] = defaultdict(list)
    skipped = 0
    for name, head, count in sorted(members):
        if is_library(name):
            skipped += 1
            continue
        lang = language(name, head)
        text = head.decode("utf-8", errors="replace")
        if lang:
            files[lang] += 1
            lines[lang] += count
        for what, rules in (("ui", UI), ("routes", ROUTES), ("jobs", JOBS), ("data", DATA)):
            if _matches(rules, name, text):
                has[what].append(name)
    found = family_of(dict(lines))
    family = told or found
    names = [lang for lang, _ in lines.most_common() if LANGUAGE_FAMILY.get(lang) == family] or [lang for lang, _ in lines.most_common(2)]
    if family == "mainframe":  # the prompts read "COBOL" as before; PL/I alone, or HLASM alone, names itself
        names = ["COBOL"] if "COBOL" in lines else names[:1]
    return {
        "family": family, "found": found, "told": told,
        "languages": {lang: {"files": files[lang], "lines": lines[lang], "family": LANGUAGE_FAMILY.get(lang, "mixed")}
                      for lang, _ in lines.most_common()},
        "has": {what: {"count": len(has[what]), "files": has[what][:SAMPLE]} for what in ("ui", "routes", "jobs", "data")},
        "skipped": skipped,
        "words": {"languages": _joined(names[:2]), **WORDS["mainframe" if family == "mainframe" else "other"]},
    }


def _joined(names: list[str]) -> str:
    return " and ".join(names) if names else "the source"


def files_with(root: Path, what: str) -> list[str]:
    """Every file under root that shows `what` (ui, routes, jobs or data), in name order; the profile records a sample."""
    rules = {"ui": UI, "routes": ROUTES, "jobs": JOBS, "data": DATA}[what]
    found = []
    for p in sorted(root.rglob("*")):
        if p.is_file() and not p.is_symlink():
            rel = p.relative_to(root).as_posix()
            if not is_library(rel) and _matches(rules, rel, p.read_bytes()[:READ].decode("utf-8", errors="replace")):
                found.append(rel)
    return found


def profile_archive(archive: Path, told: str | None = None) -> dict[str, Any]:
    members = []
    with zipfile.ZipFile(archive) as z:
        for m in z.infolist():
            if m.is_dir():
                continue
            with z.open(m) as handle:
                head = handle.read(READ)
                count = head.count(b"\n") + sum(chunk.count(b"\n") for chunk in iter(lambda: handle.read(READ), b""))
            members.append((m.filename, head, count))
    return profile_members(members, told)


def profile_folder(root: Path, told: str | None = None) -> dict[str, Any]:
    """The same from a folder (the guided run reads a local source before the snapshot)."""
    members = []
    for p in sorted(root.rglob("*")):
        if p.is_file() and not p.is_symlink():
            rel = p.relative_to(root).as_posix()
            data = b"" if is_library(rel) else p.read_bytes()  # counted as skipped, not read
            members.append((rel, data[:READ], data.count(b"\n")))
    return profile_members(members, told)


def summary(found: dict[str, Any] | None) -> str:
    """One line for `reframe status` and the reports."""
    if not found:
        return ""
    ranked = sorted(found["languages"].items(), key=lambda kv: (-kv[1]["lines"], kv[0]))  # the run folder keeps JSON keys sorted
    langs = ", ".join(f"{lang} {v['files']} files" for lang, v in ranked[:4]) or "no code found"
    has = ", ".join(f"{what} {found['has'][what]['count']}" for what in ("ui", "routes", "jobs", "data")
                    if found["has"].get(what, {}).get("count")) or "no screens, routes, jobs or data found"
    told = f" (told; found {found['found']})" if found.get("told") and found["told"] != found["found"] else ""
    return f"{found['family']}{told}: {langs}; {has}"


# ---- the stack's words in the prompts (L1-03, docs/any-legacy.md section 5.3) -------------------------------------------

MAINFRAME_REACH = ("a paragraph must be reached from the program's entry, and a program from a menu entry, a transaction, an XCTL, "
                   "LINK or CALL, or a job step that runs (not in a job whose job card has TYPRUN=SCAN, and not commented out)")
OTHER_REACH = ("a function or method must be reached from an entry point, and an entry point from a route, a page or form, a menu, "
               "a call, an event or a scheduled job that runs (not commented out, and not left out of the build)")


def of_run(folder: Any) -> dict[str, Any]:
    """The run's stack profile; a run from before release 1.1 is a mainframe run with the mainframe's words."""
    return folder.load(FILE) or {"family": "mainframe", "words": {"languages": "COBOL", **WORDS["mainframe"]}}


def in_words(text: str, stack: dict[str, Any]) -> str:
    """A prompt written for the mainframe, in the stack's words. For the mainframe it is returned exactly as it is."""
    if stack.get("family", "mainframe") == "mainframe":
        return text
    words = stack["words"]
    for mainframe, other in DESIGN_WORDS:
        text = text.replace(mainframe, other)
    return (text.replace("a PERFORM, CALL or copybook", words["follow"])
                .replace("who do not read COBOL", f"who do not read {words['languages']}")
                .replace(MAINFRAME_REACH, OTHER_REACH)
                .replace("from programs of a legacy system", "from the source files of a legacy system"))


DESIGN_WORDS = [
    ("a legacy mainframe application", "a legacy application"),
    ("the domain's 3270 screens (fields and function keys)", "the domain's screens (fields and actions)"),
    ("which screen leads to which, by key, menu option or transfer", "which screen leads to which, by link, form or redirect"),
    ('"screen" (the map name, exactly as listed, such as COSGN0A)', '"screen" (the screen id, exactly as listed)'),
    ("its 3270 screens (each data field with its label, length and attributes, and each function key with where it leads)",
     "its screens (each data field with its label and validation, and each action with where it leads)"),
    ("Do not recreate poor 3270 usability", "Do not recreate poor legacy usability"),
    ('the legacy screens it "replaces" (map names)', 'the legacy screens it "replaces" (their screen ids)'),
    ('every function key (kind "key", such as F3)', 'every action (kind "key", its label exactly as listed)'),
    ("The header fields every legacy screen repeats (transaction, program, date, time, titles)", "The header and navigation every legacy page repeats"),
    ("without the mainframe mechanics (VSAM, CICS, JCL, COMMAREA)", "without the legacy framework's mechanics (sessions, configuration, the old libraries)"),
]
"""The design's prompts (journeys, modern screens, specifications), written for the mainframe, in any other stack's words (L1-05)."""
