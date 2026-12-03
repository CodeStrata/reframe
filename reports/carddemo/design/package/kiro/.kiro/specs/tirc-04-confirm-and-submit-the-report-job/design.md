# Design: Confirm and submit the report job (TIRC-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Before a requested transaction report is produced, the user must confirm it. The confirmed request is then submitted as a background report job for the chosen date range. Nothing may be submitted without an explicit 'Y', and the user must be told whether the submission worked.

Runs as online. Journeys: J06.

## Screens and components

### Transaction reports (S-REPORT-REQUEST)

Submit a monthly, yearly or custom date-range transaction report for printing, confirmed in a dialog.

Prototype: `ui-reference/index.html#/S-REPORT-REQUEST`. Replaces the legacy screens CORPT0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Result | message | Success (green, icon and text): '<period> report submitted for printing ...'. Failure: 'Unable to Write TDQ (JOBS)...'. Other keys do nothing (no 'Invalid key pressed' message) |  |  | TIRC-REQ-F-042, TIRC-REQ-F-043 |
| Submit the <period> report for printing? | dialog | Report period and dates. 'Submit' (Enter) or 'Cancel' (Esc: clears and submits nothing). Replaces typing Y/N, so the message that a typed value is not a valid value to confirm cannot occur |  |  | TIRC-REQ-F-036, TIRC-REQ-F-037, TIRC-REQ-F-038 |
| Submit | button | Submits the transaction report job with the period start and end dates |  |  | TIRC-REQ-F-040, TIRC-REQ-F-041 |


## Data models

- COCOM01Y (working storage of CORPT00C): see data-contracts.md.
- COTTL01Y (working storage of CORPT00C): see data-contracts.md.
- CSDAT01Y (working storage of CORPT00C): see data-contracts.md.
- CSMSG01Y (working storage of CORPT00C): see data-contracts.md.
- CVTRA05Y (working storage of CORPT00C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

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

### Worked examples

- TIRC-BR-035: Report type = Yearly; Confirm = y → The Yearly report job is submitted
- TIRC-BR-036: Report type = Monthly; Confirm = N → All fields are cleared, no message is shown and no job is submitted
- TIRC-BR-039: Confirm = Y; Queue write = succeeds → All job lines up to and including '/*EOF' are written to queue 'JOBS'
- TIRC-BR-040: Queue write = fails → Message 'Unable to Write TDQ (JOBS)...' is shown

## Decision tables

#### Confirmation value handling

| Confirmation value | Submission result | Rule |
|---|---|---|
| Blank | Show 'Please confirm to print the <report name> report...', cursor on confirmation, submit nothing | TIRC-BR-034 |
| 'Y' or 'y' | Submit the report job | TIRC-BR-035 |
| 'N' or 'n' | Clear every field, show screen with no message, submit nothing | TIRC-BR-036 |
| Any other value | Show '"<value>" is not a valid value to confirm...', cursor on confirmation, submit nothing | TIRC-BR-037 |


## Design notes

- TIRC-BR-038: Submit the report as a parameterised job run of the transaction report (filter by date range, then the daily transaction report), passing the start and end dates as job parameters.
- TIRC-BR-039: Hand the job request to the batch scheduler or job queue as one message, and report failure to the user if it cannot be enqueued. No line-by-line job text is needed.

## Open questions

- SME-146: For a custom-date transaction report: dates that the date service flags with message 2513 (outside its supported range) are accepted anyway, and nothing checks that the start date is on or before the end date. What does 2513 mean for the business, should such dates still be accepted, and should the new system require the start date to be on or before the end date? (Business analyst / Card operations SME) On TIRC-BR-034, TIRC-BR-035, TIRC-BR-036, TIRC-BR-037, TIRC-BR-040, TIRC-BR-041.
- SME-147: Report job submission stops after 1000 lines. Is that a real business limit, or a legacy buffer size that need not be kept? (Architecture team) On TIRC-BR-034, TIRC-BR-035, TIRC-BR-036, TIRC-BR-037, TIRC-BR-040, TIRC-BR-041.
- SME-150: A report job is submitted only after the user explicitly confirms with Y; blank asks again and N cancels. Reviewers disagreed on whether this rule is critical or costly if wrong. Please confirm the rule and how critical it is. (Business owner) On TIRC-BR-037.
- SME-151: A report request is submitted as a batch job (TRNRPT00) carrying the start and end dates. Reviewers disagreed on whether this rule is critical or costly if wrong. Please confirm the rule and how critical it is. (Business owner) On TIRC-BR-041.
- DEF-097: Is this intended? If a queue write fails partway through, the lines already written to 'JOBS' are not removed, so an incomplete job may be left on the queue while the user sees only 'Unable to Write TDQ (JOBS)...'. (Subject-matter expert) On TIRC-BR-040, TIRC-BR-041.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (8 in all).