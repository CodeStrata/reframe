# Requirements: Request a transaction report for a period (TIRC-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Transaction Inquiry Reporting and Consolidation · runs as online · risk high

## Introduction

Signed-on users ask for a Monthly, Yearly or Custom date-range transaction report from the Transaction reports screen. The screen works out the period and checks custom dates before the request goes on to confirmation. It must never pass on an empty, invalid or non-calendar date range.

**User story:** As a signed-on user, I want to request a Monthly, Yearly or Custom date-range transaction report from a screen, so that the report is produced for the period I need.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TIRC-C03-N-01**: The system shall let only signed-on users request transaction reports, sending anyone else to sign on. (restates TIRC-REQ-F-019)
- **TIRC-C03-N-02**: The system shall open the report request with an empty form, ready to choose Monthly. (restates TIRC-REQ-F-020)
- **TIRC-C03-N-03**: The system shall let the user submit the request or go back to the main menu, and shall answer any other key with 'Invalid key pressed. Please see below...'. (restates TIRC-REQ-F-021, TIRC-REQ-F-022, TIRC-REQ-F-023)
- **TIRC-C03-N-04**: The system shall prepare one report per request, taking Monthly before Yearly before Custom, and shall ask 'Select a report type to print report...' when none is chosen. (restates TIRC-REQ-F-024, TIRC-REQ-F-025)
- **TIRC-C03-N-05**: The system shall run a Monthly report from the first to the last day of the current month and a Yearly report from 1 January to 31 December of the current year, passing those dates as YYYY-MM-DD to the report. (restates TIRC-REQ-F-026, TIRC-REQ-F-027, TIRC-REQ-F-028)
- **TIRC-C03-N-06**: The system shall require every part of a Custom start and end date and point the user to the first missing part. (restates TIRC-REQ-F-029)
- **TIRC-C03-N-07**: The system shall accept a Custom date only when its month is numeric and not above 12, its day is numeric and not above 31, its year is numeric and it is a real calendar date, telling the user which part or date is wrong ('Start Date - Not a valid date...', 'End Date - Not a valid date...'). Dates that the date check flags only as outside its supported range (message 2513) are accepted. (restates TIRC-REQ-F-030, TIRC-REQ-F-031, TIRC-REQ-F-032, TIRC-REQ-F-033, TIRC-REQ-F-034)
- **TIRC-C03-N-08**: The system shall submit a Custom report for exactly the start and end dates entered, as YYYY-MM-DD, once every date check passes. (restates TIRC-REQ-F-035)

## Requirements

### Requirement 1: TIRC-REQ-F-019 (business rule)

**Business need (TIRC-C03-N-01):** The system shall let only signed-on users request transaction reports, sending anyone else to sign on.

**As built today:** When the transaction report program is started without a session (no communication area), the system shall transfer control to the sign-on program (COSGN00C).

#### Acceptance criteria

1. When the transaction report program is started without a session (no communication area), the system shall transfer control to the sign-on program (COSGN00C). (rules TIRC-BR-017)
2. GIVEN Session data: none (transaction CR00 entered directly) WHEN the transaction report screen processes these inputs THEN The user is sent to the sign-on screen COSGN00C (TIRC-C03-AC-01; TIRC-BR-017)

### Requirement 2: TIRC-REQ-F-020 (formatting)

**Business need (TIRC-C03-N-02):** The system shall open the report request with an empty form, ready to choose Monthly.

**As built today:** When the user first arrives at the transaction report screen in a session, the system shall show an empty request screen with the cursor on Monthly.

#### Acceptance criteria

1. When the user first arrives at the transaction report screen in a session, the system shall show an empty request screen with the cursor on Monthly. (rules TIRC-BR-018)
2. GIVEN Arrived from: main menu option 9 'Transaction Reports' WHEN the transaction report screen processes these inputs THEN The empty report request screen is shown with the cursor on Monthly (TIRC-C03-AC-02; TIRC-BR-018) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: TIRC-REQ-F-021 (legacy interaction)

