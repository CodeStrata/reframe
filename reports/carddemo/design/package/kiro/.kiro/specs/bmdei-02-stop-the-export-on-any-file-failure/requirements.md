# Requirements: Stop the export on any file failure (BMDEI-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

System Configuration Migration · Branch Migration Data Export and Import · runs as scheduled job · risk medium

## Introduction

Stops the branch migration export at the first failure to open, read or write a file, so that an incomplete migration file is never reported as complete. Operators see the error and its status, the job ends abnormally, no further record types are exported and no completion statistics are reported.

**User story:** As a branch migration operator, I want the export to stop at the first file open, read or write failure, so that an incomplete migration file is not reported as complete.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **BMDEI-C02-N-01**: The system shall stop the export, show the error and its status, and not report completion or statistics if any source or the migration file cannot be opened (for example status '35', file missing). (restates BMDEI-REQ-F-015)
- **BMDEI-C02-N-02**: The system shall stop the export and show the error and its status if reading any customer, account, cross-reference, transaction or card record fails for any reason other than reaching the end of the data. (restates BMDEI-REQ-F-016)
- **BMDEI-C02-N-03**: The system shall stop the export and show the error and its status if any record cannot be written to the migration file. (restates BMDEI-REQ-F-017)

## Requirements

### Requirement 1: BMDEI-REQ-F-015 (error handling)

**Business need (BMDEI-C02-N-01):** The system shall stop the export, show the error and its status, and not report completion or statistics if any source or the migration file cannot be opened (for example status '35', file missing).

**As built today:** If any input file or the export file fails to open with a status other than '00' (such as '35' file missing), then the system shall display the error and status and abend, exporting no further record types and reporting no final statistics.

#### Acceptance criteria

1. If any input file or the export file fails to open with a status other than '00' (such as '35' file missing), then the system shall display the error and status and abend, exporting no further record types and reporting no final statistics. (rules BMDEI-BR-016)
2. GIVEN The account file is missing, so opening it returns status '35' WHEN The export run opens its files THEN The error is displayed with status '35', the run abends, no record types are exported and 'CBEXPORT: Export completed' and the counts are not reported (BMDEI-C02-AC-01; BMDEI-BR-016)

### Requirement 2: BMDEI-REQ-F-016 (error handling)

**Business need (BMDEI-C02-N-02):** The system shall stop the export and show the error and its status if reading any customer, account, cross-reference, transaction or card record fails for any reason other than reaching the end of the data.

**As built today:** If reading the customer, account, cross-reference, transaction or card file returns a status other than '00' or '10' (end of file), then the system shall display the error with the status and abend.

#### Acceptance criteria

1. If reading the customer, account, cross-reference, transaction or card file returns a status other than '00' or '10' (end of file), then the system shall display the error with the status and abend. (rules BMDEI-BR-016, BMDEI-BR-017, BMDEI-BR-018)
2. GIVEN The export is reading the transaction file and a read returns a status other than '00' or '10' WHEN The export processes that read THEN The error is displayed with that status, the run abends, payment cards are not exported and no final statistics are reported (BMDEI-C02-AC-02; BMDEI-BR-016, BMDEI-BR-018)
3. GIVEN The export is reading the card file and a read returns a status other than '00' or '10' WHEN The export processes that read THEN The error is displayed with that status and the run abends (BMDEI-C02-AC-03; BMDEI-BR-017)
4. GIVEN Reading the customer file returns status '10' (end of file) WHEN The export processes that read THEN No error is displayed, the run does not abend and the export continues with accounts (BMDEI-C02-AC-04; BMDEI-BR-016, BMDEI-BR-018)

### Requirement 3: BMDEI-REQ-F-017 (error handling)

**Business need (BMDEI-C02-N-03):** The system shall stop the export and show the error and its status if any record cannot be written to the migration file.

**As built today:** If writing an export record of any type returns a status other than '00', then the system shall display the error with the status and abend.

#### Acceptance criteria

1. If writing an export record of any type returns a status other than '00', then the system shall display the error with the status and abend. (rules BMDEI-BR-016, BMDEI-BR-017, BMDEI-BR-018)
2. GIVEN Writing an account export record returns a status other than '00' WHEN The export writes that record THEN The error is displayed with that status, the run abends, cross-references, transactions and cards are not exported and no final statistics are reported (BMDEI-C02-AC-05; BMDEI-BR-016, BMDEI-BR-018)
3. GIVEN Writing a card export record returns a status other than '00' WHEN The export writes that record THEN The error is displayed with that status and the run abends (BMDEI-C02-AC-06; BMDEI-BR-017)
