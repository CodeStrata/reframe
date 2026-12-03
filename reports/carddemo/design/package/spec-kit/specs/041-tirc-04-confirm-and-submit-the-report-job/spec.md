# Feature specification: Confirm and submit the report job

**Feature:** TIRC-C04 · Transaction Inquiry Reporting and Consolidation · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TIRC-C04)

As a signed-on user, I want to confirm my report request before it is submitted as a batch job, so that only reports I intend to print are produced.

Before a requested transaction report is produced, the user must confirm it. The confirmed request is then submitted as a background report job for the chosen date range. Nothing may be submitted without an explicit 'Y', and the user must be told whether the submission worked.

**Acceptance scenarios:**

1. **Given** Report type: Yearly; Confirm: y, **when** the report request screen processes these inputs, **then** The Yearly report job is submitted (TIRC-C04-AC-01)
2. **Given** Report type: Monthly; Confirm: N, **when** the report request screen processes these inputs, **then** All fields are cleared, no message is shown and no job is submitted (TIRC-C04-AC-02)
3. **Given** Confirm: Y; Queue write: succeeds, **when** the report request screen processes these inputs, **then** All job lines up to and including '/*EOF' are written to queue 'JOBS' (TIRC-C04-AC-03)
4. **Given** Queue write: fails, **when** the report request screen processes these inputs, **then** Message 'Unable to Write TDQ (JOBS)...' is shown (TIRC-C04-AC-04)
5. **Given** a Monthly report request that is ready to submit with the confirmation field blank, **when** the user presses Enter, **then** 'Please confirm to print the Monthly report...' is shown, the cursor is on the confirmation field and nothing is submitted (TIRC-C04-AC-05)
6. **Given** a report request that is ready to submit with confirmation 'X', **when** the user presses Enter, **then** '"X" is not a valid value to confirm...' is shown, the cursor is on the confirmation field and nothing is submitted (TIRC-C04-AC-06)
7. **Given** a confirmed Custom report from 2024-01-01 to 2024-03-31, **when** the report job is submitted, **then** batch job TRNRPT00 runs procedure TRANREPT with PARM-START-DATE 2024-01-01 and PARM-END-DATE 2024-03-31 in the filter step and date parameter '2024-01-01 2024-03-31' in the report step (TIRC-C04-AC-07)
8. **Given** a confirmed Yearly report whose job lines were all written with no error, **when** submission finishes, **then** every field is cleared and 'Yearly report submitted for printing ...' is shown in green with the cursor on the Monthly field (TIRC-C04-AC-08)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TIRC-C04-N-01**: The system shall submit a report only after the user confirms it with 'Y' or 'y', and shall prompt 'Please confirm to print the <report name> report...' while no confirmation is given. (restates TIRC-REQ-F-036, TIRC-REQ-F-037)
- **TIRC-C04-N-02**: The system shall cancel the request and clear the form when the user answers 'N' or 'n'. (restates TIRC-REQ-F-038)
- **TIRC-C04-N-03**: The system shall reject any other confirmation value with '"<value>" is not a valid value to confirm...'. (restates TIRC-REQ-F-039)
- **TIRC-C04-N-04**: The system shall run the transaction report for the confirmed start and end dates. (restates TIRC-REQ-F-040, TIRC-REQ-F-041)
- **TIRC-C04-N-05**: The system shall tell the user 'Unable to Write TDQ (JOBS)...' when the report job cannot be submitted, and '<report name> report submitted for printing ...' with a cleared form when it has been. (restates TIRC-REQ-F-042, TIRC-REQ-F-043)

## Requirements

### Functional requirements

