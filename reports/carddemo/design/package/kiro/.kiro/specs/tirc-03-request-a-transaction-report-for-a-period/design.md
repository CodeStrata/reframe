# Design: Request a transaction report for a period (TIRC-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Signed-on users ask for a Monthly, Yearly or Custom date-range transaction report from the Transaction reports screen. The screen works out the period and checks custom dates before the request goes on to confirmation. It must never pass on an empty, invalid or non-calendar date range.

Runs as online. Journeys: J06.

## Screens and components

### Transaction reports (S-REPORT-REQUEST)

Submit a monthly, yearly or custom date-range transaction report for printing, confirmed in a dialog.

Prototype: `ui-reference/index.html#/S-REPORT-REQUEST`. Replaces the legacy screens CORPT0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Report period | radio | Monthly (current month) / Yearly (current year) / Custom date range | One must be chosen: 'Select a report type to print report...' |  | TIRC-REQ-F-020, TIRC-REQ-F-024, TIRC-REQ-F-025 |
| Start date | date | Shown and required only for Custom; YYYY-MM-DD | Required for Custom: each missing part is reported ('Start Date - Month can NOT be empty...', likewise Day and Year). Month 1-12, day 1-31, numeric year: 'Start Date - Not a valid Month...', likewise Day and Year. Real calendar date: 'Start Date - Not a valid date...' |  | TIRC-REQ-F-029, TIRC-REQ-F-030, TIRC-REQ-F-031 |
| End date | date | Shown and required only for Custom; YYYY-MM-DD | Required for Custom: each missing part is reported ('End Date - Month can NOT be empty...', likewise Day and Year). Month 1-12, day 1-31, numeric year: 'End Date - Not a valid Month...', likewise Day and Year. Real calendar date: 'End Date - Not a valid date...' |  | TIRC-REQ-F-029, TIRC-REQ-F-033 |
| Submit report | button | Checks the choice and dates, then opens the confirmation dialog |  |  | TIRC-REQ-F-021 |
| Result | message | Success (green, icon and text): '<period> report submitted for printing ...'. Failure: 'Unable to Write TDQ (JOBS)...'. Other keys do nothing (no 'Invalid key pressed' message) |  |  | TIRC-REQ-F-023 |
| Submit | button | Submits the transaction report job with the period start and end dates |  |  | TIRC-REQ-F-035 |

### Application header and navigation (S-APP-SHELL)