**Business need (TIRC-C03-N-03):** The system shall let the user submit the request or go back to the main menu, and shall answer any other key with 'Invalid key pressed. Please see below...'.

**As built today:** When the user presses Enter on the transaction report screen, the system shall process the report request.

#### Acceptance criteria

1. When the user presses Enter on the transaction report screen, the system shall process the report request. (rules TIRC-BR-019)

### Requirement 4: TIRC-REQ-F-022 (legacy interaction)

**Business need (TIRC-C03-N-03):** The system shall let the user submit the request or go back to the main menu, and shall answer any other key with 'Invalid key pressed. Please see below...'.

**As built today:** When the user presses PF3 on the transaction report screen, the system shall return to the main menu (COMEN01C).

#### Acceptance criteria

1. When the user presses PF3 on the transaction report screen, the system shall return to the main menu (COMEN01C). (rules TIRC-BR-019)

### Requirement 5: TIRC-REQ-F-023 (legacy interaction)

**Business need (TIRC-C03-N-03):** The system shall let the user submit the request or go back to the main menu, and shall answer any other key with 'Invalid key pressed. Please see below...'.

**As built today:** If the user presses any key other than Enter or PF3 on the transaction report screen, then the system shall redisplay the screen with the message 'Invalid key pressed. Please see below...' and the cursor on Monthly.

#### Acceptance criteria

1. If the user presses any key other than Enter or PF3 on the transaction report screen, then the system shall redisplay the screen with the message 'Invalid key pressed. Please see below...' and the cursor on Monthly. (rules TIRC-BR-020)

### Requirement 6: TIRC-REQ-F-024 (business rule)

**Business need (TIRC-C03-N-04):** The system shall prepare one report per request, taking Monthly before Yearly before Custom, and shall ask 'Select a report type to print report...' when none is chosen.

**As built today:** When the user presses Enter on the transaction report screen, the system shall prepare a Monthly report if Monthly is filled in, otherwise a Yearly report if Yearly is filled in, otherwise a Custom date-range report if Custom is filled in.

#### Acceptance criteria

1. When the user presses Enter on the transaction report screen, the system shall prepare a Monthly report if Monthly is filled in, otherwise a Yearly report if Yearly is filled in, otherwise a Custom date-range report if Custom is filled in. (rules TIRC-BR-021)
2. GIVEN Monthly: X; Yearly: X WHEN the transaction report request processes these inputs THEN A Monthly report is prepared; Yearly is ignored (TIRC-C03-AC-03; TIRC-BR-021) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Monthly: (blank); Yearly: (blank); Custom: X WHEN the transaction report request processes these inputs THEN A Custom date-range report is prepared from the entered dates (TIRC-C03-AC-04; TIRC-BR-021) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: TIRC-REQ-F-025 (business rule)

**Business need (TIRC-C03-N-04):** The system shall prepare one report per request, taking Monthly before Yearly before Custom, and shall ask 'Select a report type to print report...' when none is chosen.

**As built today:** If Monthly, Yearly and Custom are all blank, then the system shall redisplay the screen with the message 'Select a report type to print report...', put the cursor on Monthly and submit nothing.

#### Acceptance criteria

1. If Monthly, Yearly and Custom are all blank, then the system shall redisplay the screen with the message 'Select a report type to print report...', put the cursor on Monthly and submit nothing. (rules TIRC-BR-022)
2. GIVEN Monthly: (blank); Yearly: (blank); Custom: (blank) WHEN the transaction report request processes these inputs THEN 'Select a report type to print report...' is shown and no job is submitted (TIRC-C03-AC-05; TIRC-BR-022) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: TIRC-REQ-F-026 (business rule)

**Business need (TIRC-C03-N-05):** The system shall run a Monthly report from the first to the last day of the current month and a Yearly report from 1 January to 31 December of the current year, passing those dates as YYYY-MM-DD to the report.

