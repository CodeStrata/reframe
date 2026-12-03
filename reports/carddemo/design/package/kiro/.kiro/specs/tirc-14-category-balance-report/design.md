# Design: Category balance report (TIRC-C14)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

A scheduled job prints, for finance users, every account's balance for each transaction type and category. Lines are ordered by account, then type, then category. Each run replaces the previous report, and the report must never be left partly written: it is kept only when the run succeeds.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TIRC-BR-146 | Produce sorted category balance report | design note | THE Category Balance Report job SHALL first delete any existing category balance report (AWS.M2.CARDDEMO.TCATBALF.REPT), then unload the transaction category balance file into a new generation of the 50-byte backup (AWS.M2.CARDDEMO.TCATBALF.BKUP). | medium | app/jcl/PRTCATBL.jcl:19-63, app/proc/REPROC.prc:21-28, app/cpy/CVTRA01Y.cpy:4-10 |
| TIRC-BR-147 | Produce sorted category balance report | formatting | THE Category Balance Report job SHALL sort the backup records in ascending order of account id, then transaction type code, then transaction category code. | medium | app/jcl/PRTCATBL.jcl:19-63, app/proc/REPROC.prc:21-28, app/cpy/CVTRA01Y.cpy:4-10 |
| TIRC-BR-148 | Produce sorted category balance report | formatting | THE Category Balance Report job SHALL print each balance as one line: account id, type code and category code separated by single spaces, a space, the balance edited as nine digits, a decimal point and two decimals (TTTTTTTTT.TT, no sign), then nine spaces; the report is catalogued on success and deleted on failure. | medium | app/jcl/PRTCATBL.jcl:19-63, app/proc/REPROC.prc:21-28, app/cpy/CVTRA01Y.cpy:4-10 |

### Worked examples

- TIRC-BR-146: existing TCATBALF.REPT = present from yesterday → The old report is deleted and a new TCATBALF.BKUP(+1) generation is written from the VSAM balance file.
- TIRC-BR-147: records = account 00000000002 type 01 cat 0001; account 00000000001 type 02 cat 0005; account 00000000001 type 01 cat 0003 → Report order: 00000000001/01/0003, 00000000001/02/0005, 00000000002/01/0001.

## Decision tables

None.

## Design notes

- TIRC-BR-146: Before reporting, the job removes the previous category balance report. It then takes a point-in-time snapshot of all category balance records and keeps it as a new version beside the earlier snapshots. The report is built from that snapshot, not from the live balances.

## Open questions

- SME-269: The category balance report is documented as filtering by a parameter date and sorting by card number. In practice it applies no filter and sorts by account, transaction type and category. Which behavior should the new report have? (Business reporting owner) On TIRC-BR-148.
- SME-270: On the category balance report, how should negative balances be shown, and should leading zeros be suppressed on small balances? (Business reporting owner) On TIRC-BR-148.
- DEF-130: Is this intended? The edit mask TTTTTTTTT.TT has no sign, so a negative category balance prints as positive. The OUTREC line also adds up to 41 bytes (11+1+2+1+4+1+12+9), but the report file is defined as 40 bytes, so depending on the sort options the last byte is cut off or the step fails. The step comment speaks of filtering by a parm date and sorting by card number, which the step does not do. (Subject-matter expert) On TIRC-BR-148.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (6 in all).