# Batch maintenance of transaction types (TTRDM-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Type Reference Maintenance · Transaction Type Reference Data Maintenance · runs as scheduled job · risk medium

## Introduction

A scheduled job that lets reference data administrators add, re-describe and delete transaction types in bulk from a maintenance file. It reports every line's action and result, and one bad line never stops the run. It must never undo changes already applied or skip later lines because of an earlier failure, and it must always flag a run that had failures (return code 4).

**User story:** As a reference data administrator, I want to add, update and delete transaction types from a batch input file, so that the transaction type table stays current without stopping on individual bad records.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C01-N-01**: The system shall let a reference data administrator add new transaction types, replace the description of existing ones, and delete them in bulk from a maintenance file, reporting each action ('ADDING RECORD', 'UPDATING RECORD', 'DELETING RECORD') and its result ('RECORD INSERTED SUCCESSFULLY', 'RECORD UPDATED SUCCESSFULLY', 'RECORD DELETED SUCCESSFULLY'). (restates TTRDM-REQ-F-001, TTRDM-REQ-F-004, TTRDM-REQ-F-006, TTRDM-REQ-F-007)
- **TTRDM-C01-N-02**: The system shall skip comment lines (action '*') in the maintenance file without changing any data, reporting 'IGNORING COMMENTED LINE'. (restates TTRDM-REQ-F-002)
- **TTRDM-C01-N-03**: The system shall reject any line whose action is not 'A', 'U', 'D' or '*', reporting 'ERROR: TYPE NOT VALID' and changing nothing. (restates TTRDM-REQ-F-003)
- **TTRDM-C01-N-04**: The system shall refuse to update or delete a transaction type that does not exist, reporting 'No records found.' and changing nothing. (restates TTRDM-REQ-F-008)
- **TTRDM-C01-N-05**: The system shall report any database refusal of an add, update or delete as 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' followed by the error code. (restates TTRDM-REQ-F-005, TTRDM-REQ-F-009)
- **TTRDM-C01-N-06**: The system shall keep processing the rest of the maintenance file after a failed line, keep the changes already made, and end a run that had any failure with return code 4. (restates TTRDM-REQ-N-001, TTRDM-REQ-F-003, TTRDM-REQ-F-005, TTRDM-REQ-F-008, TTRDM-REQ-F-009)

## Requirements

### Requirement 1: TTRDM-REQ-F-001 (business rule)

**Business need (TTRDM-C01-N-01):** The system shall let a reference data administrator add new transaction types, replace the description of existing ones, and delete them in bulk from a maintenance file, reporting each action ('ADDING RECORD', 'UPDATING RECORD', 'DELETING RECORD') and its result ('RECORD INSERTED SUCCESSFULLY', 'RECORD UPDATED SUCCESSFULLY', 'RECORD DELETED SUCCESSFULLY').

**As built today:** When an input record's action code (column 1) is 'A', 'U' or 'D', the system shall add a new transaction type, update an existing type's description, or delete a transaction type respectively, showing 'ADDING RECORD', 'UPDATING RECORD' or 'DELETING RECORD' first.

#### Acceptance criteria

1. When an input record's action code (column 1) is 'A', 'U' or 'D', the system shall add a new transaction type, update an existing type's description, or delete a transaction type respectively, showing 'ADDING RECORD', 'UPDATING RECORD' or 'DELETING RECORD' first. (rules TTRDM-BR-001)
2. GIVEN action code: 'D'; type number: '03' WHEN the transaction type maintenance job processes these inputs THEN 'DELETING RECORD' is shown and type '03' is deleted (TTRDM-C01-AC-01; TTRDM-BR-001)

### Requirement 2: TTRDM-REQ-F-002 (business rule)

**Business need (TTRDM-C01-N-02):** The system shall skip comment lines (action '*') in the maintenance file without changing any data, reporting 'IGNORING COMMENTED LINE'.

**As built today:** When an input record's action code is '*', the system shall treat the line as a comment, show 'IGNORING COMMENTED LINE' and make no database change.

#### Acceptance criteria

1. When an input record's action code is '*', the system shall treat the line as a comment, show 'IGNORING COMMENTED LINE' and make no database change. (rules TTRDM-BR-002)
2. GIVEN The maintenance file contains a line whose action code is '*' WHEN The maintenance job processes that line THEN 'IGNORING COMMENTED LINE' is shown, no transaction type is added, changed or deleted, and the job goes on to the next line (TTRDM-C01-AC-05; TTRDM-BR-002)

