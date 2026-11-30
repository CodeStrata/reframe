"""The package check (MP-03): what AWS Transform will make of a snapshot, before anything is uploaded.

It reads the snapshot's archive, changes nothing, and writes `package-check.json` in the run folder:

- `kinds`: every file's kind in Reframe's table (reframe.source.kinds), by extension or, with none, by content;
- `unnamed`: files whose extension AWS Transform's table does not name, by extension, and those whose content looks like
  mainframe source all the same (for example JCL kept as a template, `.j2`);
- `disagree`: files whose content is not what their extension says, with what AWS Transform takes them as (IMS DBD and
  PSB macros kept as `.asm` are taken as Assembler);
- `binary`: files that are not text. AWS Transform reads source as text; SMF data belongs in its own folder;
- `encodings`: the encodings of the source files. AWS Transform asks for one encoding across the files it documents;
- `extracts`: the system extracts present: a catalog listing (LISTCAT), CICS definitions (a CSD extract, or IBM's
  resource-builder YAML, which Reframe reads and AWS Transform's table does not name), IMS Stage 1 and CA-7 reports;
- `notes`: the findings in words, shown by `reframe status` and on the reports.
"""

from __future__ import annotations

import zipfile
from collections import Counter
from pathlib import Path, PurePosixPath
from typing import Any

from reframe.source import kinds

FILE = "package-check.json"
SAMPLE = 50  # files listed per finding; the counts are whole
SAME = [{"jcl", "proc", "include"}, {"copybook", "dclgen"}, {"assembler", "macro"}, {"pli", "pli-copybook"}]
EXTRACTS = {"catalog": "catalog listing (LISTCAT)", "cics": "CICS definitions (CSD extract or resource-builder YAML)",
            "ims-stage1": "IMS Stage 1 definitions", "ca7": "CA-7 job reports"}
EBCDIC_TEXT = set(range(0x81, 0x8A)) | set(range(0x91, 0x9A)) | set(range(0xA2, 0xAA)) | set(range(0xC1, 0xCA)) | \
    set(range(0xD1, 0xDA)) | set(range(0xE2, 0xEA)) | set(range(0xF0, 0xFA)) | {0x40, 0x4B, 0x5C, 0x61, 0x6B, 0x7D, 0x7E}


def encoding(head: bytes) -> str:
    """`ascii`, `utf-8`, `ebcdic`, `other` (text in another single-byte encoding) or `binary`."""
    if not head:
        return "ascii"
    if b"\x00" in head:
        return "binary"
    try:
        head.decode("utf-8")
    except UnicodeDecodeError as error:
        if error.start < len(head) - 3:  # not merely a character cut off at the end of what was read
            if sum(b in EBCDIC_TEXT for b in head) / len(head) > 0.8 and sum(0x61 <= b <= 0x7A for b in head) / len(head) < 0.05:
                return "ebcdic"
            controls = sum(b < 0x09 or 0x0E <= b < 0x20 for b in head)
            return "binary" if controls / len(head) > 0.1 else "other"
    return "ascii" if max(head) < 0x80 else "utf-8"


def _same(a: str, b: str) -> bool:
    return a == b or any(a in group and b in group for group in SAME)


def check_archive(archive: Path) -> dict[str, Any]:
    with zipfile.ZipFile(archive) as z:
        members = [(m.filename, z.open(m).read(kinds.HEAD)) for m in z.infolist() if not m.is_dir()]
    return check_members(members)


