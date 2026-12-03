# Feature specification: Abort the import on any file failure

**Feature:** BMDEI-C05 · Branch Migration Data Export and Import · System Configuration Migration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (BMDEI-C05)

As a branch migration operator, I want the import to stop when a file cannot be opened, read or written, so that a failed import is clearly flagged rather than silently incomplete.

Stops the branch migration import when the migration file or any target store cannot be opened, the migration file cannot be read, or a customer, account, cross-reference, transaction or card cannot be written. The failure is reported with its status, so that a failed import is never mistaken for a complete one. Inside the import nothing already written is rolled back, and when the job ends abnormally all the new import stores are discarded.

**Acceptance scenarios:**

1. **Given** export read status: '10', **when** the customer data import job processes these inputs, **then** There is no error and the import moves on to its finishing steps (BMDEI-C05-AC-01)
2. **Given** job step: abends on a write error, **when** the card data import job processes these inputs, **then** None of the import or error files is kept. (BMDEI-C05-AC-02)
3. **Given** The transaction output file cannot be opened and returns a non-zero file status, **when** The import job opens its files, **then** It prints 'ERROR: Cannot open' naming the transaction output file, followed by 'Status: ' and the file status, then prints 'CBIMPORT: ABENDING PROGRAM' and abends, and no migration records are imported (BMDEI-C05-AC-03)
4. **Given** The migration (export) file does not exist, **when** The import job opens its files, **then** It prints 'ERROR: Cannot open' naming the export file, followed by 'Status: ' and the file status, then prints 'CBIMPORT: ABENDING PROGRAM' and abends (BMDEI-C05-AC-04)
5. **Given** An account record ('A') is processed and writing it to the account import file returns a status other than '00', **when** The import writes the account, **then** It displays 'ERROR: Writing account record, Status: ' with that status and the run abends without processing further migration records (BMDEI-C05-AC-05)
6. **Given** Customers Imported is 4 and writing the next customer record ('C') returns a status other than '00', **when** The import writes the customer, **then** It displays 'ERROR: Writing customer record, Status: ' with that status, Customers Imported stays at 4 and the run abends (BMDEI-C05-AC-06)
7. **Given** Writing a card record ('D') returns a status other than '00', **when** The import writes the card, **then** It displays 'ERROR: Writing card record, Status: ' with that status, Cards Imported is not increased and the run abends (BMDEI-C05-AC-07)
8. **Given** Three customer records have already been written and writing the following transaction record returns a status other than '00', **when** The import abends on the failed write, **then** The import program does not remove the three customer records already written (BMDEI-C05-AC-08)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **BMDEI-C05-N-01**: The system shall stop the import, reporting 'ERROR: Cannot open <file>, Status: ' with the status and then 'CBIMPORT: ABENDING PROGRAM', if the migration file or any target store or the error log cannot be opened. (restates BMDEI-REQ-F-035)
- **BMDEI-C05-N-02**: The system shall stop the import, reporting 'ERROR: Reading EXPORT-INPUT, Status: ' with the status and then 'CBIMPORT: ABENDING PROGRAM', if reading the migration file fails for any reason other than reaching its end. (restates BMDEI-REQ-F-036)
- **BMDEI-C05-N-03**: The system shall stop the import, reporting 'ERROR: Writing account record, Status: ' with the status, if an account cannot be written. (restates BMDEI-REQ-F-037)
- **BMDEI-C05-N-04**: The system shall stop the import, reporting 'ERROR: Writing customer record, Status: ' (or xref, transaction, card record) with the status and without counting the record, if a customer, cross-reference, transaction or card cannot be written. (restates BMDEI-REQ-F-038)
- **BMDEI-C05-N-05**: The system shall not undo, inside the import, the records already written when a later write fails. (restates BMDEI-REQ-F-039)
- **BMDEI-C05-N-06**: The system shall discard all the new import stores when the import job ends abnormally, so that no partial import is kept. (restates BMDEI-REQ-F-040)

## Requirements

### Functional requirements