### Requirement 3: TTRDM-REQ-F-003 (business rule)

**Business need (TTRDM-C01-N-03, TTRDM-C01-N-06):** The system shall reject any line whose action is not 'A', 'U', 'D' or '*', reporting 'ERROR: TYPE NOT VALID' and changing nothing. The system shall keep processing the rest of the maintenance file after a failed line, keep the changes already made, and end a run that had any failure with return code 4.

**As built today:** If an input record's action code is anything other than 'A', 'U', 'D' or '*', then the system shall make no database change, report 'ERROR: TYPE NOT VALID', set the job return code to 4 and continue with the next record.

#### Acceptance criteria

1. If an input record's action code is anything other than 'A', 'U', 'D' or '*', then the system shall make no database change, report 'ERROR: TYPE NOT VALID', set the job return code to 4 and continue with the next record. (rules TTRDM-BR-003)
2. GIVEN action code: blank WHEN the transaction type maintenance job processes these inputs THEN 'ERROR: TYPE NOT VALID' is reported, return code 4, processing continues (TTRDM-C01-AC-02; TTRDM-BR-003)

### Requirement 4: TTRDM-REQ-F-004 (business rule)

**Business need (TTRDM-C01-N-01):** The system shall let a reference data administrator add new transaction types, replace the description of existing ones, and delete them in bulk from a maintenance file, reporting each action ('ADDING RECORD', 'UPDATING RECORD', 'DELETING RECORD') and its result ('RECORD INSERTED SUCCESSFULLY', 'RECORD UPDATED SUCCESSFULLY', 'RECORD DELETED SUCCESSFULLY').

**As built today:** When an add record ('A') is processed, the system shall insert a transaction type with the record's type number and description and show 'RECORD INSERTED SUCCESSFULLY'.

#### Acceptance criteria

1. When an add record ('A') is processed, the system shall insert a transaction type with the record's type number and description and show 'RECORD INSERTED SUCCESSFULLY'. (rules TTRDM-BR-004)
2. GIVEN Type number '99' does not exist and the file holds an add line ('A') for type '99' with description 'TEST TYPE' WHEN The maintenance job processes that line THEN 'ADDING RECORD' is shown, transaction type '99' with description 'TEST TYPE' is stored, and 'RECORD INSERTED SUCCESSFULLY' is shown (TTRDM-C01-AC-06; TTRDM-BR-004)

### Requirement 5: TTRDM-REQ-F-005 (error handling)

**Business need (TTRDM-C01-N-05, TTRDM-C01-N-06):** The system shall report any database refusal of an add, update or delete as 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' followed by the error code. The system shall keep processing the rest of the maintenance file after a failed line, keep the changes already made, and end a run that had any failure with return code 4.

**As built today:** If the database rejects an add (for example the type number already exists), then the system shall report 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' followed by the error code, set the job return code to 4 and continue with the next record.

#### Acceptance criteria

1. If the database rejects an add (for example the type number already exists), then the system shall report 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' followed by the error code, set the job return code to 4 and continue with the next record. (rules TTRDM-BR-005)
2. GIVEN Transaction type '01' already exists and the file holds an add line ('A') for type '01', followed by further lines WHEN The maintenance job processes the add line THEN 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' followed by the database error code is reported, the job return code is set to 4, and the following lines are still processed (TTRDM-C01-AC-07; TTRDM-BR-005)

### Requirement 6: TTRDM-REQ-F-006 (business rule)

**Business need (TTRDM-C01-N-01):** The system shall let a reference data administrator add new transaction types, replace the description of existing ones, and delete them in bulk from a maintenance file, reporting each action ('ADDING RECORD', 'UPDATING RECORD', 'DELETING RECORD') and its result ('RECORD INSERTED SUCCESSFULLY', 'RECORD UPDATED SUCCESSFULLY', 'RECORD DELETED SUCCESSFULLY').

**As built today:** When an update record ('U') names a transaction type that exists, the system shall replace that type's description with the record's description and show 'RECORD UPDATED SUCCESSFULLY'.

#### Acceptance criteria

