# Requirements: Confirm and submit the report job (TIRC-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Transaction Inquiry Reporting and Consolidation · runs as online · risk low

## Introduction

Before a requested transaction report is produced, the user must confirm it. The confirmed request is then submitted as a background report job for the chosen date range. Nothing may be submitted without an explicit 'Y', and the user must be told whether the submission worked.

**User story:** As a signed-on user, I want to confirm my report request before it is submitted as a batch job, so that only reports I intend to print are produced.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TIRC-C04-N-01**: The system shall submit a report only after the user confirms it with 'Y' or 'y', and shall prompt 'Please confirm to print the <report name> report...' while no confirmation is given. (restates TIRC-REQ-F-036, TIRC-REQ-F-037)
- **TIRC-C04-N-02**: The system shall cancel the request and clear the form when the user answers 'N' or 'n'. (restates TIRC-REQ-F-038)
- **TIRC-C04-N-03**: The system shall reject any other confirmation value with '"<value>" is not a valid value to confirm...'. (restates TIRC-REQ-F-039)
- **TIRC-C04-N-04**: The system shall run the transaction report for the confirmed start and end dates. (restates TIRC-REQ-F-040, TIRC-REQ-F-041)
- **TIRC-C04-N-05**: The system shall tell the user 'Unable to Write TDQ (JOBS)...' when the report job cannot be submitted, and '<report name> report submitted for printing ...' with a cleared form when it has been. (restates TIRC-REQ-F-042, TIRC-REQ-F-043)

## Requirements

### Requirement 1: TIRC-REQ-F-036 (business rule)

**Business need (TIRC-C04-N-01):** The system shall submit a report only after the user confirms it with 'Y' or 'y', and shall prompt 'Please confirm to print the <report name> report...' while no confirmation is given.

**As built today:** If a report request is ready to submit and the confirmation field is blank, then the system shall show 'Please confirm to print the <report name> report...', put the cursor on the confirmation field and submit nothing.

#### Acceptance criteria

1. If a report request is ready to submit and the confirmation field is blank, then the system shall show 'Please confirm to print the <report name> report...', put the cursor on the confirmation field and submit nothing. (rules TIRC-BR-034)
2. GIVEN a Monthly report request that is ready to submit with the confirmation field blank WHEN the user presses Enter THEN 'Please confirm to print the Monthly report...' is shown, the cursor is on the confirmation field and nothing is submitted (TIRC-C04-AC-05; TIRC-BR-034)

### Requirement 2: TIRC-REQ-F-037 (business rule)

**Business need (TIRC-C04-N-01):** The system shall submit a report only after the user confirms it with 'Y' or 'y', and shall prompt 'Please confirm to print the <report name> report...' while no confirmation is given.

**As built today:** When the confirmation is 'Y' or 'y', the system shall go on to submit the report job.

#### Acceptance criteria

1. When the confirmation is 'Y' or 'y', the system shall go on to submit the report job. (rules TIRC-BR-035)
2. GIVEN Report type: Yearly; Confirm: y WHEN the report request screen processes these inputs THEN The Yearly report job is submitted (TIRC-C04-AC-01; TIRC-BR-035)

### Requirement 3: TIRC-REQ-F-038 (business rule)

**Business need (TIRC-C04-N-02):** The system shall cancel the request and clear the form when the user answers 'N' or 'n'.

**As built today:** When the confirmation is 'N' or 'n', the system shall clear every field, show the screen with no message and submit nothing.

#### Acceptance criteria

1. When the confirmation is 'N' or 'n', the system shall clear every field, show the screen with no message and submit nothing. (rules TIRC-BR-036)
2. GIVEN Report type: Monthly; Confirm: N WHEN the report request screen processes these inputs THEN All fields are cleared, no message is shown and no job is submitted (TIRC-C04-AC-02; TIRC-BR-036) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: TIRC-REQ-F-039 (business rule)

**Business need (TIRC-C04-N-03):** The system shall reject any other confirmation value with '"<value>" is not a valid value to confirm...'.

**As built today:** If the confirmation is any value other than blank, 'Y', 'y', 'N' or 'n', then the system shall show '"<value>" is not a valid value to confirm...', put the cursor on the confirmation field and submit nothing.

#### Acceptance criteria

