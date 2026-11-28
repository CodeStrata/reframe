"""P4-13 spike harness: prepares CardDemo's batch cycle to compile and run under GnuCOBOL in a container.

Writes into <out>/work:
  src/        CardDemo's cbl and cpy with tab characters expanded (width 4); nothing else is changed
  stubs/      stand-ins for what is not COBOL: CEE3ABD (the LE abend service), COBDATFT (CardDemo's assembler date routine,
              translated line for line), RUN04C (passes CBACT04C the JCL PARM as z/OS does: a halfword length, then the text)
  util/       LOADKSDS-<name>: a fixed-length sequential file -> an indexed file (the IDCAMS REPRO of the JCL);
              DUMPKSDS-<name>: an indexed file -> a fixed-length sequential file, to read the results
  data/       the ASCII data files as fixed-length records with no line ends
Usage: python3 -I make.py <carddemo checkout> <out>
"""
import pathlib
import shutil
import sys

repo, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
work = out / "work"
if work.exists():
    shutil.rmtree(work)
for sub in ("src/cbl", "src/cpy", "stubs", "util", "data"):
    (work / sub).mkdir(parents=True)

for kind in ("cbl", "cpy"):
    for f in (repo / "app" / kind).iterdir():
        if f.is_file():
            text = f.read_bytes().decode("latin-1")
            (work / "src" / kind / f.name).write_bytes("\n".join(line.expandtabs(4) for line in text.splitlines()).encode("latin-1") + b"\n")

# name, data file, record length, key length (the JCL's DEFINE CLUSTER: KEYS(n 0) RECORDSIZE(r r))
KSDS = [("ACCT", "acctdata.txt", 300, 11), ("CARD", "carddata.txt", 150, 16), ("XREF", "cardxref.txt", 50, 16), ("CUST", "custdata.txt", 500, 9),
        ("DISC", "discgrp.txt", 50, 16), ("TCAT", "tcatbal.txt", 50, 17), ("TCTG", "trancatg.txt", 60, 6), ("TTYP", "trantype.txt", 60, 2),
        ("TRAN", None, 350, 16)]
ALT = {"XREF": (25, 11)}  # CBACT04C's ALTERNATE RECORD KEY FD-XREF-ACCT-ID (the AIX of the JCL): offset, length
SEQ = [("DALY", "dailytran.txt", 350)]


def fixed(name, size):
    """A data file as fixed-length records: each line padded to the record length, no line ends."""
    lines = (repo / "app/data/ASCII" / name).read_bytes().decode("latin-1").splitlines()
    return b"".join(line.ljust(size)[:size].encode("latin-1") for line in lines if line)


def fields(side, name, size, key):
    if name not in ALT:
        return [f"   05 FILLER PIC X({size - key})."]
    at, n = ALT[name]
    return [f"   05 FILLER PIC X({at - key}).", f"   05 {side}-ALT PIC X({n}).", f"   05 FILLER PIC X({size - at - n})."]


def alt(side, name):
    return [f"        ALTERNATE RECORD KEY IS {side}-ALT"] if name in ALT else []


def cobol(lines):
    long = [x for x in lines if len(x) > 65 and not x.startswith("*")]
    assert not long, long  # fixed format: code ends at column 72
    return "\n".join(("       " + x) if not x.startswith("*") else ("      " + x) for x in lines) + "\n"


for name, data, size, key in KSDS:
    if data:
        (work / "data" / f"{name}.seq").write_bytes(fixed(data, size))
    for verb in ("LOAD", "DUMP"):
        prog = f"{verb}{name}"
        src, dst = ("IN-F", "OUT-F") if verb == "LOAD" else ("IN-F", "OUT-F")
        indexed_in = verb == "DUMP"
        (work / "util" / f"{prog}.cbl").write_text(cobol([
            "IDENTIFICATION DIVISION.", f"PROGRAM-ID. {prog}.", "ENVIRONMENT DIVISION.", "INPUT-OUTPUT SECTION.", "FILE-CONTROL.",
            "    SELECT IN-F ASSIGN TO INFILE",
            *(["        ORGANIZATION IS INDEXED", "        ACCESS MODE IS SEQUENTIAL", "        RECORD KEY IS IN-KEY"] + alt("IN", name)
              if indexed_in else ["        ORGANIZATION IS SEQUENTIAL"]),
            "        FILE STATUS IS IN-ST.",
            "    SELECT OUT-F ASSIGN TO OUTFILE",
            *(["        ORGANIZATION IS SEQUENTIAL"] if indexed_in else
              ["        ORGANIZATION IS INDEXED", "        ACCESS MODE IS SEQUENTIAL", "        RECORD KEY IS OUT-KEY"] + alt("OUT", name)),
            "        FILE STATUS IS OUT-ST.",
            "DATA DIVISION.", "FILE SECTION.",
            "FD IN-F.", "01 IN-R.", f"   05 IN-KEY PIC X({key}).", *fields("IN", name, size, key),
            "FD OUT-F.", "01 OUT-R.", f"   05 OUT-KEY PIC X({key}).", *fields("OUT", name, size, key),
            "WORKING-STORAGE SECTION.", "01 IN-ST PIC XX.", "01 OUT-ST PIC XX.", "01 N PIC 9(7) VALUE 0.",
            "PROCEDURE DIVISION.", "    OPEN INPUT IN-F OUTPUT OUT-F.",
            "    PERFORM UNTIL IN-ST NOT = '00'", "        READ IN-F", "        IF IN-ST = '00'", "            MOVE IN-R TO OUT-R",
            "            WRITE OUT-R", "            IF OUT-ST NOT = '00'", f"              DISPLAY '{prog} WRITE ' OUT-ST", "            END-IF",
            "            ADD 1 TO N", "        END-IF", "    END-PERFORM.",
            f"    DISPLAY '{prog} ' N ' RECORDS, STATUS ' IN-ST.", "    CLOSE IN-F OUT-F.", "    STOP RUN."]))
