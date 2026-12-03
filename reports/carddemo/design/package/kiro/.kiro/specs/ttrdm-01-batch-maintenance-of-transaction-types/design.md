# Design: Batch maintenance of transaction types (TTRDM-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

A scheduled job that lets reference data administrators add, re-describe and delete transaction types in bulk from a maintenance file. It reports every line's action and result, and one bad line never stops the run. It must never undo changes already applied or skip later lines because of an earlier failure, and it must always flag a run that had failures (return code 4).

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### TRANSACTION_TYPE

Table of COBTUPDT. Source: `app/app-transaction-type-db2/ddl/TRNTYPE.ddl`.

Table `TRANSACTION_TYPE`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TR_TYPE | primary | CHAR(2) NOT NULL | text, 2 characters |  |  |  |
| TR_DESCRIPTION |  | VARCHAR(50) NOT NULL | text, 50 characters |  |  |  |

Host variables: copybook DCLTRTYP, declared as the table is.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.


## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-001 | Route request by maintenance action | business rule | WHEN an input record's action code (column 1) is 'A', 'U' or 'D', THE transaction type maintenance job SHALL add a new transaction type, update an existing type's description, or delete a transaction type respectively, showing 'ADDING RECORD', 'UPDATING RECORD' or 'DELETING RECORD' first. | high | app/app-transaction-type-db2/cbl/COBTUPDT.cbl:109-130, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:230-233, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:91-99 |
| TTRDM-BR-002 | Reject unrecognised request type | business rule | WHEN an input record's action code is '*', THE transaction type maintenance job SHALL treat the line as a comment, show 'IGNORING COMMENTED LINE' and make no database change. | high | app/app-transaction-type-db2/cbl/COBTUPDT.cbl:109-130, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:230-233, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:91-99 |
| TTRDM-BR-003 | Reject unrecognised request type | business rule | WHEN an input record's action code is anything other than 'A', 'U', 'D' or '*', THE transaction type maintenance job SHALL make no database change, report 'ERROR: TYPE NOT VALID', set the job return code to 4 and continue with the next record (the routine named 9999-ABEND does not stop the job). | high | app/app-transaction-type-db2/cbl/COBTUPDT.cbl:109-130, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:230-233, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:91-99 |
| TTRDM-BR-004 | Add new transaction type | business rule | WHEN an add record ('A') is processed, THE transaction type maintenance job SHALL insert a transaction type with the record's type number and description and show 'RECORD INSERTED SUCCESSFULLY'. | high | app/app-transaction-type-db2/cbl/COBTUPDT.cbl:132-164, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:230-233 |
| TTRDM-BR-005 | Add new transaction type | error handling | WHEN the database rejects an add (for example the type number already exists), THE transaction type maintenance job SHALL report 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' followed by the error code, set the job return code to 4 and continue with the next record. | high | app/app-transaction-type-db2/cbl/COBTUPDT.cbl:132-164, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:230-233 |
| TTRDM-BR-006 | Update transaction type description | business rule | WHEN an update record ('U') names a transaction type that exists, THE transaction type maintenance job SHALL replace that type's description with the record's description and show 'RECORD UPDATED SUCCESSFULLY'. | high | app/app-transaction-type-db2/cbl/COBTUPDT.cbl:166-226, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:230-233 |
| TTRDM-BR-007 | Delete transaction type | business rule | WHEN a delete record ('D') names a transaction type that exists, THE transaction type maintenance job SHALL remove that type from the transaction type table and show 'RECORD DELETED SUCCESSFULLY'. | high | app/app-transaction-type-db2/cbl/COBTUPDT.cbl:166-226, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:230-233 |
| TTRDM-BR-008 | Update transaction type description | business rule | WHEN an update or delete record names a transaction type that does not exist, THE transaction type maintenance job SHALL change nothing, report 'No records found.', set the job return code to 4 and continue with the next record. | high | app/app-transaction-type-db2/cbl/COBTUPDT.cbl:166-226, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:230-233 |
| TTRDM-BR-009 | Update transaction type description | error handling | WHEN the database reports an error on an update or delete, THE transaction type maintenance job SHALL report 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' followed by the error code, set the job return code to 4 and continue with the next record. | high | app/app-transaction-type-db2/cbl/COBTUPDT.cbl:166-226, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:230-233 |
| TTRDM-BR-010 | Errors flag the run but do not halt or roll back the batch | error handling | WHEN one or more input records fail (invalid action code, type not found, or database error), THE transaction type maintenance job SHALL keep processing the remaining records without undoing changes already made, and end with return code 4. | medium | app/app-transaction-type-db2/cbl/COBTUPDT.cbl:82-99, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:230-233 |