- **TIRC-REQ-F-036** (business rule): The system shall submit a report only after the user confirms it with 'Y' or 'y', and shall prompt 'Please confirm to print the <report name> report...' while no confirmation is given. *As built today:* If a report request is ready to submit and the confirmation field is blank, then the system shall show 'Please confirm to print the <report name> report...', put the cursor on the confirmation field and submit nothing. Rules: TIRC-BR-034.
- **TIRC-REQ-F-037** (business rule): The system shall submit a report only after the user confirms it with 'Y' or 'y', and shall prompt 'Please confirm to print the <report name> report...' while no confirmation is given. *As built today:* When the confirmation is 'Y' or 'y', the system shall go on to submit the report job. Rules: TIRC-BR-035.
- **TIRC-REQ-F-038** (business rule): The system shall cancel the request and clear the form when the user answers 'N' or 'n'. *As built today:* When the confirmation is 'N' or 'n', the system shall clear every field, show the screen with no message and submit nothing. Rules: TIRC-BR-036.
- **TIRC-REQ-F-039** (business rule): The system shall reject any other confirmation value with '"<value>" is not a valid value to confirm...'. *As built today:* If the confirmation is any value other than blank, 'Y', 'y', 'N' or 'n', then the system shall show '"<value>" is not a valid value to confirm...', put the cursor on the confirmation field and submit nothing. Rules: TIRC-BR-037.
- **TIRC-REQ-F-040** (design note): The system shall run the transaction report for the confirmed start and end dates. *As built today:* The system shall submit the report as batch job TRNRPT00 running procedure TRANREPT, with the start and end dates given as PARM-START-DATE and PARM-END-DATE in the filter step (STEP05R SYMNAMES) and as '<start> <end>' in the report step's date parameter (STEP10R DATEPARM). Rules: TIRC-BR-038.
- **TIRC-REQ-F-041** (design note): The system shall run the transaction report for the confirmed start and end dates. *As built today:* When a confirmed report job is submitted, the system shall write the job lines one by one to the transient data queue 'JOBS', at most 1000 lines, ending after the line that is '/*EOF' or blank. Rules: TIRC-BR-039.
- **TIRC-REQ-F-042** (error handling): The system shall tell the user 'Unable to Write TDQ (JOBS)...' when the report job cannot be submitted, and '<report name> report submitted for printing ...' with a cleared form when it has been. *As built today:* If writing a job line to the queue 'JOBS' fails, then the system shall stop writing and show 'Unable to Write TDQ (JOBS)...' with the cursor on the Monthly field. Rules: TIRC-BR-039, TIRC-BR-040.
- **TIRC-REQ-F-043** (formatting): The system shall tell the user 'Unable to Write TDQ (JOBS)...' when the report job cannot be submitted, and '<report name> report submitted for printing ...' with a cleared form when it has been. *As built today:* When the report job has been written with no error, the system shall clear every field and show '<report name> report submitted for printing ...' in green with the cursor on the Monthly field. Rules: TIRC-BR-041.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TIRC-BR-034 | Prompt for submission confirmation | business rule | WHEN a report request is ready to submit and the confirmation field (CONFIRMI) is blank, THE report request screen SHALL show 'Please confirm to print the <report name> report...', put the cursor on the confirmation field and submit nothing. | high | app/cbl/CORPT00C.cbl:462-494, app/cbl/CORPT00C.cbl:556-580, app/cbl/CORPT00C.cbl:633-646 |
| TIRC-BR-035 | Accept confirmed report submission | business rule | WHEN the confirmation is 'Y' or 'y', THE report request screen SHALL go on to submit the report job. | high | app/cbl/CORPT00C.cbl:462-494, app/cbl/CORPT00C.cbl:556-580, app/cbl/CORPT00C.cbl:633-646 |
| TIRC-BR-036 | Cancel report on declined confirmation | business rule | WHEN the confirmation is 'N' or 'n', THE report request screen SHALL clear every field, show the screen with no message and submit nothing. | high | app/cbl/CORPT00C.cbl:462-494, app/cbl/CORPT00C.cbl:556-580, app/cbl/CORPT00C.cbl:633-646 |
| TIRC-BR-037 | Reject invalid confirmation value | business rule | WHEN the confirmation is any value other than blank, 'Y', 'y', 'N' or 'n', THE report request screen SHALL show '"<value>" is not a valid value to confirm...', put the cursor on the confirmation field and submit nothing. | high | app/cbl/CORPT00C.cbl:462-494, app/cbl/CORPT00C.cbl:556-580, app/cbl/CORPT00C.cbl:633-646 |
| TIRC-BR-038 | Report request is submitted as a batch job with the date range | design note | THE report job SHALL be a batch job TRNRPT00 running procedure TRANREPT, with the start and end dates given as PARM-START-DATE and PARM-END-DATE in the filter step (STEP05R SYMNAMES) and as '<start> <end>' in the report step's date parameter (STEP10R DATEPARM). | high | app/cbl/CORPT00C.cbl:81-127, app/cbl/CORPT00C.cbl:429-436, app/cbl/CORPT00C.cbl:445-456, app/cbl/CORPT00C.cbl:496-510 |
| TIRC-BR-039 | Submit report job lines | design note | WHEN a confirmed report job is submitted, THE report request screen SHALL write the job lines one by one to the transient data queue 'JOBS', at most 1000 lines, ending after the line that is '/*EOF' or blank, and stopping if a write fails. | high | app/cbl/CORPT00C.cbl:81-127, app/cbl/CORPT00C.cbl:429-436, app/cbl/CORPT00C.cbl:445-456, app/cbl/CORPT00C.cbl:496-510 |
| TIRC-BR-040 | Submit report job lines | error handling | WHEN writing a job line to the queue 'JOBS' fails, THE report request screen SHALL show 'Unable to Write TDQ (JOBS)...' with the cursor on the Monthly field and stop writing. | high | app/cbl/CORPT00C.cbl:81-127, app/cbl/CORPT00C.cbl:429-436, app/cbl/CORPT00C.cbl:445-456, app/cbl/CORPT00C.cbl:496-510 |
| TIRC-BR-041 | Confirm report submitted for printing | formatting | WHEN the report job has been written with no error, THE report request screen SHALL clear every field and show '<report name> report submitted for printing ...' in green with the cursor on the Monthly field. | high | app/cbl/CORPT00C.cbl:81-127, app/cbl/CORPT00C.cbl:429-436, app/cbl/CORPT00C.cbl:445-456, app/cbl/CORPT00C.cbl:496-510 |