New shared frame shown once around every screen: the application title, today's date and time, the signed-on user and the main navigation. Replaces the transaction, program, title, date and time fields every legacy screen repeated and the F3 return to the main menu.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Signed in as | display | Signed-on user ID with a Sign out link; a screen opened without a session goes to sign-on |  |  | TIRC-REQ-F-019 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TIRC-BR-019 Report screen entry, exit and key handling: an exit key.
- TIRC-BR-020 Report screen entry, exit and key handling: an unsupported key.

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
| TIRC-BR-017 | Report screen entry, exit and key handling | business rule | WHEN the transaction report program is started without a session (no communication area), THE transaction report screen SHALL transfer control to the sign-on program (COSGN00C). | medium | app/cbl/CORPT00C.cbl:172-202, app/cbl/CORPT00C.cbl:538-551, app/cpy/CSMSG01Y.cpy:20-21 |
| TIRC-BR-018 | Report screen entry, exit and key handling | formatting | WHEN the user first arrives at the transaction report screen in a session, THE transaction report screen SHALL show an empty request screen with the cursor on Monthly. | medium | app/cbl/CORPT00C.cbl:172-202, app/cbl/CORPT00C.cbl:538-551, app/cpy/CSMSG01Y.cpy:20-21 |
| TIRC-BR-019 | Report screen entry, exit and key handling | legacy interaction | WHEN the user presses Enter, THE transaction report screen SHALL process the report request; WHEN the user presses PF3, it SHALL return to the main menu (COMEN01C). | medium | app/cbl/CORPT00C.cbl:172-202, app/cbl/CORPT00C.cbl:538-551, app/cpy/CSMSG01Y.cpy:20-21 |
| TIRC-BR-020 | Report screen entry, exit and key handling | legacy interaction | WHEN the user presses any key other than Enter or PF3, THE transaction report screen SHALL redisplay with the message 'Invalid key pressed. Please see below...' and the cursor on Monthly. | medium | app/cbl/CORPT00C.cbl:172-202, app/cbl/CORPT00C.cbl:538-551, app/cpy/CSMSG01Y.cpy:20-21 |
| TIRC-BR-021 | Report type selection and precedence | business rule | WHEN the user presses Enter on the transaction report screen, THE transaction report request SHALL prepare a Monthly report if Monthly is filled in, otherwise a Yearly report if Yearly is filled in, otherwise a Custom date-range report if Custom is filled in. | high | app/cbl/CORPT00C.cbl:210-212, app/cbl/CORPT00C.cbl:239, app/cbl/CORPT00C.cbl:256, app/cbl/CORPT00C.cbl:437-443 |
| TIRC-BR-022 | Require a report type selection | business rule | WHEN Monthly, Yearly and Custom are all blank, THE transaction report request SHALL redisplay the screen with the message 'Select a report type to print report...', put the cursor on Monthly and submit nothing. | high | app/cbl/CORPT00C.cbl:210-212, app/cbl/CORPT00C.cbl:239, app/cbl/CORPT00C.cbl:256, app/cbl/CORPT00C.cbl:437-443 |
| TIRC-BR-023 | Compute monthly report period | business rule | WHEN the user requests a Monthly report (the Monthly field is not blank), THE transaction report request SHALL name the report 'Monthly' and set the period from the first day to the last day of the current calendar month, the last day being the day before the first of the next month (in December, 31 December). | high | app/cbl/CORPT00C.cbl:212-238, app/cbl/CORPT00C.cbl:462-508, app/cbl/CORPT00C.cbl:444-454, app/cpy/CSDAT01Y.cpy:18-23 |
| TIRC-BR-024 | Compute yearly report period | business rule | WHEN the user requests a Yearly report (Monthly is blank and Yearly is not blank), THE transaction report request SHALL name the report 'Yearly' and set the period from 1 January to 31 December of the current year. | high | app/cbl/CORPT00C.cbl:239-255, app/cbl/CORPT00C.cbl:462-508 |
| TIRC-BR-025 | Compute monthly report period | design note | WHEN a Monthly report period has been set, THE transaction report request SHALL place the start and end dates (YYYY-MM-DD) into the report job's date parameters and go on to confirmation and job submission. | high | app/cbl/CORPT00C.cbl:212-238, app/cbl/CORPT00C.cbl:462-508, app/cbl/CORPT00C.cbl:444-454, app/cpy/CSDAT01Y.cpy:18-23 |
| TIRC-BR-026 | Compute yearly report period | design note | WHEN a Yearly report period has been set, THE transaction report request SHALL place the start and end dates (YYYY-MM-DD) into the report job's date parameters and go on to confirmation and job submission. | high | app/cbl/CORPT00C.cbl:239-255, app/cbl/CORPT00C.cbl:462-508 |
| TIRC-BR-027 | Require all custom date parts | business rule | WHILE the custom option (`CUSTOMI`) is selected and the monthly and yearly options are empty, WHEN any of start month, start day, start year, end month, end day or end year is blank, THE Custom Report Date Validation SHALL redisplay the screen with the empty-field message for the first missing part and the cursor on that field, then return | medium | app/cbl/CORPT00C.cbl:256,258-262,264-269,271-276,278-283,285-290,292-297,299-303, app/cbl/CORPT00C.cbl:256-303 |
| TIRC-BR-028 | Normalize custom date parts to numbers | design note | WHEN a Custom report is requested and all six start and end date parts are filled in, THE custom report date validation SHALL convert each part to its numeric value and store it back on the screen as a two-digit month or day and a four-digit year before checking it. | medium | app/cbl/CORPT00C.cbl:258-301, app/cbl/CORPT00C.cbl:305-327, app/cbl/CORPT00C.cbl:580 |
| TIRC-BR-029 | Validate custom date part ranges | business rule | IF a custom month is non-numeric or above '12', a day is non-numeric or above '31', or a year is non-numeric, THEN THE Custom Report Date Validation SHALL redisplay the screen with the matching not-valid message and the cursor on the offending field, then return | medium | app/cbl/CORPT00C.cbl:329-332,334-336,338-341,343-345,347-349,351-353,355-358,360-362,364-367,369-371,373-375,377-379, app/cbl/CORPT00C.cbl:305-379 |
| TIRC-BR-030 | Validate custom start date on calendar | business rule | WHEN the Custom start date is not a real calendar date in YYYY-MM-DD form (date service CSUTLDTC returns a severity other than '0000' and a message number other than '2513'), THE report request screen SHALL show 'Start Date - Not a valid date...', put the cursor on the start month and submit nothing. | high | app/cbl/CORPT00C.cbl:381-426, app/cbl/CSUTLDTC.cbl:116-124, app/cbl/CSUTLDTC.cbl:60-70 |
| TIRC-BR-031 | Validate custom end date on calendar | business rule | WHEN the start date is accepted but the Custom end date is not a real calendar date in YYYY-MM-DD form (severity other than '0000' and message number other than '2513'), THE report request screen SHALL show 'End Date - Not a valid date...', put the cursor on the end month and submit nothing. | high | app/cbl/CORPT00C.cbl:381-426, app/cbl/CSUTLDTC.cbl:116-124, app/cbl/CSUTLDTC.cbl:60-70 |
| TIRC-BR-032 | Validate custom start date on calendar | business rule | WHEN the date service answers with message number '2513' (date outside the supported range), THE report request screen SHALL accept that date as valid. | high | app/cbl/CORPT00C.cbl:381-426, app/cbl/CSUTLDTC.cbl:116-124, app/cbl/CSUTLDTC.cbl:60-70 |
| TIRC-BR-033 | Prepare custom report job parameters | business rule | WHEN a Custom report request passes every date check, THE report request screen SHALL put the entered start and end dates (YYYY-MM-DD) into the job parameters, name the report 'Custom' and submit the job. | high | app/cbl/CORPT00C.cbl:81-127, app/cbl/CORPT00C.cbl:429-436, app/cbl/CORPT00C.cbl:445-456, app/cbl/CORPT00C.cbl:496-510 |

