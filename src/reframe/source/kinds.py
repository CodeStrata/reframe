"""What each file in a mainframe snapshot is (MP-01), in one table every reader uses.

The extensions are AWS Transform's, from its user guide's list of mainframe source file types (the page on preparing
mainframe source artifacts, read 28 November 2026). AWS Transform classifies a file by its extension, and classes a file
with no extension, or `.txt`, by itself. Reframe does the same: a known extension decides, in any case (`.CBL` is
`.cbl`), and a file with no extension or `.txt` is classed by its content. Another extension the table does not name
(`.md`, `.java`, `.j2`) is not mainframe source; the package check (MP-03) says what such a file looks like.

| Kind           | AWS Transform's name            | Extensions             | Content that shows it, when the extension does not  |
|----------------|---------------------------------|------------------------|-----------------------------------------------------|
| `cobol`        | COBOL                           | .cbl .cob .cobol       | an IDENTIFICATION (or ID) DIVISION                  |
| `copybook`     | Copybooks                       | .cpy                   | COBOL data entries (level numbers) and no division  |
| `bms`          | BMS                             | .bms                   | a DFHMSD macro                                      |
| `jcl`          | JCL                             | .jcl                   | a `//name JOB` statement                            |
| `proc`         | JCL Proc                        | .prc .proc             | a `//name PROC` statement and no JOB                |
| `include`      | JCL Includes                    | .inc                   | –                                                   |
| `csd`          | CICS Definition                 | .csd                   | DEFINE TRANSACTION, PROGRAM, MAPSET or FILE         |
| `assembler`    | Assembler                       | .asm                   | a CSECT, DSECT or START statement                   |
| `macro`        | Macros                          | .mac                   | –                                                   |
| `pli`          | PL/I                            | .pl1 (.pli, Reframe's) | a PROC with OPTIONS(MAIN), or PROC ... END           |
| `pli-copybook` | PL/I copybooks                  | .pl1_copy              | –                                                   |
| `rexx`         | REXX                            | .rex .rexx             | a first comment naming REXX                         |
| `easytrieve`   | Easytrieve                      | .ezt                   | –                                                   |
| `natural`      | Natural                         | .nat                   | –                                                   |
| `dclgen`       | Db2 DCLGEN                      | .dcl                   | EXEC SQL DECLARE ... TABLE                          |
| `ddl`          | Db2 definition                  | .sql .ddl              | CREATE TABLE, INDEX, VIEW or TABLESPACE             |
| `ims-stage1`   | IMS definition (IMS Stage 1)    | .ims                   | APPLCTN or TRANSACT macros                          |
| `dbd`          | DBD                             | .dbd                   | a DBD macro with NAME=                              |
| `psb`          | PSB                             | .psb                   | a PSBGEN macro, or PCB TYPE=                        |
| `mfs`          | MFS                             | .mfs                   | –                                                   |
| `control-card` | Control Cards                   | .ctl                   | –                                                   |
| `ca7`          | CA-7 job reports (LJOB)         | .ca7                   | –                                                   |
| `catalog`      | catalog information (LISTCAT)   | –                      | an IDCAMS listing of LISTCAT                        |

`.pli` is not in AWS Transform's table; Reframe has read it as PL/I since pipeline 3, so it stays. The CICS resource-builder
YAML some codebases keep their CICS definitions in is read by the design's flow (MP-02); it is not a kind here, since
AWS Transform's table does not name it.
"""

from __future__ import annotations

import re
from functools import lru_cache
from pathlib import Path

EXTENSIONS: dict[str, str] = {
    ".cbl": "cobol", ".cob": "cobol", ".cobol": "cobol", ".cpy": "copybook", ".bms": "bms", ".jcl": "jcl", ".prc": "proc",
    ".proc": "proc", ".inc": "include", ".csd": "csd", ".asm": "assembler", ".mac": "macro", ".pl1": "pli", ".pli": "pli",
    ".pl1_copy": "pli-copybook", ".rex": "rexx", ".rexx": "rexx", ".ezt": "easytrieve", ".nat": "natural", ".dcl": "dclgen",
    ".sql": "ddl", ".ddl": "ddl", ".ims": "ims-stage1", ".dbd": "dbd", ".psb": "psb", ".mfs": "mfs", ".ctl": "control-card",
    ".ca7": "ca7",
}
"""Extension -> kind: AWS Transform's table, and `.pli`."""

AWS_NAMES: dict[str, str] = {
    "cobol": "COBOL", "copybook": "Copybook", "bms": "BMS", "jcl": "JCL", "proc": "JCL Proc", "include": "JCL Include",
    "csd": "CICS Definition", "assembler": "Assembler", "macro": "Macro", "pli": "PL/I", "pli-copybook": "PL/I copybook",
    "rexx": "REXX", "easytrieve": "Easytrieve", "natural": "Natural", "dclgen": "Db2 DCLGEN", "ddl": "Db2 definition",
    "ims-stage1": "IMS definition (Stage 1)", "dbd": "IMS DBD", "psb": "IMS PSB", "mfs": "IMS MFS", "control-card": "Control Card",
    "ca7": "CA-7 report", "catalog": "catalog listing (LISTCAT)",
}