- **BMDEI-REQ-F-035** (error handling): The system shall stop the import, reporting 'ERROR: Cannot open <file>, Status: ' with the status and then 'CBIMPORT: ABENDING PROGRAM', if the migration file or any target store or the error log cannot be opened. *As built today:* If the export file or any of the customer, account, cross-reference, transaction, card or error output files cannot be opened, then the system shall print 'ERROR: Cannot open <file>, Status: ' with the file status, print 'CBIMPORT: ABENDING PROGRAM' and abend (CEE3ABD). Rules: BMDEI-BR-039.
- **BMDEI-REQ-F-036** (error handling): The system shall stop the import, reporting 'ERROR: Reading EXPORT-INPUT, Status: ' with the status and then 'CBIMPORT: ABENDING PROGRAM', if reading the migration file fails for any reason other than reaching its end. *As built today:* If reading the export file returns a status other than '00' (record read) or '10' (end of file), then the system shall print 'ERROR: Reading EXPORT-INPUT, Status: ' with the status, print 'CBIMPORT: ABENDING PROGRAM' and abend. Rules: BMDEI-BR-040, BMDEI-BR-041.
- **BMDEI-REQ-F-037** (error handling): The system shall stop the import, reporting 'ERROR: Writing account record, Status: ' with the status, if an account cannot be written. *As built today:* If writing an account record returns a status other than '00', then the system shall display 'ERROR: Writing account record, Status: ' with the status and abend the run. Rules: BMDEI-BR-042, BMDEI-BR-043.
- **BMDEI-REQ-F-038** (error handling): The system shall stop the import, reporting 'ERROR: Writing customer record, Status: ' (or xref, transaction, card record) with the status and without counting the record, if a customer, cross-reference, transaction or card cannot be written. *As built today:* If writing a customer, cross-reference, transaction or card record returns a status other than '00', then the system shall display 'ERROR: Writing customer record, Status: ' (or xref, transaction, card record) with the status and abend the run without counting the record. Rules: BMDEI-BR-044, BMDEI-BR-043.
- **BMDEI-REQ-F-039** (error handling): The system shall not undo, inside the import, the records already written when a later write fails. *As built today:* If a target record write fails, then the system shall leave the records already written in place within the import program. Rules: BMDEI-BR-043.
- **BMDEI-REQ-F-040** (error handling): The system shall discard all the new import stores when the import job ends abnormally, so that no partial import is kept. *As built today:* When the import step abends, the system shall delete the five new import files. Rules: BMDEI-BR-022.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| BMDEI-BR-039 | Any file open, read or target-write failure aborts the whole import | error handling | WHEN the export file or any of the customer, account, cross-reference, transaction, card or error output files cannot be opened, THE customer data import job SHALL print 'ERROR: Cannot open <file>, Status: ' with the file status, print 'CBIMPORT: ABENDING PROGRAM' and abend (CEE3ABD). | medium | app/cbl/CBIMPORT.cbl:196-245, app/cbl/CBIMPORT.cbl:259-267, app/cbl/CBIMPORT.cbl:312-318, app/cbl/CBIMPORT.cbl:341-347 |
| BMDEI-BR-040 | Any file open, read or target-write failure aborts the whole import | error handling | WHEN reading the export file returns a status other than '00' (record read) or '10' (end of file), THE customer data import job SHALL print 'ERROR: Reading EXPORT-INPUT, Status: ' with the status, print 'CBIMPORT: ABENDING PROGRAM' and abend. | medium | app/cbl/CBIMPORT.cbl:196-245, app/cbl/CBIMPORT.cbl:259-267, app/cbl/CBIMPORT.cbl:312-318, app/cbl/CBIMPORT.cbl:341-347 |
| BMDEI-BR-041 | Route export records by record type | error handling | WHEN reading the export file returns a status other than '00' or '10', THE branch-migration import SHALL display 'ERROR: Reading EXPORT-INPUT, Status: ' with the status and abend the run. | high | app/cbl/CBIMPORT.cbl:248-285, app/cbl/CBIMPORT.cbl:288-320, app/cbl/CBIMPORT.cbl:341-349, app/cbl/CBIMPORT.cbl:352-422 |
| BMDEI-BR-042 | Build and write imported account record | error handling | WHEN writing an account record fails (status not '00'), THE branch-migration import SHALL display 'ERROR: Writing account record, Status: ' with the status and abend the run. | high | app/cbl/CBIMPORT.cbl:323-349, app/cbl/CBIMPORT.cbl:288-422, app/cbl/CBIMPORT.cbl:449-452 |
| BMDEI-BR-043 | Any file open, read or target-write failure aborts the whole import | error handling | WHEN writing a customer, account, cross-reference, transaction or card record returns a status other than '00', THE customer data import job SHALL print the error (for example 'ERROR: Writing account record, Status: ') with the status and abend; records already written are not removed. | medium | app/cbl/CBIMPORT.cbl:196-245, app/cbl/CBIMPORT.cbl:259-267, app/cbl/CBIMPORT.cbl:312-318, app/cbl/CBIMPORT.cbl:341-347 |
| BMDEI-BR-044 | Import customer record to customer file | error handling | WHEN writing a customer, cross-reference, transaction or card record fails (status not '00'), THE branch-migration import SHALL display 'ERROR: Writing customer record, Status: ' (or xref, transaction, card record) with the status and abend the run without counting the record. | high | app/cbl/CBIMPORT.cbl:248-285, app/cbl/CBIMPORT.cbl:288-320, app/cbl/CBIMPORT.cbl:341-349, app/cbl/CBIMPORT.cbl:352-422 |
| BMDEI-BR-022 | Create the normalized import files | error handling | WHEN the import step ends normally, THE card data import job SHALL keep and catalogue all five new files; WHEN the step abends, it SHALL delete them. | medium | app/jcl/CBIMPORT.jcl:33-60 |

