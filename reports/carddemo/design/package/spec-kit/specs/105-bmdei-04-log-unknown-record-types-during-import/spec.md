# Feature specification: Log unknown record types during import

**Feature:** BMDEI-C04 · Branch Migration Data Export and Import · System Configuration Migration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (BMDEI-C04)

As a branch migration operator, I want export records with an unrecognised type logged to an error file, so that I can see which records were not imported.

During import, every migration record whose type is not customer, account, cross-reference, transaction or card is logged to the import error log and counted, so that operators can see which records were not brought across. A failure to write the error log entry is reported, but it does not stop the import.

**Acceptance scenarios:**

1. **Given** EXPORT-REC-TYPE: 'Z'; EXPORT-SEQUENCE-NUM: 0000042, **when** the Unknown Record Error Logging processes these inputs, **then** No customer, account, xref, transaction or card record is written; an entry with the current timestamp, 'Z', 0000042 and 'Unknown record type encountered' is written to ERROUT and the unknown-record and error counters go up by 1 (BMDEI-C04-AC-01)
2. **Given** EXPORT-REC-TYPE: 'C', **when** the Unknown Record Error Logging processes these inputs, **then** The record is imported as a customer record; nothing is written to the error file (BMDEI-C04-AC-02)
3. **Given** EXPORT-REC-TYPE: 'Q'; ERROR-OUTPUT write status: not OK, **when** the Unknown Record Error Logging processes these inputs, **then** 'ERROR: Writing error record, Status: ' is displayed and the import carries on with the next record (BMDEI-C04-AC-03)
4. **Given** record type: 'X', **when** the branch-migration import processes these inputs, **then** The record is written as a card cross-reference record to the cross-reference import file (XREFOUT). (BMDEI-C04-AC-04)
5. **Given** record type: 'D', **when** the branch-migration import processes these inputs, **then** The record is written as a card record to the card output file (CARDOUT). (BMDEI-C04-AC-05)
6. **Given** record type: 'D', **when** the customer data import job processes these inputs, **then** Total read goes up by 1 and Cards Imported goes up by 1 (BMDEI-C04-AC-06)
7. **Given** record type: 'Q', **when** the customer data import job processes these inputs, **then** Total read, Unknown Record Types and Errors Written each go up by 1 (BMDEI-C04-AC-07)
8. **Given** A migration record of unknown type is read and writing its entry to the error file fails with a non-zero status, **when** The import logs the unknown record, **then** It prints 'ERROR: Writing error record, Status: ' with that status, adds 1 to error records written and goes on to read the next migration record without abending (BMDEI-C04-AC-08)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **BMDEI-C04-N-01**: The system shall log each migration record of unrecognised type (not 'C', 'A', 'X', 'T' or 'D') with the current timestamp, the record type, its sequence number and the message 'Unknown record type encountered'. (restates BMDEI-REQ-F-032)
- **BMDEI-C04-N-02**: The system shall count each migration record of unrecognised type in the unknown record type total. (restates BMDEI-REQ-F-033)
- **BMDEI-C04-N-03**: The system shall report 'ERROR: Writing error record, Status: ' with the status and carry on importing when an error log entry cannot be written, still counting it as an error written. (restates BMDEI-REQ-F-034)

## Requirements

### Functional requirements