def check_members(members: list[tuple[str, bytes]]) -> dict[str, Any]:
    """The check of a list of (path in the snapshot, first bytes of the file)."""
    kinds_found: Counter[str] = Counter()
    unnamed: Counter[str] = Counter()
    looks: list[dict[str, str]] = []
    disagree: list[dict[str, str]] = []
    binary: list[str] = []
    encodings: Counter[str] = Counter()
    extracts: dict[str, list[str]] = {key: [] for key in EXTRACTS}
    for name, head in sorted(members):
        suffix = PurePosixPath(name).suffix.lower()
        enc = encoding(head)
        kind = kinds.classify(name, head)
        text = head.decode("utf-8", errors="replace") if enc != "binary" else ""
        shown = kinds.content_kind(text) if text else None
        if enc == "binary":
            binary.append(name)
        if kind:
            kinds_found[kind] += 1
            encodings[enc] += 1
        if suffix not in kinds.BY_CONTENT and suffix not in kinds.AWS_EXTENSIONS:
            unnamed[suffix] += 1
            if shown:
                looks.append({"file": name, "looks_like": kinds.AWS_NAMES[shown]})
        elif suffix in kinds.AWS_EXTENSIONS and kind and shown and not _same(kind, shown):
            disagree.append({"file": name, "extension": kinds.AWS_NAMES[kind], "content": kinds.AWS_NAMES[shown],
                             "aws_takes_it_as": kinds.AWS_NAMES[kind]})
        if kind in ("catalog", "ims-stage1", "ca7"):
            extracts[kind].append(name)
        if kind == "csd" or (suffix in (".yaml", ".yml") and "resourceDefinitions" in text):
            extracts["cics"].append(name)
    found: dict[str, Any] = {
        "files": len(members), "kinds": dict(kinds_found.most_common()),
        "unnamed": {"count": sum(unnamed.values()), "extensions": dict(unnamed.most_common()), "looks_like_source": looks[:SAMPLE],
                    "looks_like_source_count": len(looks)},
        "disagree": disagree[:SAMPLE], "disagree_count": len(disagree),
        "binary": binary[:SAMPLE], "binary_count": len(binary),
        "encodings": dict(encodings.most_common()),
        "extracts": {key: files[:SAMPLE] for key, files in extracts.items()},
    }
    found["notes"] = notes(found)
    return found


def notes(found: dict[str, Any]) -> list[str]:
    said = []
    source = sum(found["kinds"].values())
    said.append(f"{found['files']} files, {source} of them mainframe source by AWS Transform's table of extensions or by their content.")
    u = found["unnamed"]
    if u["count"]:
        top = ", ".join(f"{ext or '(none)'} {n}" for ext, n in list(u["extensions"].items())[:6])
        said.append(f"{u['count']} files have an extension AWS Transform's table does not name ({top}); it may leave them out."
                    + (f" {u['looks_like_source_count']} of them look like mainframe source all the same, for example "
                       f"{u['looks_like_source'][0]['file']} ({u['looks_like_source'][0]['looks_like']})." if u["looks_like_source_count"] else ""))
        for ext, n in u["extensions"].items():
            if ext in kinds.EXTENSIONS:  # Reframe reads it; AWS Transform's table names another extension for the same kind
                kind = kinds.EXTENSIONS[ext]
                named = sorted(e for e, k in kinds.EXTENSIONS.items() if k == kind and e in kinds.AWS_EXTENSIONS)
                said.append(f"{n} {ext} files are {kinds.AWS_NAMES[kind]}: Reframe reads them, but AWS Transform's table names "
                            f"{' and '.join(named)}, so it may leave them out.")
    if found["disagree_count"]:
        first = found["disagree"][0]
        said.append(f"{found['disagree_count']} files hold something other than their extension says, for example {first['file']}: "
                    f"{first['content']}, which AWS Transform takes as {first['aws_takes_it_as']}.")
    if found["binary_count"]:
        said.append(f"{found['binary_count']} files are not text. AWS Transform reads source as text; SMF data goes in its own "
                    "folder, not with the source.")
    text = {k: v for k, v in found["encodings"].items() if k != "binary"}
    families = {"utf-8" if k in ("ascii", "utf-8") else k for k in text}
    if len(families) > 1:
        said.append("The source files are not in one encoding (" + ", ".join(f"{k} {v}" for k, v in text.items())
                    + "). AWS Transform asks for one; otherwise its documentation may have empty sections.")
    present = [EXTRACTS[k] for k, v in found["extracts"].items() if v]
    missing = [EXTRACTS[k] for k, v in found["extracts"].items() if not v]
    if present:
        said.append("System extracts present: " + ", ".join(present) + ".")
    if missing:
        said.append("Not present: " + ", ".join(missing) + ". They come from the running system; the guide says how.")
    return said


def summary(found: dict[str, Any] | None) -> str:
    """One line for `reframe status` and the reports."""
    if not found:
        return ""
    parts = [f"{found['files']} files, {sum(found['kinds'].values())} mainframe source"]
    if found["unnamed"]["count"]:
        parts.append(f"{found['unnamed']['count']} with extensions AWS Transform does not name")
    if found["disagree_count"]:
        parts.append(f"{found['disagree_count']} whose content and extension disagree")
    if found["binary_count"]:
        parts.append(f"{found['binary_count']} not text")
    families = {"utf-8" if k in ("ascii", "utf-8") else k for k in found["encodings"] if k != "binary"}
    parts.append("one encoding" if len(families) <= 1 else "mixed encodings")
    return "; ".join(parts)
