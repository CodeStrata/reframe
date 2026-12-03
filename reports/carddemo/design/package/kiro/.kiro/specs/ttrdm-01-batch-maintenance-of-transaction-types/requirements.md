# Requirements: Batch maintenance of transaction types (TTRDM-C01)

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