**As built today:** When the user requests a Monthly report (the Monthly field is not blank), the system shall name the report 'Monthly' and set the period from the first day to the last day of the current calendar month, the last day being the day before the first of the next month (in December, 31 December).

#### Acceptance criteria

1. When the user requests a Monthly report (the Monthly field is not blank), the system shall name the report 'Monthly' and set the period from the first day to the last day of the current calendar month, the last day being the day before the first of the next month (in December, 31 December). (rules TIRC-BR-023)
2. GIVEN Today's date: 2024-02-15; Monthly: X WHEN the transaction report request processes these inputs THEN Report 'Monthly', start date 2024-02-01, end date 2024-02-29 (TIRC-C03-AC-06; TIRC-BR-023)
3. GIVEN Today's date: 2024-12-10; Monthly: X WHEN the transaction report request processes these inputs THEN Report 'Monthly', start date 2024-12-01, end date 2024-12-31 (TIRC-C03-AC-07; TIRC-BR-023)

### Requirement 9: TIRC-REQ-F-027 (business rule)

**Business need (TIRC-C03-N-05):** The system shall run a Monthly report from the first to the last day of the current month and a Yearly report from 1 January to 31 December of the current year, passing those dates as YYYY-MM-DD to the report.

**As built today:** When the user requests a Yearly report (Monthly is blank and Yearly is not blank), the system shall name the report 'Yearly' and set the period from 1 January to 31 December of the current year.

#### Acceptance criteria

1. When the user requests a Yearly report (Monthly is blank and Yearly is not blank), the system shall name the report 'Yearly' and set the period from 1 January to 31 December of the current year. (rules TIRC-BR-024)
2. GIVEN Today's date: 2024-06-20; Monthly: (blank); Yearly: X WHEN the transaction report request processes these inputs THEN Report 'Yearly', start date 2024-01-01, end date 2024-12-31 (TIRC-C03-AC-08; TIRC-BR-024)

### Requirement 10: TIRC-REQ-F-028 (design note)

**Business need (TIRC-C03-N-05):** The system shall run a Monthly report from the first to the last day of the current month and a Yearly report from 1 January to 31 December of the current year, passing those dates as YYYY-MM-DD to the report.

**As built today:** When a Monthly or Yearly report period has been set, the system shall place the start and end dates (YYYY-MM-DD) into the report job's date parameters and go on to confirmation and job submission.

#### Acceptance criteria

1. When a Monthly or Yearly report period has been set, the system shall place the start and end dates (YYYY-MM-DD) into the report job's date parameters and go on to confirmation and job submission. (rules TIRC-BR-025, TIRC-BR-026)
2. GIVEN today is 2024-02-10 and the user has requested a Monthly report WHEN the Monthly period has been set THEN the report job's date parameters hold start 2024-02-01 and end 2024-02-29 and the request goes on to confirmation and job submission (TIRC-C03-AC-18; TIRC-BR-025)
3. GIVEN today is 2024-02-10 and the user has requested a Yearly report WHEN the Yearly period has been set THEN the report job's date parameters hold start 2024-01-01 and end 2024-12-31 and the request goes on to confirmation and job submission (TIRC-C03-AC-19; TIRC-BR-026)

### Requirement 11: TIRC-REQ-F-029 (business rule)

**Business need (TIRC-C03-N-06):** The system shall require every part of a Custom start and end date and point the user to the first missing part.

**As built today:** While the Custom option is selected and the Monthly and Yearly options are empty, when any of start month, start day, start year, end month, end day or end year is blank, the system shall redisplay the screen with the empty-field message for the first missing part and the cursor on that field, then return.

#### Acceptance criteria

