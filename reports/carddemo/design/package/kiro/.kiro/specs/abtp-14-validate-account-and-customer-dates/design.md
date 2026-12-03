# Design: Validate account and customer dates (ABTP-C14)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Checks the Open, Expiry and Reissue dates of an account and the customer's Date of Birth as real calendar dates before an update can be confirmed. It serves account maintenance operators and tells them exactly which part of which date is wrong. It must never let an impossible date (such as 31 April, 30 February or 29 February in a non-leap year) be saved.

Runs as online. Journeys: J02.

## Screens and components

### Update account (S-ACCOUNT-EDIT)

Change an account's status, dates, limits and balances and its customer's personal and contact details; every field is checked, the changes are reviewed against the stored values in a dialog, and then saved as one unit.

Prototype: `ui-reference/index.html#/S-ACCOUNT-EDIT`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Fix these fields | message | Error summary at the top of the form after Review: every failing field listed in screen order, each a link that moves focus to the field, first error first; each field also shows its own message beside it |  |  | ABTP-REQ-F-126 |
| Open date | date | Open date (one date input, YYYY-MM-DD) | Checked as a calendar date (year, month and day each flagged): 'Open Date : Year must be supplied.', 'Open Date must be 4 digit number.', 'Open Date : Century is not valid.' (year must start 19 or 20), 'Open Date : Month must be supplied.', 'Open Date: Month must be a number between 1 and 12.', 'Open Date : Day must be supplied.', 'Open Date:day must be a number between 1 and 31.', 'Open Date:Cannot have 31 days in this month.', 'Open Date:Cannot have 30 days in this month.', 'Open Date:Not a leap year.Cannot have 29 days in this month.', then confirmed by the date service ('Open Date validation error'). |  | ABTP-REQ-F-111, ABTP-REQ-F-112, ABTP-REQ-F-113 |
| Expiry date | date | Expiry date (one date input, YYYY-MM-DD) | The same calendar-date checks as Open date, with messages naming Expiry Date (e.g. 'Expiry Date : Year must be supplied.', 'Expiry Date:Not a leap year.Cannot have 29 days in this month.'). |  | ABTP-REQ-F-111, ABTP-REQ-F-112, ABTP-REQ-F-113 |
| Reissue date | date | Reissue date (one date input, YYYY-MM-DD) | The same calendar-date checks as Open date, with messages naming Reissue Date (e.g. 'Reissue Date : Year must be supplied.', 'Reissue Date:Not a leap year.Cannot have 29 days in this month.'). |  | ABTP-REQ-F-111, ABTP-REQ-F-112, ABTP-REQ-F-113 |
| Date of birth | date | Date of birth (one date input, YYYY-MM-DD) | The same calendar-date checks as Open date, with messages naming Date of Birth (e.g. 'Date of Birth : Year must be supplied.', 'Date of Birth:Not a leap year.Cannot have 29 days in this month.'). Must be earlier than today, otherwise day, month and year are flagged: the date cannot be in the future. |  | ABTP-REQ-F-111, ABTP-REQ-F-112, ABTP-REQ-F-113 |


## Data models

#### CSMSG02Y

File record of COACTUPC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters |  |  |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters |  |  |  |
| ABEND-REASON |  | X(50) | text, 50 characters |  |  |  |
| ABEND-MSG |  | X(72) | text, 72 characters |  |  |  |

#### CVACT01Y

File record of COACTUPC. Source: `app/cpy/CVACT01Y.cpy`.

