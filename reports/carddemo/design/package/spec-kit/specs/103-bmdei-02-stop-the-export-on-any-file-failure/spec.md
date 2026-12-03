# Feature specification: Stop the export on any file failure

**Feature:** BMDEI-C02 · Branch Migration Data Export and Import · System Configuration Migration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (BMDEI-C02)

As a branch migration operator, I want the export to stop at the first file open, read or write failure, so that an incomplete migration file is not reported as complete.

Stops the branch migration export at the first failure to open, read or write a file, so that an incomplete migration file is never reported as complete. Operators see the error and its status, the job ends abnormally, no further record types are exported and no completion statistics are reported.

**Acceptance scenarios:**

1. **Given** The account file is missing, so opening it returns status '35', **when** The export run opens its files, **then** The error is displayed with status '35', the run abends, no record types are exported and 'CBEXPORT: Export completed' and the counts are not reported (BMDEI-C02-AC-01)
2. **Given** The export is reading the transaction file and a read returns a status other than '00' or '10', **when** The export processes that read, **then** The error is displayed with that status, the run abends, payment cards are not exported and no final statistics are reported (BMDEI-C02-AC-02)
3. **Given** The export is reading the card file and a read returns a status other than '00' or '10', **when** The export processes that read, **then** The error is displayed with that status and the run abends (BMDEI-C02-AC-03)
4. **Given** Reading the customer file returns status '10' (end of file), **when** The export processes that read, **then** No error is displayed, the run does not abend and the export continues with accounts (BMDEI-C02-AC-04)
5. **Given** Writing an account export record returns a status other than '00', **when** The export writes that record, **then** The error is displayed with that status, the run abends, cross-references, transactions and cards are not exported and no final statistics are reported (BMDEI-C02-AC-05)
6. **Given** Writing a card export record returns a status other than '00', **when** The export writes that record, **then** The error is displayed with that status and the run abends (BMDEI-C02-AC-06)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **BMDEI-C02-N-01**: The system shall stop the export, show the error and its status, and not report completion or statistics if any source or the migration file cannot be opened (for example status '35', file missing). (restates BMDEI-REQ-F-015)
- **BMDEI-C02-N-02**: The system shall stop the export and show the error and its status if reading any customer, account, cross-reference, transaction or card record fails for any reason other than reaching the end of the data. (restates BMDEI-REQ-F-016)
- **BMDEI-C02-N-03**: The system shall stop the export and show the error and its status if any record cannot be written to the migration file. (restates BMDEI-REQ-F-017)

## Requirements

### Functional requirements

- **BMDEI-REQ-F-015** (error handling): The system shall stop the export, show the error and its status, and not report completion or statistics if any source or the migration file cannot be opened (for example status '35', file missing). *As built today:* If any input file or the export file fails to open with a status other than '00' (such as '35' file missing), then the system shall display the error and status and abend, exporting no further record types and reporting no final statistics. Rules: BMDEI-BR-016.
- **BMDEI-REQ-F-016** (error handling): The system shall stop the export and show the error and its status if reading any customer, account, cross-reference, transaction or card record fails for any reason other than reaching the end of the data. *As built today:* If reading the customer, account, cross-reference, transaction or card file returns a status other than '00' or '10' (end of file), then the system shall display the error with the status and abend. Rules: BMDEI-BR-016, BMDEI-BR-017, BMDEI-BR-018.
- **BMDEI-REQ-F-017** (error handling): The system shall stop the export and show the error and its status if any record cannot be written to the migration file. *As built today:* If writing an export record of any type returns a status other than '00', then the system shall display the error with the status and abend. Rules: BMDEI-BR-016, BMDEI-BR-017, BMDEI-BR-018.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| BMDEI-BR-016 | All-or-nothing abend on any file open, read or write failure | error handling | WHEN any input file or the export file fails to open (status other than '00', such as '35' file missing), or a read returns a status other than '00' or '10', or an export write returns a status other than '00', THE Branch Migration Export SHALL display the error and status and abend, exporting no further record types and reporting no final statistics. | medium | app/cbl/CBEXPORT.cbl:198-240, app/cbl/CBEXPORT.cbl:258-266, app/cbl/CBEXPORT.cbl:301-307, app/cbl/CBEXPORT.cbl:576-579 |
| BMDEI-BR-017 | Export each payment card record | error handling | WHEN reading the card file returns a status other than '00' or '10' (end of file), or writing a card export record returns a status other than '00', THE Payment Card Export SHALL display the error with the status and abend. | high | app/cbl/CBEXPORT.cbl:294-297, app/cbl/CBEXPORT.cbl:496-551, app/cpy/CVEXPORT.cpy:36-39 |
| BMDEI-BR-018 | Export each customer record | error handling | WHEN reading the customer, account, cross-reference or transaction file returns a status other than '00' or '10' (end of file), or writing an export record returns a status other than '00', THE Branch Migration Export SHALL display the error with the status and abend. | high | app/cbl/CBEXPORT.cbl:149-158, app/cbl/CBEXPORT.cbl:172-195, app/cbl/CBEXPORT.cbl:243-310, app/cbl/CBEXPORT.cbl:312-373 |

### Key entities

- CVACT01Y (file record)
- CVACT02Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- CVEXPORT (file record)
- CVTRA05Y (file record)

### Needs clarification

- SME-015: The export run timestamp field holds 26 characters, but its stated content (date, space, time, '.00') fills only 22. What goes in the remaining 4 positions, and must the new format match exactly for the import side? (Data migration team) On BMDEI-BR-017, BMDEI-BR-018.
- SME-016: Should the sequence numbers on exported records start at 1 on every export run? (Data migration team) On BMDEI-BR-017, BMDEI-BR-018.
- SME-017: Every exported record carries branch '0001' and region 'NORTH'. Should the branch and region instead be supplied for each run, or derived for each record (for example from the account group or the customer's address), so the export can serve other branch migrations? (Branch migration business owner) On BMDEI-BR-017, BMDEI-BR-018.
- SME-018: The export file contains customer SSNs, FICO scores and card CVV codes. Should the new export protect these values, or leave them out? (Security team) On BMDEI-BR-017, BMDEI-BR-018.
- SME-019: The export file must already exist before the export run. When a new run writes to it, should the earlier contents be replaced or kept? (Batch operations) On BMDEI-BR-017, BMDEI-BR-018.
- DEF-085: Confirm this is deliberate: CVV and full card numbers, with SSN and date of birth, are written in clear to a migration file; keeping CVV after authorisation conflicts with PCI DSS. (Subject-matter expert) On BMDEI-BR-017.
- DEF-175: Is this intended? The abend paragraph calls CEE3ABD with no abend code or timing parameters, which Language Environment requires, so how the abend completes is not defined by the code. (Subject-matter expert) On BMDEI-BR-016.

### Decision table gaps

None.
