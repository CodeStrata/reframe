# Spike P4-13: real legacy outputs under GnuCOBOL

Story P4-13 (#423), 28 November 2026. The question ([pipeline-4.md, section 4 D12](../pipeline-4.md)): can real outputs be captured from the legacy programs without a mainframe? The batch programs are compiled and run under GnuCOBOL, with the files they read built from the copybooks and the data. Which of CardDemo's batch programs compile and run, what do they need, and can their outputs replace the rules' expected outputs in the golden datasets (D10)? CICS screens are out of reach this way.

The harness is in [p4-13/](p4-13/). It is not product code, and the run's outputs are not committed.

## Answer

**Yes, for the batch programs that run, and the real outputs found a rule the reconciliation got wrong.**

- 10 of CardDemo's 12 batch programs compile under GnuCOBOL 3.1.2, and 8 run to a normal end on CardDemo's own data, in the order its JCL runs the nightly cycle. CBSTM03A, with its subprogram CBSTM03B, compiles but crashes; CBEXPORT and CBIMPORT do not compile as written.
- The reconciled rules for posting (CBTRN02C) and interest (CBACT04C), carried out as their text says, agree with the real programs:
  - every one of the 300 reject decisions;
  - every account and category balance after posting;
  - every one of the 50 interest amounts.
- The exceptions are the findings:
  1. **The interest rule never says how to round.** The program truncates to the cent, like a COMPUTE without ROUNDED. Rounded half up, only 22 of the 50 amounts match. An expected output written from the rule's words ("balance times rate divided by 1200") could be wrong by a cent in more than half the cases.
  2. **A recommended rule is wrong.** "WHEN the end of the category balance file is reached, THE interest batch SHALL post the last account's accumulated interest to that account before closing its files" has medium confidence. The real run shows the opposite: the last account's interest transaction is written, but its balance and cycle totals are never updated. The loop ends before its end-of-file branch can run. The rule's possible defect (an empty file abends) is wrong for the same reason. This is a real CardDemo defect: plain COBOL control flow, the same on z/OS.

So real outputs can replace the rules' expected outputs for batch programs that compile and run. More than that, they check the rules: a case whose real output differs from the rule's expected output is a rule to send back to the reconciliation, with the run as evidence.

## Setup

- **The compiler.** GnuCOBOL 3.1.2, Debian bookworm's `gnucobol3` package, in a container built from [p4-13/Dockerfile](p4-13/Dockerfile). Homebrew could not install it on this Mac (Intel, macOS 26): it builds from source, and its `autoreconf` step fails for GnuCOBOL and for GMP alike. The indexed-file handler is Berkeley DB.
- **Compile options:**
  - `-std=ibm -fixed`;
  - `-fsign=EBCDIC`, because CardDemo's ASCII data keeps the mainframe's trailing overpunch signs (`{` for +0, `G` for +7);
  - the copybooks on the include path.
- **The source,** with tab characters expanded (width 4) and nothing else changed. Some copybooks, `CUSTREC.CPY` among them, carry tabs that push the PICTURE clauses past column 72.
- **What is not COBOL,** replaced:
  - `CEE3ABD`, Language Environment's abend service: a stand-in that says so and ends with return code 16;
  - `COBDATFT`, CardDemo's assembler date routine: translated line for line (84 lines of assembler, about 20 of COBOL);
  - CBACT04C's `PARM='2022071800'` from INTCALC.jcl: a driver passes it as z/OS does, a halfword length and then the text;
  - DFSORT in TRANREPT.jcl: [p4-13/sort.py](p4-13/sort.py), by card number, with the JCL's processed-date window.
- **The VSAM files:**
  - each KSDS is built from CardDemo's `app/data/ASCII` files, with the keys and record sizes of the JCL's `DEFINE CLUSTER`;
  - the cross-reference file is built with its alternate key on the account ID (the AIX CBACT04C opens);
  - the results are read back with an unloader.

  [p4-13/make.py](p4-13/make.py) writes the loaders.
- **The cycle,** in [p4-13/run.sh](p4-13/run.sh):
  1. the four read programs;
  2. POSTTRAN (CBTRN02C);
  3. CBTRN01C;
  4. INTCALC (CBACT04C);
  5. TRANREPT (the sort, then CBTRN03C);
  6. CREASTMT (CBSTM03A).

## Program by program

| Program | Job | Compiles | Runs | What it needed |
|---|---|---|---|---|
| CBACT01C | READACCT | Yes | Yes, return code 0 | The COBDATFT stand-in |
| CBACT02C, CBACT03C, CBCUS01C | READCARD, READXREF, READCUST | Yes | Yes, return code 0 | Nothing |
| CBTRN01C | none (no JCL runs it) | Yes | Yes, return code 0 | The posted transaction file: it opens it for input (file status 35 before POSTTRAN) |
| CBTRN02C | POSTTRAN | Yes | Yes, return code 4: 300 read, 262 posted, 38 rejected (the program's code for "some rejected") | Nothing |
| CBACT04C | INTCALC | As a module | Yes, return code 0: 50 interest transactions | A driver for `PROCEDURE DIVISION USING` the JCL PARM |
| CBTRN03C | TRANREPT | Yes | Yes, return code 0: the daily report | The sort. With the JCL's fixed 2022 window it reports nothing, because CBTRN02C stamps transactions with the run's own date, as it would on z/OS today; run with that day as the window |
| CBSTM03A, CBSTM03B | CREASTMT | Yes (CBSTM03B as a module) | **No:** SIGSEGV | It walks z/OS control blocks (PSA, then TCB, then TIOT) through pointers to list the job's DD names. No Linux process has them |
| CBEXPORT, CBIMPORT | CBEXPORT, CBIMPORT | **No** | – | A fault in the source: the `RECORD KEY` names `EXPORT-SEQUENCE-NUM`, a field of WORKING-STORAGE (`COPY CVEXPORT`), not of the file's record. Not changed, since the spike runs the source as it is |

## The rules against the real outputs

[p4-13/check.py](p4-13/check.py) carries out the reconciled rules of the published CardDemo review ([reports/carddemo/reconciled](../../reports/carddemo/reconciled/index.html); 43 rules for CBTRN02C and CBACT04C, read by [p4-13/rules.py](p4-13/rules.py)) on the same input data, in Python and independently of the COBOL, and compares:

| Check | Agreement |
|---|---|
| CBTRN02C's reject reason for each daily transaction (100 card unknown, 101 account unknown, 102 over the limit, 103 expired, in the rules' order; "a projection equal to the limit passes"; "both over the limit and expired: only 103") | 300 of 300 (38 rejected, all 102) |
| Each account's balance and cycle credit and debit after posting | 50 of 50 |
| Each category balance after posting, created where none existed | 100 of 100 |
| CBACT04C's interest amount for each category balance, the group's rate or else DEFAULT's, "balance times rate divided by 1200" | 50 of 50 truncated to the cent; 22 of 50 rounded half up |
| Each account after interest: the balance plus its interest, and the cycle totals reset | 49 of 50: the last account is not updated (finding 2) |
| CBTRN02C's return code, "4 when the reject count is greater than 0" | Yes |

## What it means for the golden datasets (D10)

- **For batch programs that compile and run,** a case's expected output can come from the real program. That needs:
  - its input files built from the case's values with the copybooks' layouts;
  - the program run in the container;
  - its output files read back the same way.

  It is exact for money, dates and codes, which is what golden datasets compare.
- **Where the real output and the rule disagree,** the rule is the suspect, not the run. Finding 2 is that case. A case like it should be sent back to the reconciliation as evidence for the rule's unit, not kept as an expected output.
- **Rounding** must be stated. A golden dataset of money values needs the program's precision, which here is truncation. The rules' text needs to say it.
- **Out of reach this way:**
  - CICS screens;
  - programs that read z/OS control blocks (CBSTM03A);
  - source that does not compile as written (CBEXPORT, CBIMPORT);
  - anything that needs DB2, IMS or MQ, which CardDemo keeps in optional modules not tried here.

## What it took

About two hours, no cloud and no cost: the container, the harness, the run and the check. The container is Debian's official image with Debian's own package; nothing was installed on the Mac.

## Proposed follow-ups

- **A story:** in the design's golden datasets, an optional "legacy run" that does what this spike did for every batch case. Each case is marked as confirmed, or as different with both outputs. A difference becomes an SME question on the rule's unit in the next reconciliation round.
- **For the owner:** finding 2 is a defect in CardDemo itself. The reconciled rule should be corrected in the next round, and the rounding added to the interest rule.