Record `ACCOUNT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| ACCT-ACTIVE-STATUS |  | X(01) | text, 1 character |  |  |  |
| ACCT-CURR-BAL |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CASH-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-OPEN-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-EXPIRAION-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-REISSUE-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-CURR-CYC-CREDIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CURR-CYC-DEBIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-ADDR-ZIP |  | X(10) | text, 10 characters |  |  |  |
| ACCT-GROUP-ID |  | X(10) | text, 10 characters |  |  |  |
| FILLER |  | X(178) | text, 178 characters |  |  |  |

#### CVACT03Y

File record of COACTUPC. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| FILLER |  | X(14) | text, 14 characters |  |  |  |

#### CVCUS01Y

File record of COACTUPC. Source: `app/cpy/CVCUS01Y.cpy`.

Record `CUSTOMER-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| CUST-FIRST-NAME |  | X(25) | text, 25 characters |  |  |  |
| CUST-MIDDLE-NAME |  | X(25) | text, 25 characters |  |  |  |
| CUST-LAST-NAME |  | X(25) | text, 25 characters |  |  |  |
| CUST-ADDR-LINE-1 |  | X(50) | text, 50 characters |  |  |  |
| CUST-ADDR-LINE-2 |  | X(50) | text, 50 characters |  |  |  |
| CUST-ADDR-LINE-3 |  | X(50) | text, 50 characters |  |  |  |
| CUST-ADDR-STATE-CD |  | X(02) | text, 2 characters |  |  |  |
| CUST-ADDR-COUNTRY-CD |  | X(03) | text, 3 characters |  |  |  |
| CUST-ADDR-ZIP |  | X(10) | text, 10 characters |  |  |  |
| CUST-PHONE-NUM-1 |  | X(15) | text, 15 characters |  |  |  |
| CUST-PHONE-NUM-2 |  | X(15) | text, 15 characters |  |  |  |
| CUST-SSN |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| CUST-GOVT-ISSUED-ID |  | X(20) | text, 20 characters |  |  |  |
| CUST-DOB-YYYY-MM-DD |  | X(10) | text, 10 characters |  |  |  |
| CUST-EFT-ACCOUNT-ID |  | X(10) | text, 10 characters |  |  |  |
| CUST-PRI-CARD-HOLDER-IND |  | X(01) | text, 1 character |  |  |  |
| CUST-FICO-CREDIT-SCORE |  | 9(03) | unsigned integer, 3 digits (zoned decimal) |  |  |  |
| FILLER |  | X(168) | text, 168 characters |  |  |  |

