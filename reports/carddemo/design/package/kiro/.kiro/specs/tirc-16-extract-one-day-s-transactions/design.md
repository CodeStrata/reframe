# Design: Extract one day's transactions (TIRC-C16)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

For downstream processing, a scheduled job takes from the latest transaction backup the transactions processed on one day (the job fixes that day as 2022-06-02) and orders them by card number. It must select exactly that day's transactions, and it must never hand on a partly written daily file.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TIRC-BR-151 | Extract one day's transactions sorted by card | business rule | WHEN the daily transaction extract runs, THE extract job SHALL take from the latest transaction backup generation (AWS.M2.CARDDEMO.TRANSACT.BKUP) only the transactions whose processing date (first 10 characters of the processing timestamp) equals the fixed date '2022-06-02', and write them sorted by card number ascending. | medium | samples/jcl/SORTTEST.jcl:19-35, app/cpy/CVTRA05Y.cpy:5-17 |
| TIRC-BR-152 | Extract one day's transactions sorted by card | design note | THE extract job SHALL write the selected transactions to a new generation of the daily transaction file (AWS.M2.CARDDEMO.TRANSACT.DALY) with the same record format as the backup, cataloguing it when the step ends normally and deleting it if the step fails. | medium | samples/jcl/SORTTEST.jcl:19-35, app/cpy/CVTRA05Y.cpy:5-17 |

### Worked examples

- TIRC-BR-151: Processing timestamp = 2022-06-02-10.15.00.000000; Card number = 4111111111111111 → The transaction is included in the daily file, placed in card number order.
- TIRC-BR-151: Processing timestamp = 2022-06-03-09.00.00.000000 → The transaction is left out of the daily file.
- TIRC-BR-152: Sort step outcome = completes normally → A new generation of AWS.M2.CARDDEMO.TRANSACT.DALY is catalogued.
- TIRC-BR-152: Sort step outcome = abends → The new daily file generation is deleted.

## Decision tables

None.

## Design notes

- TIRC-BR-152: The extract writes a new version of the daily transaction file in the same record structure as the transaction backup, so downstream steps can read it without conversion. That version is published all at once when the step succeeds and discarded when it fails.

## Open questions

- SME-276: The daily transaction extract uses a run date fixed at 2022-06-02. Should the new extract take the run date as a runtime parameter, or from the business calendar? (Batch operations team) On TIRC-BR-152.
- SME-277: In the daily transaction extract, which is sorted by card number, must transactions with the same card number stay in their original input order? (Business analyst, transaction reporting) On TIRC-BR-152.
- DEF-134: Confirm this is deliberate: The selection date is hard-coded as '2022-06-02' (named PARM-DATE but not a parameter), so the job always extracts the same day regardless of when it runs. (Subject-matter expert) On TIRC-BR-152.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (4 in all).