1. If the confirmation is any value other than blank, 'Y', 'y', 'N' or 'n', then the system shall show '"<value>" is not a valid value to confirm...', put the cursor on the confirmation field and submit nothing. (rules TIRC-BR-037)
2. GIVEN a report request that is ready to submit with confirmation 'X' WHEN the user presses Enter THEN '"X" is not a valid value to confirm...' is shown, the cursor is on the confirmation field and nothing is submitted (TIRC-C04-AC-06; TIRC-BR-037)

### Requirement 5: TIRC-REQ-F-040 (design note)

**Business need (TIRC-C04-N-04):** The system shall run the transaction report for the confirmed start and end dates.

**As built today:** The system shall submit the report as batch job TRNRPT00 running procedure TRANREPT, with the start and end dates given as PARM-START-DATE and PARM-END-DATE in the filter step (STEP05R SYMNAMES) and as '<start> <end>' in the report step's date parameter (STEP10R DATEPARM).

#### Acceptance criteria

1. The system shall submit the report as batch job TRNRPT00 running procedure TRANREPT, with the start and end dates given as PARM-START-DATE and PARM-END-DATE in the filter step (STEP05R SYMNAMES) and as '<start> <end>' in the report step's date parameter (STEP10R DATEPARM). (rules TIRC-BR-038)
2. GIVEN a confirmed Custom report from 2024-01-01 to 2024-03-31 WHEN the report job is submitted THEN batch job TRNRPT00 runs procedure TRANREPT with PARM-START-DATE 2024-01-01 and PARM-END-DATE 2024-03-31 in the filter step and date parameter '2024-01-01 2024-03-31' in the report step (TIRC-C04-AC-07; TIRC-BR-038)

### Requirement 6: TIRC-REQ-F-041 (design note)

**Business need (TIRC-C04-N-04):** The system shall run the transaction report for the confirmed start and end dates.

**As built today:** When a confirmed report job is submitted, the system shall write the job lines one by one to the transient data queue 'JOBS', at most 1000 lines, ending after the line that is '/*EOF' or blank.

#### Acceptance criteria

1. When a confirmed report job is submitted, the system shall write the job lines one by one to the transient data queue 'JOBS', at most 1000 lines, ending after the line that is '/*EOF' or blank. (rules TIRC-BR-039)
2. GIVEN Confirm: Y; Queue write: succeeds WHEN the report request screen processes these inputs THEN All job lines up to and including '/*EOF' are written to queue 'JOBS' (TIRC-C04-AC-03; TIRC-BR-039)

### Requirement 7: TIRC-REQ-F-042 (error handling)

**Business need (TIRC-C04-N-05):** The system shall tell the user 'Unable to Write TDQ (JOBS)...' when the report job cannot be submitted, and '<report name> report submitted for printing ...' with a cleared form when it has been.

**As built today:** If writing a job line to the queue 'JOBS' fails, then the system shall stop writing and show 'Unable to Write TDQ (JOBS)...' with the cursor on the Monthly field.

#### Acceptance criteria

1. If writing a job line to the queue 'JOBS' fails, then the system shall stop writing and show 'Unable to Write TDQ (JOBS)...' with the cursor on the Monthly field. (rules TIRC-BR-039, TIRC-BR-040)
2. GIVEN Queue write: fails WHEN the report request screen processes these inputs THEN Message 'Unable to Write TDQ (JOBS)...' is shown (TIRC-C04-AC-04; TIRC-BR-040) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: TIRC-REQ-F-043 (formatting)

**Business need (TIRC-C04-N-05):** The system shall tell the user 'Unable to Write TDQ (JOBS)...' when the report job cannot be submitted, and '<report name> report submitted for printing ...' with a cleared form when it has been.

**As built today:** When the report job has been written with no error, the system shall clear every field and show '<report name> report submitted for printing ...' in green with the cursor on the Monthly field.

#### Acceptance criteria

1. When the report job has been written with no error, the system shall clear every field and show '<report name> report submitted for printing ...' in green with the cursor on the Monthly field. (rules TIRC-BR-041)
2. GIVEN a confirmed Yearly report whose job lines were all written with no error WHEN submission finishes THEN every field is cleared and 'Yearly report submitted for printing ...' is shown in green with the cursor on the Monthly field (TIRC-C04-AC-08; TIRC-BR-041)