- COCOM01Y (working storage of COACTUPC): see data-contracts.md.
- COTTL01Y (working storage of COACTUPC): see data-contracts.md.
- CSDAT01Y (working storage of COACTUPC): see data-contracts.md.
- CSLKPCDY (working storage of COACTUPC): see data-contracts.md.
- CSMSG01Y (working storage of COACTUPC): see data-contracts.md.
- CSSETATY (working storage of COACTUPC): see data-contracts.md.
- CSSTRPFY (working storage of COACTUPC): see data-contracts.md.
- CSUSR01Y (working storage of COACTUPC): see data-contracts.md.
- CSUTLDPY (working storage of COACTUPC): see data-contracts.md.
- CSUTLDWY (working storage of COACTUPC): see data-contracts.md.
- CVCRD01Y (working storage of COACTUPC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-135 | Validate the four account and customer dates | business rule | WHEN the user has changed account or customer details that are not yet confirmed, THE Account Update screen SHALL check Open Date, Expiry Date, Reissue Date and Date of Birth, in that order, as calendar dates in year-month-day form, naming the date in any error message. | high | app/cbl/COACTUPC.cbl:1462-1470, app/cbl/COACTUPC.cbl:1477-1481, app/cbl/COACTUPC.cbl:1489-1493, app/cbl/COACTUPC.cbl:1502-1506 |
| ABTP-BR-136 | Validate date year and century | business rule | THE Account Update screen SHALL check the year, month and day of a date separately, so each part that fails is marked in error even when an earlier part already failed. | high | app/cbl/COACTUPC.cbl:1462-1470, app/cbl/COACTUPC.cbl:1477-1481, app/cbl/COACTUPC.cbl:1489-1493, app/cbl/COACTUPC.cbl:1502-1506 |
| ABTP-BR-137 | Reject missing date year | business rule | WHEN a date's year is blank, THE Account Update screen SHALL reject it with '<date name> : Year must be supplied.' | high | app/cbl/COACTUPC.cbl:1462-1470, app/cbl/COACTUPC.cbl:1477-1481, app/cbl/COACTUPC.cbl:1489-1493, app/cbl/COACTUPC.cbl:1502-1506 |
| ABTP-BR-138 | Reject non-numeric date year | business rule | WHEN a date's year is not a 4-digit number, THE Account Update screen SHALL reject it with '<date name> must be 4 digit number.' | high | app/cbl/COACTUPC.cbl:1462-1470, app/cbl/COACTUPC.cbl:1477-1481, app/cbl/COACTUPC.cbl:1489-1493, app/cbl/COACTUPC.cbl:1502-1506 |
| ABTP-BR-139 | Restrict date century to 19 or 20 | business rule | WHEN a date's year does not begin with 19 or 20, THE Account Update screen SHALL reject it with '<date name> : Century is not valid.' | high | app/cbl/COACTUPC.cbl:1462-1470, app/cbl/COACTUPC.cbl:1477-1481, app/cbl/COACTUPC.cbl:1489-1493, app/cbl/COACTUPC.cbl:1502-1506 |
| ABTP-BR-140 | Reject missing date month | business rule | WHEN a date's month is blank, THE Account Update screen SHALL reject it with '<date name> : Month must be supplied.' | high | app/cbl/COACTUPC.cbl:1462-1470, app/cbl/COACTUPC.cbl:1477-1481, app/cbl/COACTUPC.cbl:1489-1493, app/cbl/COACTUPC.cbl:1502-1506 |
| ABTP-BR-141 | Reject month outside 1 to 12 | business rule | WHEN a date's month is not a number from 1 to 12, THE Account Update screen SHALL reject it with '<date name>: Month must be a number between 1 and 12.' | high | app/cbl/COACTUPC.cbl:1462-1470, app/cbl/COACTUPC.cbl:1477-1481, app/cbl/COACTUPC.cbl:1489-1493, app/cbl/COACTUPC.cbl:1502-1506 |
| ABTP-BR-142 | Reject missing date day | business rule | WHEN a date's day is blank, THE Account Update screen SHALL reject it with '<date name> : Day must be supplied.' | high | app/cbl/COACTUPC.cbl:1462-1470, app/cbl/COACTUPC.cbl:1477-1481, app/cbl/COACTUPC.cbl:1489-1493, app/cbl/COACTUPC.cbl:1502-1506 |
| ABTP-BR-143 | Reject non-numeric date day | business rule | WHEN a date's day is not a number or is outside 1 to 31, THE Account Update screen SHALL reject it with '<date name>:day must be a number between 1 and 31.'; otherwise the day is accepted. | high | app/cbl/COACTUPC.cbl:1462-1470, app/cbl/COACTUPC.cbl:1477-1481, app/cbl/COACTUPC.cbl:1489-1493, app/cbl/COACTUPC.cbl:1502-1506 |
| ABTP-BR-144 | Reject day 31 in short months | business rule | WHEN a date has day 31 in a month other than 1, 3, 5, 7, 8, 10 or 12, THE Account Update screen SHALL reject it with '<date name>:Cannot have 31 days in this month.', marking day and month in error. | high | app/cbl/COACTUPC.cbl:1462-1470, app/cbl/COACTUPC.cbl:1477-1481, app/cbl/COACTUPC.cbl:1489-1493, app/cbl/COACTUPC.cbl:1502-1506 |
| ABTP-BR-145 | Reject February 30th | business rule | WHEN a date is 30 February, THE Account Update screen SHALL reject it with '<date name>:Cannot have 30 days in this month.', marking day and month in error. | high | app/cbl/COACTUPC.cbl:1462-1470, app/cbl/COACTUPC.cbl:1477-1481, app/cbl/COACTUPC.cbl:1489-1493, app/cbl/COACTUPC.cbl:1502-1506 |
| ABTP-BR-146 | Verify leap year for February 29th | business rule | WHEN a date is 29 February, THE Account Update screen SHALL accept it only in a leap year (a year ending 00 must divide by 400, any other by 4), otherwise reject it with '<date name>:Not a leap year.Cannot have 29 days in this month.' | high | app/cbl/COACTUPC.cbl:1462-1470, app/cbl/COACTUPC.cbl:1477-1481, app/cbl/COACTUPC.cbl:1489-1493, app/cbl/COACTUPC.cbl:1502-1506 |
| ABTP-BR-147 | Stop date check on failed components | business rule | WHEN any part of a date has failed its checks, THE Account Update screen SHALL skip the final date-service check for that date. | high | app/cbl/COACTUPC.cbl:1462-1470, app/cbl/COACTUPC.cbl:1477-1481, app/cbl/COACTUPC.cbl:1489-1493, app/cbl/COACTUPC.cbl:1502-1506 |
| ABTP-BR-148 | Confirm date with date validation service | business rule | WHEN a date passes all year, month and day checks, THE Account Update screen SHALL confirm it with the date service (CSUTLDTC) in format 'YYYYMMDD' and, if the service returns a non-zero severity, record an input error with '<date name> validation error Sev code: <severity> Message code: <code>'. | high | app/cbl/COACTUPC.cbl:1462-1470, app/cbl/COACTUPC.cbl:1477-1481, app/cbl/COACTUPC.cbl:1489-1493, app/cbl/COACTUPC.cbl:1502-1506 |
| ABTP-BR-149 | Confirm date with date validation service | error handling | WHEN the date service rejects a date, THE Account Update screen SHALL still end with that date's year, month and day marked valid, so only the overall input error and the message show the failure. | high | app/cbl/COACTUPC.cbl:1462-1470, app/cbl/COACTUPC.cbl:1477-1481, app/cbl/COACTUPC.cbl:1489-1493, app/cbl/COACTUPC.cbl:1502-1506 |
| ABTP-BR-150 | Reject missing date year | formatting | WHEN a date has already failed a check, THE Account Update screen SHALL keep the first error message already raised on the screen and not replace it with this date's message. | high | app/cbl/COACTUPC.cbl:1462-1470, app/cbl/COACTUPC.cbl:1477-1481, app/cbl/COACTUPC.cbl:1489-1493, app/cbl/COACTUPC.cbl:1502-1506 |

### Worked examples

- ABTP-BR-135: changes = none → No date is checked.
- ABTP-BR-139: Expiry Date = 2030-01-15 → Year accepted.
- ABTP-BR-143: Open Date day = AB → Rejected with the same message.
- ABTP-BR-143: Open Date day = 15 → Day accepted.
- ABTP-BR-146: Date of Birth = 2000-02-29 → Accepted by this check.
- ABTP-BR-147: Reissue Date = 2024-13-01 → Month error raised; the date service is not called.
- ABTP-BR-148: Open Date = 2023-05-15; date service severity = 0 → Date accepted.
- ABTP-BR-149: Date of Birth = passes own checks, date service severity non-zero → Input error and service message raised, but the Date of Birth parts are marked valid and the birth-date-in-future check still runs.

## Decision tables

#### Day-in-month checks

| Month | Day | Leap year | Result | Rule |
|---|---|---|---|---|
| other than 1, 3, 5, 7, 8, 10 or 12 | 31 | any | Reject: '<date name>:Cannot have 31 days in this month.'; day and month in error | ABTP-BR-144 |
| 2 (February) | 30 | any | Reject: '<date name>:Cannot have 30 days in this month.'; day and month in error | ABTP-BR-145 |
| 2 (February) | 29 | Yes | Accept | ABTP-BR-146 |
| 2 (February) | 29 | No | Reject: '<date name>:Not a leap year.Cannot have 29 days in this month.' | ABTP-BR-146 |
| 1 to 12 | 1 to 31, not rejected above | any | Confirm with the date service (CSUTLDTC) | ABTP-BR-148 |

#### Year checks

| Year blank | Year is a 4-digit number | Year begins with 19 or 20 | Result | Rule |
|---|---|---|---|---|
| Yes | - | - | Reject: '<date name> : Year must be supplied.' | ABTP-BR-137 |
| No | No | - | Reject: '<date name> must be 4 digit number.' | ABTP-BR-138 |
| No | Yes | No | Reject: '<date name> : Century is not valid.' | ABTP-BR-139 |


## Design notes

None.

## Open questions

- SME-064: When the date-checking service reports that an entered date is wrong, should the date count as invalid? Today the old system flags an input error but still marks the date valid, and this decides whether the 'date of birth is not in the future' check runs. (Product owner) On ABTP-BR-135, ABTP-BR-144, ABTP-BR-145, ABTP-BR-146, ABTP-BR-150, ABTP-BR-147, ABTP-BR-148, ABTP-BR-149, ABTP-BR-138, ABTP-BR-139, ABTP-BR-141, ABTP-BR-142, ABTP-BR-143.
- SME-065: Should the system accept dates outside 1900–2099? Today only years starting with 19 or 20 are accepted. (Product owner) On ABTP-BR-135, ABTP-BR-145, ABTP-BR-146, ABTP-BR-150, ABTP-BR-147, ABTP-BR-148, ABTP-BR-149, ABTP-BR-138, ABTP-BR-139, ABTP-BR-141, ABTP-BR-142, ABTP-BR-143.
- SME-066: When a month is entered, should the system first check that it is a number and only then check that it is between 1 and 12? Today the range check runs first. (Product owner) On ABTP-BR-135, ABTP-BR-145, ABTP-BR-146, ABTP-BR-150, ABTP-BR-147, ABTP-BR-148, ABTP-BR-149, ABTP-BR-138, ABTP-BR-139, ABTP-BR-141, ABTP-BR-142, ABTP-BR-143.
- DEF-042: Is this intended? When the date service (CSUTLDTC) rejects a date, the code jumps to the exit of that check and falls into the statement that marks the whole date valid, undoing the year/month/day error flags (so the field is not flagged and, for Date of Birth, the future-date check still runs). Separately, the 29 February leap-year division runs even when the year is non-numeric, which can cause a data exception. (Subject-matter expert) On ABTP-BR-135, ABTP-BR-144, ABTP-BR-145, ABTP-BR-146, ABTP-BR-150, ABTP-BR-147, ABTP-BR-148, ABTP-BR-149, ABTP-BR-138, ABTP-BR-139, ABTP-BR-141, ABTP-BR-142, ABTP-BR-143.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (17 in all).