### Worked examples

- TIRC-BR-017: Session data = none (transaction CR00 entered directly) → The user is sent to the sign-on screen COSGN00C
- TIRC-BR-018: Arrived from = main menu option 9 'Transaction Reports' → The empty report request screen is shown with the cursor on Monthly
- TIRC-BR-019: Key pressed = PF3 → Control returns to the main menu COMEN01C
- TIRC-BR-019: Key pressed = Enter; Monthly = X → The Monthly report request is processed
- TIRC-BR-020: Key pressed = PF5 → 'Invalid key pressed. Please see below...' is shown
- TIRC-BR-021: Monthly = X; Yearly = X → A Monthly report is prepared; Yearly is ignored
- TIRC-BR-021: Monthly = (blank); Yearly = (blank); Custom = X → A Custom date-range report is prepared from the entered dates
- TIRC-BR-022: Monthly = (blank); Yearly = (blank); Custom = (blank) → 'Select a report type to print report...' is shown and no job is submitted
- TIRC-BR-023: Today's date = 2024-02-15; Monthly = X → Report 'Monthly', start date 2024-02-01, end date 2024-02-29
- TIRC-BR-023: Today's date = 2024-12-10; Monthly = X → Report 'Monthly', start date 2024-12-01, end date 2024-12-31
- TIRC-BR-024: Today's date = 2024-06-20; Monthly = (blank); Yearly = X → Report 'Yearly', start date 2024-01-01, end date 2024-12-31
- TIRC-BR-027: Custom option = selected; Start month = (blank); Start day = 01; Start year = 2026 → The screen is redisplayed with 'Start Date - Month can NOT be empty...' and the cursor on the start month
- TIRC-BR-027: Custom option = selected; Start date = 01/01/2026; End month = 12; End day = (blank); End year = 2026 → The screen is redisplayed with 'End Date - Day can NOT be empty...' and the cursor on the end day
- TIRC-BR-029: Custom option = selected; Start month = 13; Start day = 01; Start year = 2026 → The screen is redisplayed with 'Start Date - Not a valid Month...' and the cursor on the start month
- TIRC-BR-029: Custom option = selected; Start date = 01/01/2026; End month = 12; End day = 32; End year = 2026 → The screen is redisplayed with 'End Date - Not a valid Day...' and the cursor on the end day
- TIRC-BR-029: Custom option = selected; Start year = 20AB; Start month = 01; Start day = 01 → The screen is redisplayed with 'Start Date - Not a valid Year...' and the cursor on the start year
- TIRC-BR-030: Report type = Custom; Start date = 2023-02-30 → Message 'Start Date - Not a valid date...' is shown and no job is submitted
- TIRC-BR-031: Start date = 2024-01-01; End date = 2024-04-31 → Message 'End Date - Not a valid date...' is shown and no job is submitted
- TIRC-BR-032: Start date = 1500-01-01; Date service message = 2513 → The start date is accepted and the request continues
- TIRC-BR-033: Report type = Custom; Start date = 2024-01-01; End date = 2024-03-31; Confirm = Y → A 'Custom' report job is submitted for 2024-01-01 to 2024-03-31

## Decision tables

#### Report type selection on Enter