for name, data, size in SEQ:
    (work / "data" / f"{name}.seq").write_bytes(fixed(data, size))

(work / "stubs" / "CEE3ABD.cbl").write_text(cobol([
    "IDENTIFICATION DIVISION.", "PROGRAM-ID. CEE3ABD.",
    "* Stand-in for the Language Environment abend service: says so and ends the run with return code 16.",
    "DATA DIVISION.", "LINKAGE SECTION.", "01 ABCODE PIC S9(9) BINARY.", "01 TIMING PIC S9(9) BINARY.",
    "PROCEDURE DIVISION USING ABCODE TIMING.", "    DISPLAY 'CEE3ABD: ABEND ' ABCODE.", "    MOVE 16 TO RETURN-CODE.", "    STOP RUN."]))
(work / "stubs" / "COBDATFT.cbl").write_text(cobol([
    "IDENTIFICATION DIVISION.", "PROGRAM-ID. COBDATFT.",
    "* COBDATFT.asm, line for line: type 1 (YYYYMMDD) -> YYYY-MM-DD, type 2 (YYYY-MM-DD) -> YYYYMMDD, else 'INVALID INPUT'.",
    "DATA DIVISION.", "LINKAGE SECTION.", "01 CO-REC.", "   05 CO-INTYPE PIC X.", "   05 CO-INPDT PIC X(20).", "   05 CO-OUTTYPE PIC X.",
    "   05 CO-OUTDT PIC X(20).", "   05 CO-ERMSG PIC X(38).",
    "PROCEDURE DIVISION USING CO-REC.",
    "    EVALUATE TRUE",
    "      WHEN CO-INTYPE = '1' AND CO-INPDT(5:1) NOT = '-'", "           AND CO-OUTTYPE NOT = '2'",
    "        MOVE CO-INPDT(1:4) TO CO-OUTDT(1:4)", "        MOVE '-' TO CO-OUTDT(5:1)", "        MOVE CO-INPDT(5:2) TO CO-OUTDT(6:2)",
    "        MOVE '-' TO CO-OUTDT(8:1)", "        MOVE CO-INPDT(7:2) TO CO-OUTDT(9:2)",
    "      WHEN CO-INTYPE = '2' AND CO-OUTTYPE NOT = '1'",
    "        MOVE CO-INPDT(1:4) TO CO-OUTDT(1:4)", "        MOVE CO-INPDT(6:2) TO CO-OUTDT(5:2)", "        MOVE CO-INPDT(9:2) TO CO-OUTDT(7:2)",
    "      WHEN OTHER", "        MOVE 'INVALID INPUT' TO CO-ERMSG(1:13)", "    END-EVALUATE.",
    "    MOVE 0 TO RETURN-CODE.", "    GOBACK."]))
(work / "stubs" / "RUN04C.cbl").write_text(cobol([
    "IDENTIFICATION DIVISION.", "PROGRAM-ID. RUN04C.",
    "* Runs CBACT04C with the PARM of INTCALC.jcl ('2022071800'), passed as z/OS passes a PARM: a halfword length, then the text.",
    "DATA DIVISION.", "WORKING-STORAGE SECTION.", "01 PARMS.", "   05 PARM-LENGTH PIC S9(4) COMP VALUE 10.", "   05 PARM-TEXT PIC X(10) VALUE '2022071800'.",
    "PROCEDURE DIVISION.", "    CALL 'CBACT04C' USING PARMS.", "    STOP RUN."]))
# the DATEPARM data set TRANREPT reads: its start and end dates, as the JCL's sort step gives them
(work / "data" / "DATEPARM.seq").write_bytes(b"2022-01-01 2022-07-06".ljust(80))
print("prepared", sum(1 for _ in work.rglob("*") if _.is_file()), "files")
