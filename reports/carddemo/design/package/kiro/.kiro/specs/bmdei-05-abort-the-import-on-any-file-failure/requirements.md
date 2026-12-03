# Requirements: Abort the import on any file failure (BMDEI-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

System Configuration Migration · Branch Migration Data Export and Import · runs as scheduled job · risk medium

## Introduction

Stops the branch migration import when the migration file or any target store cannot be opened, the migration file cannot be read, or a customer, account, cross-reference, transaction or card cannot be written. The failure is reported with its status, so that a failed import is never mistaken for a complete one. Inside the import nothing already written is rolled back, and when the job ends abnormally all the new import stores are discarded.

**User story:** As a branch migration operator, I want the import to stop when a file cannot be opened, read or written, so that a failed import is clearly flagged rather than silently incomplete.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **BMDEI-C05-N-01**: The system shall stop the import, reporting 'ERROR: Cannot open <file>, Status: ' with the status and then 'CBIMPORT: ABENDING PROGRAM', if the migration file or any target store or the error log cannot be opened. (restates BMDEI-REQ-F-035)
- **BMDEI-C05-N-02**: The system shall stop the import, reporting 'ERROR: Reading EXPORT-INPUT, Status: ' with the status and then 'CBIMPORT: ABENDING PROGRAM', if reading the migration file fails for any reason other than reaching its end. (restates BMDEI-REQ-F-036)
- **BMDEI-C05-N-03**: The system shall stop the import, reporting 'ERROR: Writing account record, Status: ' with the status, if an account cannot be written. (restates BMDEI-REQ-F-037)
- **BMDEI-C05-N-04**: The system shall stop the import, reporting 'ERROR: Writing customer record, Status: ' (or xref, transaction, card record) with the status and without counting the record, if a customer, cross-reference, transaction or card cannot be written. (restates BMDEI-REQ-F-038)
- **BMDEI-C05-N-05**: The system shall not undo, inside the import, the records already written when a later write fails. (restates BMDEI-REQ-F-039)
- **BMDEI-C05-N-06**: The system shall discard all the new import stores when the import job ends abnormally, so that no partial import is kept. (restates BMDEI-REQ-F-040)

## Requirements

### Requirement 1: BMDEI-REQ-F-035 (error handling)

**Business need (BMDEI-C05-N-01):** The system shall stop the import, reporting 'ERROR: Cannot open <file>, Status: ' with the status and then 'CBIMPORT: ABENDING PROGRAM', if the migration file or any target store or the error log cannot be opened.

**As built today:** If the export file or any of the customer, account, cross-reference, transaction, card or error output files cannot be opened, then the system shall print 'ERROR: Cannot open <file>, Status: ' with the file status, print 'CBIMPORT: ABENDING PROGRAM' and abend (CEE3ABD).

#### Acceptance criteria

1. If the export file or any of the customer, account, cross-reference, transaction, card or error output files cannot be opened, then the system shall print 'ERROR: Cannot open <file>, Status: ' with the file status, print 'CBIMPORT: ABENDING PROGRAM' and abend (CEE3ABD). (rules BMDEI-BR-039)
2. GIVEN The transaction output file cannot be opened and returns a non-zero file status WHEN The import job opens its files THEN It prints 'ERROR: Cannot open' naming the transaction output file, followed by 'Status: ' and the file status, then prints 'CBIMPORT: ABENDING PROGRAM' and abends, and no migration records are imported (BMDEI-C05-AC-03; BMDEI-BR-039)
3. GIVEN The migration (export) file does not exist WHEN The import job opens its files THEN It prints 'ERROR: Cannot open' naming the export file, followed by 'Status: ' and the file status, then prints 'CBIMPORT: ABENDING PROGRAM' and abends (BMDEI-C05-AC-04; BMDEI-BR-039)

### Requirement 2: BMDEI-REQ-F-036 (error handling)

**Business need (BMDEI-C05-N-02):** The system shall stop the import, reporting 'ERROR: Reading EXPORT-INPUT, Status: ' with the status and then 'CBIMPORT: ABENDING PROGRAM', if reading the migration file fails for any reason other than reaching its end.