### Key entities

- CVACT01Y (file record)
- CVACT02Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- CVEXPORT (file record)
- CVTRA05Y (file record)

### Needs clarification

- SME-020: The import writes card records to a card output file, but no card import file is among the files the run creates and keeps. Where should imported card data be kept for the target system? (Migration data team) On BMDEI-BR-022, BMDEI-BR-042, BMDEI-BR-041, BMDEI-BR-044.
- SME-021: The import's error file, which records unknown record types, is not among the files deleted when the run fails. Should error entries be kept after a failed import run? (Migration data team) On BMDEI-BR-022, BMDEI-BR-042, BMDEI-BR-041, BMDEI-BR-044.
- SME-022: The import logs records of an unknown type and carries on. Should the import stop once the number of unknown records passes a threshold? (Business analyst) On BMDEI-BR-022, BMDEI-BR-042, BMDEI-BR-041, BMDEI-BR-044.
- SME-025: If the import fails partway, should a rerun start again from the beginning (recreating the target files), or does operations expect to restart from a checkpoint? (Batch operations) On BMDEI-BR-043.
- DEF-040: Is this intended? The program header promises validation and checksum integrity checks, but the validation step only displays 'No validation errors detected' without checking anything. (Subject-matter expert) On BMDEI-BR-042.
- DEF-092: Is this intended? The import job has no CARDOUT DD, but the program opens the card output file at start and abends if that fails. Unless the runtime allocates the file dynamically, every run abends before any record is imported. (Subject-matter expert) On BMDEI-BR-041, BMDEI-BR-044.
- DEF-148: Is this intended? The job creates no card output file: the program writes card records to CARDOUT, but the job has no DD for it. (Subject-matter expert) On BMDEI-BR-022.
- DEF-188: Is this intended? The job card defines no CARDOUT DD for the card output file. Opening that file will normally fail, so every run abends during file opening before any record is imported, unless the runtime allocates the file dynamically. Also, a failed write to the error file is not fatal and is still counted. (Subject-matter expert) On BMDEI-BR-043.

### Decision table gaps

- Import file failure handling: R30 says records already written are not removed, while R22 says the job deletes all five new files when the step abends; an expert should confirm the net effect on partially written target files.