1. When an update record ('U') names a transaction type that exists, the system shall replace that type's description with the record's description and show 'RECORD UPDATED SUCCESSFULLY'. (rules TTRDM-BR-006)
2. GIVEN Transaction type '01' exists with description 'Purchase' and the file holds an update line ('U') for type '01' with description 'Purchase Return' WHEN The maintenance job processes that line THEN Type '01' now has description 'Purchase Return' and 'RECORD UPDATED SUCCESSFULLY' is shown (TTRDM-C01-AC-08; TTRDM-BR-006)

### Requirement 7: TTRDM-REQ-F-007 (business rule)

**Business need (TTRDM-C01-N-01):** The system shall let a reference data administrator add new transaction types, replace the description of existing ones, and delete them in bulk from a maintenance file, reporting each action ('ADDING RECORD', 'UPDATING RECORD', 'DELETING RECORD') and its result ('RECORD INSERTED SUCCESSFULLY', 'RECORD UPDATED SUCCESSFULLY', 'RECORD DELETED SUCCESSFULLY').

**As built today:** When a delete record ('D') names a transaction type that exists, the system shall remove that type from the transaction type table and show 'RECORD DELETED SUCCESSFULLY'.

#### Acceptance criteria

1. When a delete record ('D') names a transaction type that exists, the system shall remove that type from the transaction type table and show 'RECORD DELETED SUCCESSFULLY'. (rules TTRDM-BR-007)
2. GIVEN action code: 'D'; type number: '03' (exists) WHEN the transaction type maintenance job processes these inputs THEN type '03' is deleted; 'RECORD DELETED SUCCESSFULLY' is shown (TTRDM-C01-AC-03; TTRDM-BR-007)

### Requirement 8: TTRDM-REQ-F-008 (business rule)

**Business need (TTRDM-C01-N-04, TTRDM-C01-N-06):** The system shall refuse to update or delete a transaction type that does not exist, reporting 'No records found.' and changing nothing. The system shall keep processing the rest of the maintenance file after a failed line, keep the changes already made, and end a run that had any failure with return code 4.

**As built today:** If an update or delete record names a transaction type that does not exist, then the system shall change nothing, report 'No records found.', set the job return code to 4 and continue with the next record.

#### Acceptance criteria

1. If an update or delete record names a transaction type that does not exist, then the system shall change nothing, report 'No records found.', set the job return code to 4 and continue with the next record. (rules TTRDM-BR-008)
2. GIVEN action code: 'D'; type number: '98' (not in table) WHEN the transaction type maintenance job processes these inputs THEN 'No records found.' is reported, return code 4 (TTRDM-C01-AC-04; TTRDM-BR-008)

### Requirement 9: TTRDM-REQ-F-009 (error handling)

**Business need (TTRDM-C01-N-05, TTRDM-C01-N-06):** The system shall report any database refusal of an add, update or delete as 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' followed by the error code. The system shall keep processing the rest of the maintenance file after a failed line, keep the changes already made, and end a run that had any failure with return code 4.

**As built today:** If the database reports an error on an update or delete, then the system shall report 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' followed by the error code, set the job return code to 4 and continue with the next record.

#### Acceptance criteria

1. If the database reports an error on an update or delete, then the system shall report 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' followed by the error code, set the job return code to 4 and continue with the next record. (rules TTRDM-BR-009)
2. GIVEN The file holds an update ('U') or delete ('D') line, the database reports an error when it is applied, and more lines follow WHEN The maintenance job processes that line THEN 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' followed by the error code is reported, the job return code is set to 4, and the next line is processed (TTRDM-C01-AC-09; TTRDM-BR-009)

### Requirement 10: TTRDM-REQ-N-001 (error handling)

**Business need (TTRDM-C01-N-06):** The system shall keep processing the rest of the maintenance file after a failed line, keep the changes already made, and end a run that had any failure with return code 4.

**As built today:** If one or more input records fail (invalid action code, type not found, or database error), then the system shall keep processing the remaining records without undoing changes already made, and end the job with return code 4.

#### Acceptance criteria

1. If one or more input records fail (invalid action code, type not found, or database error), then the system shall keep processing the remaining records without undoing changes already made, and end the job with return code 4. (rules TTRDM-BR-010)
2. GIVEN The file holds, in order, a valid add for a new type, a line with action code 'X', and a valid delete of an existing type WHEN The maintenance job runs THEN The new type is added and stays added, the 'X' line changes nothing, the delete is applied, and the job ends with return code 4 (TTRDM-C01-AC-10; TTRDM-BR-010)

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