### Key entities

- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CVTRA05Y (working storage)

### Needs clarification

- SME-146: For a custom-date transaction report: dates that the date service flags with message 2513 (outside its supported range) are accepted anyway, and nothing checks that the start date is on or before the end date. What does 2513 mean for the business, should such dates still be accepted, and should the new system require the start date to be on or before the end date? (Business analyst / Card operations SME) On TIRC-BR-034, TIRC-BR-035, TIRC-BR-036, TIRC-BR-037, TIRC-BR-040, TIRC-BR-041.
- SME-147: Report job submission stops after 1000 lines. Is that a real business limit, or a legacy buffer size that need not be kept? (Architecture team) On TIRC-BR-034, TIRC-BR-035, TIRC-BR-036, TIRC-BR-037, TIRC-BR-040, TIRC-BR-041.
- SME-150: A report job is submitted only after the user explicitly confirms with Y; blank asks again and N cancels. Reviewers disagreed on whether this rule is critical or costly if wrong. Please confirm the rule and how critical it is. (Business owner) On TIRC-BR-037.
- SME-151: A report request is submitted as a batch job (TRNRPT00) carrying the start and end dates. Reviewers disagreed on whether this rule is critical or costly if wrong. Please confirm the rule and how critical it is. (Business owner) On TIRC-BR-041.
- DEF-097: Is this intended? If a queue write fails partway through, the lines already written to 'JOBS' are not removed, so an incomplete job may be left on the queue while the user sees only 'Unable to Write TDQ (JOBS)...'. (Subject-matter expert) On TIRC-BR-040, TIRC-BR-041.

### Decision table gaps

None.
