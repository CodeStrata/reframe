# Requirements: Log unknown record types during import (BMDEI-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

System Configuration Migration · Branch Migration Data Export and Import · runs as scheduled job · risk high

## Introduction

During import, every migration record whose type is not customer, account, cross-reference, transaction or card is logged to the import error log and counted, so that operators can see which records were not brought across. A failure to write the error log entry is reported, but it does not stop the import.

**User story:** As a branch migration operator, I want export records with an unrecognised type logged to an error file, so that I can see which records were not imported.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **BMDEI-C04-N-01**: The system shall log each migration record of unrecognised type (not 'C', 'A', 'X', 'T' or 'D') with the current timestamp, the record type, its sequence number and the message 'Unknown record type encountered'. (restates BMDEI-REQ-F-032)
- **BMDEI-C04-N-02**: The system shall count each migration record of unrecognised type in the unknown record type total. (restates BMDEI-REQ-F-033)
- **BMDEI-C04-N-03**: The system shall report 'ERROR: Writing error record, Status: ' with the status and carry on importing when an error log entry cannot be written, still counting it as an error written. (restates BMDEI-REQ-F-034)

## Requirements

### Requirement 1: BMDEI-REQ-F-032 (error handling)

**Business need (BMDEI-C04-N-01):** The system shall log each migration record of unrecognised type (not 'C', 'A', 'X', 'T' or 'D') with the current timestamp, the record type, its sequence number and the message 'Unknown record type encountered'.

**As built today:** When an export record's type is not 'C', 'A', 'X', 'T' or 'D', the system shall write an error entry to the error output file (ERROR-OUTPUT) containing the current timestamp, the record type, the record sequence number and the message 'Unknown record type encountered'.

#### Acceptance criteria

1. When an export record's type is not 'C', 'A', 'X', 'T' or 'D', the system shall write an error entry to the error output file (ERROR-OUTPUT) containing the current timestamp, the record type, the record sequence number and the message 'Unknown record type encountered'. (rules BMDEI-BR-037, BMDEI-BR-026)
2. GIVEN EXPORT-REC-TYPE: 'Z'; EXPORT-SEQUENCE-NUM: 0000042 WHEN the Unknown Record Error Logging processes these inputs THEN No customer, account, xref, transaction or card record is written; an entry with the current timestamp, 'Z', 0000042 and 'Unknown record type encountered' is written to ERROUT and the unknown-record and error counters go up by 1 (BMDEI-C04-AC-01; BMDEI-BR-037)
3. GIVEN EXPORT-REC-TYPE: 'C' WHEN the Unknown Record Error Logging processes these inputs THEN The record is imported as a customer record; nothing is written to the error file (BMDEI-C04-AC-02; BMDEI-BR-037)
4. GIVEN EXPORT-REC-TYPE: 'Q'; ERROR-OUTPUT write status: not OK WHEN the Unknown Record Error Logging processes these inputs THEN 'ERROR: Writing error record, Status: ' is displayed and the import carries on with the next record (BMDEI-C04-AC-03; BMDEI-BR-037)
5. GIVEN record type: 'X' WHEN the branch-migration import processes these inputs THEN The record is written as a card cross-reference record to the cross-reference import file (XREFOUT). (BMDEI-C04-AC-04; BMDEI-BR-026)
6. GIVEN record type: 'D' WHEN the branch-migration import processes these inputs THEN The record is written as a card record to the card output file (CARDOUT). (BMDEI-C04-AC-05; BMDEI-BR-026)

### Requirement 2: BMDEI-REQ-F-033 (side effect)

**Business need (BMDEI-C04-N-02):** The system shall count each migration record of unrecognised type in the unknown record type total.

**As built today:** The system shall add one to the unknown record type count for each export record read whose type is not 'C', 'A', 'X', 'T' or 'D'.

#### Acceptance criteria

1. The system shall add one to the unknown record type count for each export record read whose type is not 'C', 'A', 'X', 'T' or 'D'. (rules BMDEI-BR-025)
2. GIVEN record type: 'D' WHEN the customer data import job processes these inputs THEN Total read goes up by 1 and Cards Imported goes up by 1 (BMDEI-C04-AC-06; BMDEI-BR-025)
3. GIVEN record type: 'Q' WHEN the customer data import job processes these inputs THEN Total read, Unknown Record Types and Errors Written each go up by 1 (BMDEI-C04-AC-07; BMDEI-BR-025)

### Requirement 3: BMDEI-REQ-F-034 (error handling)

**Business need (BMDEI-C04-N-03):** The system shall report 'ERROR: Writing error record, Status: ' with the status and carry on importing when an error log entry cannot be written, still counting it as an error written.

**As built today:** If writing a record to the error file fails, then the system shall print 'ERROR: Writing error record, Status: ' with the status and carry on importing, still counting the record as an error written.

#### Acceptance criteria

1. If writing a record to the error file fails, then the system shall print 'ERROR: Writing error record, Status: ' with the status and carry on importing, still counting the record as an error written. (rules BMDEI-BR-038)
2. GIVEN A migration record of unknown type is read and writing its entry to the error file fails with a non-zero status WHEN The import logs the unknown record THEN It prints 'ERROR: Writing error record, Status: ' with that status, adds 1 to error records written and goes on to read the next migration record without abending (BMDEI-C04-AC-08; BMDEI-BR-038)
