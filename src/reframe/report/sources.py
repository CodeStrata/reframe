"""Where a review page's citations point: the source file at the run's commit, and each program's own file.

A rule's evidence (`app/cbl/CBACT01C.cbl:253-260`) and a program's name are the way a reviewer checks a rule against
the code, so the pages show them on every requirement and rule and, when the run read a Git URL on a public code host
(GitHub or GitLab), link each one to the file at the pinned commit with its lines marked. A run from a folder or a ZIP,
or from any other host, has no link: its pages keep the quoted lines. The link is built from the host and the
repository's path alone, so a token in the URL the run was given never reaches a page.
"""

from __future__ import annotations

import re
import zipfile
from pathlib import PurePosixPath
from typing import Any

from reframe.core.runfolder import RunFolder

HOSTS = {"github.com": "github", "gitlab.com": "gitlab"}
REPO = re.compile(r"^(?:https?://(?:[^@/]*@)?|ssh://(?:[^@/]*@)?|git@)(?P<host>[\w.-]+)(?::\d+)?[:/](?P<path>[\w.-]+(?:/[\w.-]+)+)/?$")
# A program's own file comes before a copybook, map or control card of the same name.
RANK = {".cbl": 0, ".cob": 0, ".cobol": 0, ".pli": 0, ".pl1": 0, ".asm": 0, ".jcl": 1, ".proc": 1, ".prc": 1, ".rexx": 1,
        ".bms": 2, ".cpy": 3, ".copy": 3}


def browse(snapshot: dict[str, Any]) -> dict[str, str] | None:
    """The base address of the source at its commit, and how the host marks lines; None when there is no public link."""
    commit = str(snapshot.get("commit") or "")
    if snapshot.get("form") != "git-url" or not re.fullmatch(r"[0-9a-f]{40}", commit):
        return None
    m = REPO.match(str(snapshot.get("source") or "").strip())
    style = HOSTS.get(m["host"].lower()) if m else None
    if not m or not style:
        return None
    middle = "/-/blob/" if style == "gitlab" else "/blob/"
    path = m["path"].removesuffix(".git")
    return {"url": f"https://{m['host'].lower()}/{path}{middle}{commit}/", "style": style}


def program_files(folder: RunFolder, snapshot: dict[str, Any], programs: set[str]) -> dict[str, str]:
    """For each program the page names, the path of its own file in the snapshot, when exactly one file is the best match."""
    archive = folder.path(str(snapshot.get("archive") or "source/archive.zip"))
    wanted = {p.upper() for p in programs if p}
    if not wanted or not archive.is_file():
        return {}
    best: dict[str, list[tuple[int, str]]] = {}
    try:
        names = zipfile.ZipFile(archive).namelist()
    except zipfile.BadZipFile:
        return {}
    for name in names:
        path = PurePosixPath(name)
        if name.endswith("/") or path.stem.upper() not in wanted:
            continue
        best.setdefault(path.stem.upper(), []).append((RANK.get(path.suffix.lower(), 4), name))
    found = {}
    for program, options in best.items():
        options.sort()
        if len(options) == 1 or options[0][0] < options[1][0]:  # two files of the same rank: no guess
            found[program] = options[0][1]
    return found


def linked(folder: RunFolder, snapshot: dict[str, Any], data: dict[str, Any]) -> dict[str, Any]:
    """A review page's data with its `source` given `browse` and `programs` (each program the page names → its file)."""
    named = {str(r.get("program") or "") for r in data.get("rules") or []}
    named |= {str(o.get("program") or "") for r in data.get("rules") or [] for o in r.get("originals") or []}
    named |= {str(p) for q in data.get("requirements") or [] for p in q.get("programs") or []}
    data["source"].update(browse=browse(snapshot), programs=program_files(folder, snapshot, named))
    return data