AWS_EXTENSIONS = frozenset(EXTENSIONS) - {".pli"}
"""The extensions AWS Transform's table names."""

BY_CONTENT = frozenset({"", ".txt"})
HEAD = 65536  # bytes read to class a file by its content


def _code(line: str) -> str:
    """A fixed-format line's code: columns 8 to 72 when the sequence area is there, with comment lines dropped."""
    if len(line) > 6 and line[6] in "*/" and (line[:6].strip() == "" or line[:6].isdigit()):
        return ""
    return line


def content_kind(text: str) -> str | None:
    """The kind a file's content shows, or None. Read from the first lines that are not comments."""
    upper = text.upper()
    lines = [line for line in upper.splitlines() if line.strip()]
    code = "\n".join(_code(line) for line in lines)
    first = next((line for line in lines if not line.lstrip().startswith(("*", "//*"))), "")
    if "IDCAMS" in upper and "LISTCAT" in upper:
        return "catalog"
    if re.search(r"^//\S*\s+JOB\b", code, re.M):
        return "jcl"
    if re.search(r"^//\S*\s+PROC\b", code, re.M):
        return "proc"
    if re.search(r"\b(IDENTIFICATION|ID)\s+DIVISION\b", code):
        return "cobol"
    if re.search(r"^\S*\s+DFHMSD\b", code, re.M):
        return "bms"
    if re.search(r"^\s*DEFINE\s+(TRANSACTION|PROGRAM|MAPSET|FILE)\s*\(", code, re.M):
        return "csd"
    if re.search(r"^\S*\s+DBD\s+.*\bNAME=", code, re.M):
        return "dbd"
    if re.search(r"^\S*\s+PSBGEN\b", code, re.M) or re.search(r"^\S*\s+PCB\s+TYPE=", code, re.M):
        return "psb"
    if re.search(r"^\S*\s+(APPLCTN|TRANSACT)\b", code, re.M):
        return "ims-stage1"
    if first.lstrip().startswith("/*") and "REXX" in first:
        return "rexx"
    if re.search(r"\bEXEC\s+SQL\s+DECLARE\s+\S+\s+TABLE\b", code):
        return "dclgen"
    if re.search(r"^\s*CREATE\s+(TABLE|INDEX|UNIQUE\s+INDEX|VIEW|TABLESPACE)\b", code, re.M):
        return "ddl"
    if re.search(r"\bPROC\s+OPTIONS\s*\(\s*MAIN\b", code) or (re.search(r":\s*PROC(EDURE)?\b", code) and re.search(r"\bEND\b", code)):
        return "pli"
    if re.search(r"^\S*\s+(CSECT|DSECT|START)\b", code, re.M):
        return "assembler"
    entries = [line for line in code.splitlines() if line.strip()]
    data = sum(1 for line in entries if re.match(r"^.{0,11}\b(0?[1-9]|[1-4][0-9]|66|77|88)\s+[A-Z0-9][A-Z0-9-]*\b", line))
    if entries and data >= max(1, len(entries) // 2) and re.search(r"\b(PIC|PICTURE|REDEFINES|OCCURS|VALUE)\b", code):
        return "copybook"
    return None


def read_head(path: Path) -> bytes:
    with path.open("rb") as handle:
        return handle.read(HEAD)


def classify(name: str, head: bytes) -> str | None:
    """The kind of a file from its name and its first bytes: its extension when the table names it, its content when it
    has no extension or `.txt`, and nothing for another extension or a file that is not text."""
    suffix = Path(name).suffix.lower()
    if suffix not in BY_CONTENT:
        return EXTENSIONS.get(suffix)
    if b"\x00" in head:
        return None
    return content_kind(head.decode("utf-8", errors="replace"))


@lru_cache(maxsize=65536)
def _kind_cached(path: str, size: int, mtime: float) -> str | None:
    p = Path(path)
    if p.suffix.lower() not in BY_CONTENT:
        return EXTENSIONS.get(p.suffix.lower())
    try:
        return classify(p.name, read_head(p))
    except OSError:
        return None


def kind_of(path: Path) -> str | None:
    """The kind of one file: its extension when the table names it, its content when it has no extension or `.txt`."""
    try:
        stat = path.stat()
    except OSError:
        return None
    return _kind_cached(str(path), stat.st_size, stat.st_mtime)


def files(root: Path, *kinds: str) -> list[Path]:
    """Every file under root of one of the kinds, in name order."""
    wanted = set(kinds)
    return sorted(p for p in root.rglob("*") if p.is_file() and kind_of(p) in wanted)


def is_source(path: Path) -> bool:
    """A file Reframe reads as mainframe source: any kind but the system extracts (catalog listings and CA-7 reports)."""
    return kind_of(path) not in (None, "catalog", "ca7")


def copybooks(root: Path) -> list[Path]:
    """Every COBOL copybook, by its extension or its content, and as before the files with no extension in a folder whose
    name starts with `cpy` that show nothing else (CardDemo keeps some copybooks that way)."""
    return sorted(p for p in root.rglob("*") if p.is_file() and (
        kind_of(p) == "copybook" or (p.suffix == "" and kind_of(p) is None and p.parent.name.lower().startswith("cpy"))))
