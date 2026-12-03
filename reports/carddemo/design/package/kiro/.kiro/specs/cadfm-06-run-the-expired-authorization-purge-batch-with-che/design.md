# Design: Run the expired authorization purge batch with checkpoints (CADFM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Runs the expired-authorization purge as a scheduled job that walks every account's pending authorizations and records its progress at regular checkpoints. It serves the operations team, who must be able to monitor and safely restart it; a read or checkpoint failure must stop the job with return code 16 rather than leave it half-done unnoticed.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### CIPAUSMY

File record of CBPAUP0C. Source: `app/app-authorization-ims-db2-mq/cpy/CIPAUSMY.cpy`.

Record `PA-ACCT-ID`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-ACCT-ID |  | S9(11) COMP-3 | signed integer, 11 digits (packed decimal) |  |  |  |

Record `PA-CUST-ID`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |

Record `PA-AUTH-STATUS`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-AUTH-STATUS |  | X(01) | text, 1 character |  |  |  |

Record `PA-ACCOUNT-STATUS`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-ACCOUNT-STATUS |  | X(02) | text, 2 characters |  |  | occurs 5 |

Record `PA-CREDIT-LIMIT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-CREDIT-LIMIT |  | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) |  |  |  |

Record `PA-CASH-LIMIT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-CASH-LIMIT |  | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) |  |  |  |

Record `PA-CREDIT-BALANCE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-CREDIT-BALANCE |  | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) |  |  |  |

Record `PA-CASH-BALANCE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-CASH-BALANCE |  | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) |  |  |  |

Record `PA-APPROVED-AUTH-CNT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-APPROVED-AUTH-CNT |  | S9(04) COMP | signed integer, 4 digits (binary) |  |  |  |

Record `PA-DECLINED-AUTH-CNT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-DECLINED-AUTH-CNT |  | S9(04) COMP | signed integer, 4 digits (binary) |  |  |  |

Record `PA-APPROVED-AUTH-AMT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-APPROVED-AUTH-AMT |  | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) |  |  |  |

Record `PA-DECLINED-AUTH-AMT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-DECLINED-AUTH-AMT |  | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) |  |  |  |

Record `FILLER`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| FILLER |  | X(34) | text, 34 characters |  |  |  |