| Monthly filled in | Yearly filled in | Custom filled in | Report prepared | Rule |
|---|---|---|---|---|
| Yes | Any | Any | Monthly report: first to last day of the current calendar month | TIRC-BR-023 |
| No | Yes | Any | Yearly report: 1 January to 31 December of the current year | TIRC-BR-024 |
| No | No | Yes | Custom date-range report | TIRC-BR-021 |
| No | No | No | Show 'Select a report type to print report...', cursor on Monthly, submit nothing | TIRC-BR-022 |

#### Custom date checks

| All six date parts filled | Parts numeric and in range (month ≤ 12, day ≤ 31) | Start date check result | End date check result | Custom request result | Rule |
|---|---|---|---|---|---|
| No | - | - | - | Empty-field message for the first missing part, cursor on that field | TIRC-BR-027 |
| Yes | No | - | - | Matching not-valid message, cursor on the offending field | TIRC-BR-029 |
| Yes | Yes | Not valid (severity not '0000', message not '2513') | - | 'Start Date - Not a valid date...', cursor on start month, submit nothing | TIRC-BR-030 |
| Yes | Yes | Valid or message '2513' | Not valid (severity not '0000', message not '2513') | 'End Date - Not a valid date...', cursor on end month, submit nothing | TIRC-BR-031 |
| Yes | Yes | Message '2513' | Message '2513' | Date accepted as valid | TIRC-BR-032 |
| Yes | Yes | Valid or message '2513' | Valid or message '2513' | Dates put into job parameters, report named 'Custom', job submitted | TIRC-BR-033 |
| Yes | Yes | Valid | Valid with end date before start date | **Gap:** No rule checks that the Custom end date is on or after the start date. | |


## Design notes

- TIRC-BR-025: Pass the computed Monthly start and end dates (YYYY-MM-DD) as parameters of the report request that goes to confirmation and is then queued as the report job.
- TIRC-BR-026: Pass the computed Yearly start and end dates (YYYY-MM-DD) as parameters of the report request that goes to confirmation and is then queued as the report job.
- TIRC-BR-028: Normalise the custom date parts to numbers before validation, and show them back as two-digit month and day and four-digit year. Typed date inputs that parse to integers do this.

## Open questions

- SME-146: For a custom-date transaction report: dates that the date service flags with message 2513 (outside its supported range) are accepted anyway, and nothing checks that the start date is on or before the end date. What does 2513 mean for the business, should such dates still be accepted, and should the new system require the start date to be on or before the end date? (Business analyst / Card operations SME) On TIRC-BR-029, TIRC-BR-027, TIRC-BR-028, TIRC-BR-025, TIRC-BR-026, TIRC-BR-022, TIRC-BR-031, TIRC-BR-032, TIRC-BR-033.
- SME-147: Report job submission stops after 1000 lines. Is that a real business limit, or a legacy buffer size that need not be kept? (Architecture team) On TIRC-BR-029, TIRC-BR-027, TIRC-BR-028, TIRC-BR-025, TIRC-BR-026, TIRC-BR-022, TIRC-BR-032, TIRC-BR-033.
- SME-148: The monthly report covers the current calendar month, from the 1st of this month up to the start of next month. Reviewers disagreed on whether this rule is critical or costly if wrong. Please confirm the rule and how critical it is. (Business owner) On TIRC-BR-025.
- SME-149: Custom report date parts such as '-5' or '112' are converted to whole numbers before the range check rather than rejected. Should non-integer or out-of-range entries be rejected outright? (Card operations SME) On TIRC-BR-029.
- SME-151: A report request is submitted as a batch job (TRNRPT00) carrying the start and end dates. Reviewers disagreed on whether this rule is critical or costly if wrong. Please confirm the rule and how critical it is. (Business owner) On TIRC-BR-033.
- DEF-055: Confirm this is deliberate: Message 2513 means the date is outside the supported range (before 15 Oct 1582), yet it is accepted as valid, so years such as 0001 or 1500 pass and are sent to the report job. (Subject-matter expert) On TIRC-BR-031, TIRC-BR-032.
- DEF-097: Is this intended? If a queue write fails partway through, the lines already written to 'JOBS' are not removed, so an incomplete job may be left on the queue while the user sees only 'Unable to Write TDQ (JOBS)...'. (Subject-matter expert) On TIRC-BR-033.
- DEF-127: Is this intended? The parts are converted to numbers before the 'Not a valid Month/Day/Year' numeric checks. Letters therefore become a number (typically 0) instead of being rejected as non-numeric, and values too long for the field are cut off (for example a month of '123' becomes '23'). This leaves the IS NOT NUMERIC checks nearly unreachable, and bad entries are caught only later by the date-validity call, if at all. (Subject-matter expert) On TIRC-BR-028.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (20 in all).