### Worked examples

- TTRDM-BR-001: action code = 'D'; type number = '03' → 'DELETING RECORD' is shown and type '03' is deleted
- TTRDM-BR-003: action code = blank → 'ERROR: TYPE NOT VALID' is reported, return code 4, processing continues
- TTRDM-BR-007: action code = 'D'; type number = '03' (exists) → type '03' is deleted; 'RECORD DELETED SUCCESSFULLY' is shown
- TTRDM-BR-008: action code = 'D'; type number = '98' (not in table) → 'No records found.' is reported, return code 4

## Decision tables

#### Batch record outcome by action code

| Action code | Transaction type exists | Database result | Change made, message shown and job return code | Rule |
|---|---|---|---|---|
| 'A' | - | accepted | Insert type; 'RECORD INSERTED SUCCESSFULLY' | TTRDM-BR-004 |
| 'A' | - | rejected (e.g. type number already exists) | 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' + code; return code 4; continue | TTRDM-BR-005 |
| 'U' | yes | accepted | Replace description; 'RECORD UPDATED SUCCESSFULLY' | TTRDM-BR-006 |
| 'D' | yes | accepted | Remove type; 'RECORD DELETED SUCCESSFULLY' | TTRDM-BR-007 |
| 'U' or 'D' | no | - | No change; 'No records found.'; return code 4; continue | TTRDM-BR-008 |
| 'U' or 'D' | - | error | 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' + code; return code 4; continue | TTRDM-BR-009 |
| '*' | - | - | Comment; 'IGNORING COMMENTED LINE'; no change | TTRDM-BR-002 |
| any other | - | - | No change; 'ERROR: TYPE NOT VALID'; return code 4; continue | TTRDM-BR-003 |


## Design notes

None.

## Open questions

- SME-090: In the transaction type maintenance batch, the input can contain comment records (record type '*'). Should they be skipped, logged, or processed in some other way? (Business analyst) On TTRDM-BR-001, TTRDM-BR-003, TTRDM-BR-009, TTRDM-BR-005.
- SME-091: After a transaction type is added, updated or deleted, what confirmation should be produced, and when should the change be committed (after each record or at the end of the run)? (Business analyst) On TTRDM-BR-001, TTRDM-BR-003, TTRDM-BR-009, TTRDM-BR-005.
- SME-092: If the transaction type maintenance run ends abnormally, should the changes it already applied in that run be rolled back or kept? How should the run be restarted? (Batch operations) On TTRDM-BR-001, TTRDM-BR-003, TTRDM-BR-009, TTRDM-BR-005.
- SME-093: If the transaction type maintenance run ends abnormally, what completion status should it report to the batch scheduler? (Batch operations) On TTRDM-BR-001, TTRDM-BR-003, TTRDM-BR-009, TTRDM-BR-005.
- SME-094: When one maintenance record fails (invalid code, not found or database error), should the whole run stop and undo its earlier changes? Or is the current behaviour intended: carry on with the remaining records, keep the changes already made and end with return code 4? (Batch operations) On TTRDM-BR-010.
- DEF-033: Is this intended? The error message area (WS-RETURN-MSG) is never cleared before STRING, so a shorter message following a longer one keeps the tail of the earlier text in the report (e.g. 'No records found.TRANSACTION_TYPE table. SQLCODE: -803'). The routine called 9999-ABEND does not abend, so a bad record never stops the run. (Subject-matter expert) On TTRDM-BR-001, TTRDM-BR-003.
- DEF-034: Is this intended? The routine named 9999-ABEND does not stop the run or roll back, so after a database error the job keeps applying later records; the message area is not cleared between errors, so a later 'No records found.' can carry leftover text from an earlier SQLCODE message. (Subject-matter expert) On TTRDM-BR-008, TTRDM-BR-009.
- DEF-067: Is this intended? The type number is not checked to be numeric before the insert even though the job documentation says columns 2-3 are a numeric value, and a positive (warning) SQLCODE produces no message at all. (Subject-matter expert) On TTRDM-BR-005.
- DEF-185: Is this intended? If the input file fails to open, the job only shows 'OPEN FILE NOT OK' and goes on to read the unopened file instead of stopping cleanly. (Subject-matter expert) On TTRDM-BR-010.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (10 in all).