- CIPAUDTY (working storage of CBPAUP0C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CADFM-BR-033 | Purge expired authorizations in batch | design note | THE Expired Authorization Purge job (CBPAUP0J) SHALL run the purge program CBPAUP0C as an IMS batch message processing region with the authorization database view PSBPAUTB (parameter 'BMP,CBPAUP0C,PSBPAUTB'). | medium | app/app-authorization-ims-db2-mq/jcl/CBPAUP0J.jcl:21-37, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-108, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:189-209, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:282-284 |
| CADFM-BR-034 | Purge expired authorizations in batch | business rule | THE Expired Authorization Purge job SHALL pass the run control '00,00001,00001,Y', meaning expiry after 00 days, a checkpoint every 1 summary record, a checkpoint message every 1 checkpoint, and debug output on. | medium | app/app-authorization-ims-db2-mq/jcl/CBPAUP0J.jcl:21-37, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-108, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:189-209, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:282-284 |
| CADFM-BR-035 | Drive summary and detail purge cycle | design note | THE Pending Authorization Purge SHALL read each account's authorization summary in turn until the database ends, evaluate every authorization detail under that summary for expiry, then consider the summary for deletion and a checkpoint before moving to the next summary. | medium | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:136-167, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:216-271, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:377-383 |
| CADFM-BR-036 | Drive summary and detail purge cycle | error handling | WHEN reading a summary or detail returns a status other than normal, end of database or (for details) not found, THE Pending Authorization Purge SHALL display 'AUTH SUMMARY READ FAILED :' or 'AUTH DETAIL READ FAILED :' with the status and end the run with return code 16. | medium | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:136-167, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:216-271, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:377-383 |
| CADFM-BR-037 | Purge batch checkpoint and restart policy | design note | WHEN the checkpoint frequency or checkpoint display frequency on the control card is blank, zero or low-values, THE Pending Authorization Purge SHALL use 5 and 10 respectively. | medium | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:75-77, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-105, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:160-169, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:201-206 |
| CADFM-BR-038 | Purge batch checkpoint and restart policy | design note | WHEN the number of summaries processed since the last checkpoint is greater than the checkpoint frequency (P-CHKP-FREQ), THE Pending Authorization Purge SHALL take an IMS checkpoint with ID 'RMAD0000' and reset that count, and SHALL always take a final checkpoint at the end of the run. | medium | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:75-77, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-105, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:160-169, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:201-206 |
| CADFM-BR-039 | Purge batch checkpoint and restart policy | side effect | WHEN the number of successful checkpoints reaches the display frequency, THE Pending Authorization Purge SHALL display 'CHKP SUCCESS: AUTH COUNT - ' with the summaries read and the current account ID and restart that count; WHEN a checkpoint fails it SHALL display 'CHKP FAILED: DIBSTAT - ' and end with return code 16. | medium | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:75-77, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-105, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:160-169, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:201-206 |

### Worked examples

- CADFM-BR-033: scheduled job = CBPAUP0J → Step STEP01 starts CBPAUP0C under IMS as a BMP using PSBPAUTB
- CADFM-BR-034: run control = '00,00001,00001,Y'; authorization age = 0 days (today) → The authorization qualifies for deletion because its age is at least the 00-day expiry
- CADFM-BR-035: Summaries in database = 2; Details under first summary = 3 → All 3 details of the first summary are evaluated before the second summary is read.
- CADFM-BR-037: Checkpoint frequency = blank; Display frequency = blank → Checkpoint frequency 5 and display frequency 10 are used.
- CADFM-BR-039: Checkpoint status = non-blank → 'CHKP FAILED: DIBSTAT - ' is shown and the job ends with return code 16.

## Decision tables

None.

## Design notes

- CADFM-BR-033: A scheduled batch job in the new platform's job scheduler that runs the purge with read and delete access to the pending authorization store only.
- CADFM-BR-035: Iterate account summaries in key order and, for each, its authorization details; decide on the summary only after all its details are assessed, then consider a checkpoint before the next account.
- CADFM-BR-037: Job parameters for checkpoint frequency and progress-display frequency, defaulting to 5 and 10 when missing, blank or zero.
- CADFM-BR-038: Commit the purge's deletions and persist a restart position (last account processed) whenever more accounts than the checkpoint frequency have been processed since the last commit, and once at the end, so a rerun resumes from that position.

## Open questions

- SME-026: The authorization purge run receives a control record '00,00001,00001,Y'. What does each value mean? For example, does one of them set the number of days before an authorization expires, how often the run checkpoints, or a debug switch? (Authorization business analyst) On CADFM-BR-034, CADFM-BR-036.
- SME-027: When should the purge delete an account's authorization summary: only when no approved and no declined authorizations remain, or as soon as no approved ones remain, as the code does today? If a summary is deleted, should authorizations under it that have not expired be deleted with it? (Authorization business owner) On CADFM-BR-034, CADFM-BR-036.
- SME-028: The purge works out an authorization's age by subtracting dates held as year plus day of year, which gives the wrong number of days when the dates fall in different years. Should the new system count real calendar days, or keep the old arithmetic? (Authorization business owner) On CADFM-BR-034, CADFM-BR-036.
- SME-029: When the purge removes expired authorizations but keeps the account summary, should the summary be saved with its approved and declined totals reduced? Today the reduced totals are never written back. (Card operations data owner) On CADFM-BR-034, CADFM-BR-036.
- SME-030: What checkpoint and restart behaviour does the authorization purge need? How often should it checkpoint, must checkpoint IDs be unique, are deletions made before an abnormal end kept or undone, and can the run safely be started again? (Batch operations) On CADFM-BR-034, CADFM-BR-036, CADFM-BR-039.
- SME-031: Please confirm that the purge should go through each authorization summary in turn, check every authorization under it for expiry, and then move to the next summary, stopping if an error occurs. (Authorization business analyst) On CADFM-BR-034, CADFM-BR-036.
- DEF-136: Is this intended? The job passes an expiry of 00 days, so every authorization dated today or earlier is purged; when the value is not numeric the program defaults to 5 days. (Subject-matter expert) On CADFM-BR-034.
- DEF-138: Confirm this is deliberate: The loop also tests an error flag (ERR-FLG-ON) that nothing ever sets; failures leave through 9999-ABEND instead. (Subject-matter expert) On CADFM-BR-036.
- DEF-193: Is this intended? The frequencies are text fields (PIC X(05)) compared with 8-digit numeric counters, so the comparison is made as text: with the default '5' a mid-run checkpoint is never taken, and with the job's '00001' one is taken only after about 1000 summaries; the same applies to the display frequency. (Subject-matter expert) On CADFM-BR-039.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (12 in all).