1. While the Custom option is selected and the Monthly and Yearly options are empty, when any of start month, start day, start year, end month, end day or end year is blank, the system shall redisplay the screen with the empty-field message for the first missing part and the cursor on that field, then return. (rules TIRC-BR-027)
2. GIVEN Custom option: selected; Start month: (blank); Start day: 01; Start year: 2026 WHEN the Custom Report Date Validation processes these inputs THEN The screen is redisplayed with 'Start Date - Month can NOT be empty...' and the cursor on the start month (TIRC-C03-AC-09; TIRC-BR-027) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Custom option: selected; Start date: 01/01/2026; End month: 12; End day: (blank); End year: 2026 WHEN the Custom Report Date Validation processes these inputs THEN The screen is redisplayed with 'End Date - Day can NOT be empty...' and the cursor on the end day (TIRC-C03-AC-10; TIRC-BR-027) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 12: TIRC-REQ-F-030 (design note)

**Business need (TIRC-C03-N-07):** The system shall accept a Custom date only when its month is numeric and not above 12, its day is numeric and not above 31, its year is numeric and it is a real calendar date, telling the user which part or date is wrong ('Start Date - Not a valid date...', 'End Date - Not a valid date...'). Dates that the date check flags only as outside its supported range (message 2513) are accepted.

**As built today:** When a Custom report is requested and all six start and end date parts are filled in, the system shall convert each part to its numeric value and store it back on the screen as a two-digit month or day and a four-digit year before checking it.

#### Acceptance criteria

1. When a Custom report is requested and all six start and end date parts are filled in, the system shall convert each part to its numeric value and store it back on the screen as a two-digit month or day and a four-digit year before checking it. (rules TIRC-BR-028)
2. GIVEN Custom is selected with start month '3', start day '5', start year '2024', end month '4', end day '7' and end year '2024' WHEN the user presses Enter THEN the screen fields are stored back as start month 03, start day 05, start year 2024, end month 04, end day 07 and end year 2024 before the dates are checked (TIRC-C03-AC-20; TIRC-BR-028)

### Requirement 13: TIRC-REQ-F-031 (business rule)

**Business need (TIRC-C03-N-07):** The system shall accept a Custom date only when its month is numeric and not above 12, its day is numeric and not above 31, its year is numeric and it is a real calendar date, telling the user which part or date is wrong ('Start Date - Not a valid date...', 'End Date - Not a valid date...'). Dates that the date check flags only as outside its supported range (message 2513) are accepted.

**As built today:** If a Custom month is non-numeric or above '12', a day is non-numeric or above '31', or a year is non-numeric, then the system shall redisplay the screen with the matching not-valid message and the cursor on the offending field, then return.

#### Acceptance criteria

1. If a Custom month is non-numeric or above '12', a day is non-numeric or above '31', or a year is non-numeric, then the system shall redisplay the screen with the matching not-valid message and the cursor on the offending field, then return. (rules TIRC-BR-029)
2. GIVEN Custom option: selected; Start month: 13; Start day: 01; Start year: 2026 WHEN the Custom Report Date Validation processes these inputs THEN The screen is redisplayed with 'Start Date - Not a valid Month...' and the cursor on the start month (TIRC-C03-AC-11; TIRC-BR-029) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Custom option: selected; Start date: 01/01/2026; End month: 12; End day: 32; End year: 2026 WHEN the Custom Report Date Validation processes these inputs THEN The screen is redisplayed with 'End Date - Not a valid Day...' and the cursor on the end day (TIRC-C03-AC-12; TIRC-BR-029) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN Custom option: selected; Start year: 20AB; Start month: 01; Start day: 01 WHEN the Custom Report Date Validation processes these inputs THEN The screen is redisplayed with 'Start Date - Not a valid Year...' and the cursor on the start year (TIRC-C03-AC-13; TIRC-BR-029) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 14: TIRC-REQ-F-032 (business rule)

**Business need (TIRC-C03-N-07):** The system shall accept a Custom date only when its month is numeric and not above 12, its day is numeric and not above 31, its year is numeric and it is a real calendar date, telling the user which part or date is wrong ('Start Date - Not a valid date...', 'End Date - Not a valid date...'). Dates that the date check flags only as outside its supported range (message 2513) are accepted.

