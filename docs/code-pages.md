# Reframe specification: the code behind the review

A requirement or a rule is only as good as the code it comes from. The reviews cite the lines each rule rests on (#568). An
expert who checks a rule needs more than those lines: the whole program, where the rule sits in it, what else the program
does that no rule explains, and what the program connects to. These pages give them that, inside the report, built from
the snapshot with no model.

## 1. A page for every source file (RV-01)

`outputs/code/<path>.html`, one for each source file of the snapshot: every kind of AWS Transform's table of mainframe
sources (MP-01), the code around it a rule can cite (Java, JavaScript, HTML, templates and the like), and any other file a
rule cites. Data files, documents, binaries and files over 2 MB get no page.

Each page shows:

- **the file in full**, with line numbers; `#L12` or `#L12-L30` in the address marks those lines and scrolls to them;
- **an outline**: a COBOL program's divisions, sections and paragraphs, a job's steps with the program each runs, a
  mapset's maps, a copybook's records;
- **each COPY and EXEC SQL INCLUDE** linked to the copybook's own page;
- **the rules that cite it**, marked on the lines they cite and listed beside the code in source order, each with its
  decision, the requirements it backs, its lines, and a link back to its place in the review. The rules are the review's
  most reconciled set: the reconciliation's, with their evidence, when there is one; otherwise Claude's, each with the
  lines it cites. AWS Transform's rules name a program and give no lines, so a run without a reconciliation lists them
  on that program's page, apart;
- **what no rule explains**: for a COBOL program, how many of its PROCEDURE DIVISION's lines of code (without comments
  and blank lines) a rule cites, and a button that tints the ones none does;
- the commit, and a link to the file on GitHub or GitLab when the run read a Git URL there.

`outputs/code/index.html` lists every file with its kind, length, rules and that coverage, to filter and sort (least
cited first finds the programs whose logic the review has not covered).

**From the reviews.** Every program name and every citation on the three reviews opens the file's page at its lines, and
each review's bar links the list. The pages are written again whenever a review is.

**Publishing.** The pages copy the whole source. `reframe publish` leaves them out unless asked with `--with-source`, and
without them the reviews' citations link to the code host, if any. On GitHub Pages the confirmation says the site holds
the source. CardDemo is Apache-2.0 and its notice is in the copy, so its published reports include them; Bank-of-Z's
publish only numbers (the owner's decision), and a client's code is never published unless someone asks for it.

## 2. What each program connects to (RV-02)

Each page also says what the file connects to, read from the source with no model (`report/connects.py`). Every link
cites the line that shows it, and its other end opens that file's page.

| Link | From → to | Read from |
|---|---|---|
| starts | transaction → program | the CSD's DEFINE TRANSACTION or CICS resource-builder YAML (the design's flow reader); IMS's CREATE TRAN, or APPLCTN and TRANSACT (MP-09's reader) |
| runs | job → program | a step's `EXEC PGM=`, or `RUN PROGRAM(...)` under the Db2 TSO batch program; programs outside the snapshot (utilities) are left out |
| XCTL, LINK, returns to | program → program | EXEC CICS XCTL and LINK, and RETURN TRANSID to the transaction's program, the name resolved as the flow resolves it (a literal, a VALUE, MOVEs into it) |
| CALL | program → program | a COBOL CALL of a literal or of a variable resolved the same way; a routine outside the snapshot is named without a page |
| sends map | program → mapset | EXEC CICS SEND MAP and RECEIVE MAP, by their MAPSET |
| reads, writes, updates, deletes | program → file | EXEC CICS file commands' FILE or DATASET, a CICS file with its dataset from the CSD's DEFINE FILE; a batch `SELECT ... ASSIGN TO` and its OPEN mode, a DD name with its datasets from the DD statements of the job steps that run the program |
| uses | program → Db2 table | a host-variable copybook that declares the table, or SQL naming it (MP-10), citing the first SQL line that names it |
| copies | program → copybook | COPY and EXEC SQL INCLUDE |
| calls | web page → program | the page's calls through z/OS Connect (MP-09) |

The page shows them two ways:

- **a graph one step out each way**: who comes in (transactions, jobs, web pages, programs that transfer or call here) on
  the left, what the file uses (programs, mapsets, files, tables) on the right, at most twelve a side; copybooks are
  listed but not drawn, except on a copybook's own page;
- **lists grouped by kind** (Started by, Comes from, Calls, Screens, Files, Db2 tables, Copybooks, and for a job,
  copybook, mapset, table or CSD, who uses it), each with its datasets and the lines that show it.

A link found more than once is listed once, with every line. Each reader stands alone: one that fails on an unusual
codebase is named on the page and in the run's events, and the others still give their links. On CardDemo the readers
find 543 links in 2 seconds; on Bank-of-Z, 405, 7 of them IMS transactions, with every reader running.