**As built today:** If reading the export file returns a status other than '00' (record read) or '10' (end of file), then the system shall print 'ERROR: Reading EXPORT-INPUT, Status: ' with the status, print 'CBIMPORT: ABENDING PROGRAM' and abend.

#### Acceptance criteria

1. If reading the export file returns a status other than '00' (record read) or '10' (end of file), then the system shall print 'ERROR: Reading EXPORT-INPUT, Status: ' with the status, print 'CBIMPORT: ABENDING PROGRAM' and abend. (rules BMDEI-BR-040, BMDEI-BR-041)
2. GIVEN export read status: '10' WHEN the customer data import job processes these inputs THEN There is no error and the import moves on to its finishing steps (BMDEI-C05-AC-01; BMDEI-BR-040)

### Requirement 3: BMDEI-REQ-F-037 (error handling)

**Business need (BMDEI-C05-N-03):** The system shall stop the import, reporting 'ERROR: Writing account record, Status: ' with the status, if an account cannot be written.

**As built today:** If writing an account record returns a status other than '00', then the system shall display 'ERROR: Writing account record, Status: ' with the status and abend the run.

#### Acceptance criteria

1. If writing an account record returns a status other than '00', then the system shall display 'ERROR: Writing account record, Status: ' with the status and abend the run. (rules BMDEI-BR-042, BMDEI-BR-043)
2. GIVEN An account record ('A') is processed and writing it to the account import file returns a status other than '00' WHEN The import writes the account THEN It displays 'ERROR: Writing account record, Status: ' with that status and the run abends without processing further migration records (BMDEI-C05-AC-05; BMDEI-BR-042, BMDEI-BR-043)

### Requirement 4: BMDEI-REQ-F-038 (error handling)

**Business need (BMDEI-C05-N-04):** The system shall stop the import, reporting 'ERROR: Writing customer record, Status: ' (or xref, transaction, card record) with the status and without counting the record, if a customer, cross-reference, transaction or card cannot be written.

**As built today:** If writing a customer, cross-reference, transaction or card record returns a status other than '00', then the system shall display 'ERROR: Writing customer record, Status: ' (or xref, transaction, card record) with the status and abend the run without counting the record.

#### Acceptance criteria

1. If writing a customer, cross-reference, transaction or card record returns a status other than '00', then the system shall display 'ERROR: Writing customer record, Status: ' (or xref, transaction, card record) with the status and abend the run without counting the record. (rules BMDEI-BR-044, BMDEI-BR-043)
2. GIVEN Customers Imported is 4 and writing the next customer record ('C') returns a status other than '00' WHEN The import writes the customer THEN It displays 'ERROR: Writing customer record, Status: ' with that status, Customers Imported stays at 4 and the run abends (BMDEI-C05-AC-06; BMDEI-BR-044, BMDEI-BR-043)
3. GIVEN Writing a card record ('D') returns a status other than '00' WHEN The import writes the card THEN It displays 'ERROR: Writing card record, Status: ' with that status, Cards Imported is not increased and the run abends (BMDEI-C05-AC-07; BMDEI-BR-044, BMDEI-BR-043)

### Requirement 5: BMDEI-REQ-F-039 (error handling)

**Business need (BMDEI-C05-N-05):** The system shall not undo, inside the import, the records already written when a later write fails.

**As built today:** If a target record write fails, then the system shall leave the records already written in place within the import program.

#### Acceptance criteria

1. If a target record write fails, then the system shall leave the records already written in place within the import program. (rules BMDEI-BR-043)
2. GIVEN Three customer records have already been written and writing the following transaction record returns a status other than '00' WHEN The import abends on the failed write THEN The import program does not remove the three customer records already written (BMDEI-C05-AC-08; BMDEI-BR-043)

### Requirement 6: BMDEI-REQ-F-040 (error handling)

**Business need (BMDEI-C05-N-06):** The system shall discard all the new import stores when the import job ends abnormally, so that no partial import is kept.

**As built today:** When the import step abends, the system shall delete the five new import files.

#### Acceptance criteria

1. When the import step abends, the system shall delete the five new import files. (rules BMDEI-BR-022)
2. GIVEN job step: abends on a write error WHEN the card data import job processes these inputs THEN None of the import or error files is kept. (BMDEI-C05-AC-02; BMDEI-BR-022)