**As built today:** If the Custom start date is not a real calendar date in YYYY-MM-DD form (the date service CSUTLDTC returns a severity other than '0000' and a message number other than '2513'), then the system shall show 'Start Date - Not a valid date...', put the cursor on the start month and submit nothing.

#### Acceptance criteria

1. If the Custom start date is not a real calendar date in YYYY-MM-DD form (the date service CSUTLDTC returns a severity other than '0000' and a message number other than '2513'), then the system shall show 'Start Date - Not a valid date...', put the cursor on the start month and submit nothing. (rules TIRC-BR-030)
2. GIVEN Report type: Custom; Start date: 2023-02-30 WHEN the report request screen processes these inputs THEN Message 'Start Date - Not a valid date...' is shown and no job is submitted (TIRC-C03-AC-14; TIRC-BR-030) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 15: TIRC-REQ-F-033 (business rule)

**Business need (TIRC-C03-N-07):** The system shall accept a Custom date only when its month is numeric and not above 12, its day is numeric and not above 31, its year is numeric and it is a real calendar date, telling the user which part or date is wrong ('Start Date - Not a valid date...', 'End Date - Not a valid date...'). Dates that the date check flags only as outside its supported range (message 2513) are accepted.

**As built today:** If the start date is accepted but the Custom end date is not a real calendar date in YYYY-MM-DD form (severity other than '0000' and message number other than '2513'), then the system shall show 'End Date - Not a valid date...', put the cursor on the end month and submit nothing.

#### Acceptance criteria

1. If the start date is accepted but the Custom end date is not a real calendar date in YYYY-MM-DD form (severity other than '0000' and message number other than '2513'), then the system shall show 'End Date - Not a valid date...', put the cursor on the end month and submit nothing. (rules TIRC-BR-031)
2. GIVEN Start date: 2024-01-01; End date: 2024-04-31 WHEN the report request screen processes these inputs THEN Message 'End Date - Not a valid date...' is shown and no job is submitted (TIRC-C03-AC-15; TIRC-BR-031) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 16: TIRC-REQ-F-034 (business rule)

**Business need (TIRC-C03-N-07):** The system shall accept a Custom date only when its month is numeric and not above 12, its day is numeric and not above 31, its year is numeric and it is a real calendar date, telling the user which part or date is wrong ('Start Date - Not a valid date...', 'End Date - Not a valid date...'). Dates that the date check flags only as outside its supported range (message 2513) are accepted.

**As built today:** When the date service answers with message number '2513' (date outside the supported range), the system shall accept that date as valid.

#### Acceptance criteria

1. When the date service answers with message number '2513' (date outside the supported range), the system shall accept that date as valid. (rules TIRC-BR-032)
2. GIVEN Start date: 1500-01-01; Date service message: 2513 WHEN the report request screen processes these inputs THEN The start date is accepted and the request continues (TIRC-C03-AC-16; TIRC-BR-032)

### Requirement 17: TIRC-REQ-F-035 (business rule)

**Business need (TIRC-C03-N-08):** The system shall submit a Custom report for exactly the start and end dates entered, as YYYY-MM-DD, once every date check passes.

**As built today:** When a Custom report request passes every date check, the system shall put the entered start and end dates (YYYY-MM-DD) into the job parameters, name the report 'Custom' and submit the job.

#### Acceptance criteria

1. When a Custom report request passes every date check, the system shall put the entered start and end dates (YYYY-MM-DD) into the job parameters, name the report 'Custom' and submit the job. (rules TIRC-BR-033)
2. GIVEN Report type: Custom; Start date: 2024-01-01; End date: 2024-03-31; Confirm: Y WHEN the report request screen processes these inputs THEN A 'Custom' report job is submitted for 2024-01-01 to 2024-03-31 (TIRC-C03-AC-17; TIRC-BR-033)