- **BMDEI-REQ-F-032** (error handling): The system shall log each migration record of unrecognised type (not 'C', 'A', 'X', 'T' or 'D') with the current timestamp, the record type, its sequence number and the message 'Unknown record type encountered'. *As built today:* When an export record's type is not 'C', 'A', 'X', 'T' or 'D', the system shall write an error entry to the error output file (ERROR-OUTPUT) containing the current timestamp, the record type, the record sequence number and the message 'Unknown record type encountered'. Rules: BMDEI-BR-037, BMDEI-BR-026.
- **BMDEI-REQ-F-033** (side effect): The system shall count each migration record of unrecognised type in the unknown record type total. *As built today:* The system shall add one to the unknown record type count for each export record read whose type is not 'C', 'A', 'X', 'T' or 'D'. Rules: BMDEI-BR-025.
- **BMDEI-REQ-F-034** (error handling): The system shall report 'ERROR: Writing error record, Status: ' with the status and carry on importing when an error log entry cannot be written, still counting it as an error written. *As built today:* If writing a record to the error file fails, then the system shall print 'ERROR: Writing error record, Status: ' with the status and carry on importing, still counting the record as an error written. Rules: BMDEI-BR-038.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| BMDEI-BR-037 | Log unknown record type to error file | error handling | WHEN an export record's type is not `'C'`, `'A'`, `'X'`, `'T'` or `'D'`, THE Unknown Record Error Logging SHALL write an error entry to the error output file (`ERROR-OUTPUT`) containing the current timestamp, the record type, the record sequence number and the message `'Unknown record type encountered'` | medium | app/cbl/CBIMPORT.cbl:284,425,429-432,434,437,439, app/jcl/CBIMPORT.jcl:284,425,429-432,434,437,439, app/cbl/CBIMPORT.cbl:425-446 |
| BMDEI-BR-026 | Route export record by record type | design note | WHEN an export record is read, THE branch-migration import SHALL route it by its record type: 'C' to customer import, 'A' to account import, 'X' to card cross-reference import, 'T' to transaction import and 'D' to card import; any other code is handled as an unknown record. | high | app/cbl/CBIMPORT.cbl:248-285, app/cbl/CBIMPORT.cbl:288-320, app/cbl/CBIMPORT.cbl:341-349, app/cbl/CBIMPORT.cbl:352-422 |
| BMDEI-BR-025 | Import run statistics and timestamp | side effect | THE customer data import job SHALL count each export record it reads (the end-of-file read is not counted) and add one to the count for the record's type: 'C' customer, 'A' account, 'X' cross-reference, 'T' transaction, 'D' card, any other type unknown. | medium | app/cbl/CBIMPORT.cbl:176-193, app/cbl/CBIMPORT.cbl:248-285, app/cbl/CBIMPORT.cbl:320, app/cbl/CBIMPORT.cbl:349 |
| BMDEI-BR-038 | Any file open, read or target-write failure aborts the whole import | error handling | WHEN writing a record to the error file fails, THE customer data import job SHALL print 'ERROR: Writing error record, Status: ' with the status and carry on importing, still counting the record as an error written. | medium | app/cbl/CBIMPORT.cbl:196-245, app/cbl/CBIMPORT.cbl:259-267, app/cbl/CBIMPORT.cbl:312-318, app/cbl/CBIMPORT.cbl:341-347 |

### Key entities

- CVACT01Y (file record)
- CVACT02Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- CVEXPORT (file record)
- CVTRA05Y (file record)

### Needs clarification

- SME-020: The import writes card records to a card output file, but no card import file is among the files the run creates and keeps. Where should imported card data be kept for the target system? (Migration data team) On BMDEI-BR-037, BMDEI-BR-026.
- SME-021: The import's error file, which records unknown record types, is not among the files deleted when the run fails. Should error entries be kept after a failed import run? (Migration data team) On BMDEI-BR-037, BMDEI-BR-026.
- SME-022: The import logs records of an unknown type and carries on. Should the import stop once the number of unknown records passes a threshold? (Business analyst) On BMDEI-BR-037, BMDEI-BR-026.
- SME-024: How important is the rule that sends each imported record to its target file by its record-type code? Is it core to the system's purpose, or a rule that is costly if wrong and needs a specific check? (Branch migration business owner) On BMDEI-BR-026.
- SME-025: If the import fails partway, should a rerun start again from the beginning (recreating the target files), or does operations expect to restart from a checkpoint? (Batch operations) On BMDEI-BR-038.
- DEF-092: Is this intended? The import job has no CARDOUT DD, but the program opens the card output file at start and abends if that fails. Unless the runtime allocates the file dynamically, every run abends before any record is imported. (Subject-matter expert) On BMDEI-BR-026.
- DEF-172: Is this intended? The error-record counter goes up even when writing the error record fails, so 'Errors Written' can report records that were never written. Separately, the job card has no CARDOUT DD for the card output file, so opening it fails and the job abends before any totals are printed, unless the runtime allocates the file dynamically. (Subject-matter expert) On BMDEI-BR-025.
- DEF-188: Is this intended? The job card defines no CARDOUT DD for the card output file. Opening that file will normally fail, so every run abends during file opening before any record is imported, unless the runtime allocates the file dynamically. Also, a failed write to the error file is not fatal and is still counted. (Subject-matter expert) On BMDEI-BR-038.

### Decision table gaps

None.
