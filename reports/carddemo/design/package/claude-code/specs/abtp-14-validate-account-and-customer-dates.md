# Validate account and customer dates (ABTP-C14)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk medium

## Introduction

Checks the Open, Expiry and Reissue dates of an account and the customer's Date of Birth as real calendar dates before an update can be confirmed. It serves account maintenance operators and tells them exactly which part of which date is wrong. It must never let an impossible date (such as 31 April, 30 February or 29 February in a non-leap year) be saved.

**User story:** As an account maintenance operator, I want the open, expiry, reissue and birth dates I enter to be checked as real calendar dates, so that no impossible date is saved to the account or customer.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C14-N-01**: The system shall check Open Date, Expiry Date, Reissue Date and Date of Birth, in that order, as year-month-day calendar dates whenever account or customer changes are not yet confirmed, naming the date in every message. (restates ABTP-REQ-F-111)
- **ABTP-C14-N-02**: The system shall check a date's year, month and day separately and mark every failing part in error, even when an earlier part already failed. (restates ABTP-REQ-F-112)
- **ABTP-C14-N-03**: The system shall require a 4-digit year beginning 19 or 20, rejecting it with '<date name> : Year must be supplied.', '<date name> must be 4 digit number.' or '<date name> : Century is not valid.' (restates ABTP-REQ-F-113, ABTP-REQ-F-114, ABTP-REQ-F-115)
- **ABTP-C14-N-04**: The system shall require a month from 1 to 12 and a day from 1 to 31, rejecting them with '<date name> : Month must be supplied.', '<date name>: Month must be a number between 1 and 12.', '<date name> : Day must be supplied.' or '<date name>:day must be a number between 1 and 31.' (restates ABTP-REQ-F-116, ABTP-REQ-F-117, ABTP-REQ-F-118, ABTP-REQ-F-119)
- **ABTP-C14-N-05**: The system shall reject days that do not exist in the month: day 31 outside months 1, 3, 5, 7, 8, 10 and 12 ('<date name>:Cannot have 31 days in this month.'), 30 February ('<date name>:Cannot have 30 days in this month.') and 29 February outside a leap year ('<date name>:Not a leap year.Cannot have 29 days in this month.'), where a year ending 00 is a leap year only if it divides by 400 and any other year if it divides by 4. (restates ABTP-REQ-F-120, ABTP-REQ-F-121, ABTP-REQ-F-122)
- **ABTP-C14-N-06**: The system shall confirm each date that passes its part checks with the standard date service in YYYYMMDD form, and reject a date the service refuses with '<date name> validation error Sev code: <severity> Message code: <code>', leaving its year, month and day marked valid; a date with a failed part is not sent to the service. (restates ABTP-REQ-F-123, ABTP-REQ-F-124, ABTP-REQ-F-125)
- **ABTP-C14-N-07**: The system shall keep the first error message already raised on the screen rather than replace it with a later date's message. (restates ABTP-REQ-F-126)

## Requirements

### Requirement 1: ABTP-REQ-F-111 (business rule)

**Business need (ABTP-C14-N-01):** The system shall check Open Date, Expiry Date, Reissue Date and Date of Birth, in that order, as year-month-day calendar dates whenever account or customer changes are not yet confirmed, naming the date in every message.

**As built today:** While the user has changed account or customer details that are not yet confirmed, the system shall check Open Date, Expiry Date, Reissue Date and Date of Birth, in that order, as calendar dates in year-month-day form, naming the date in any error message.

#### Acceptance criteria

1. While the user has changed account or customer details that are not yet confirmed, the system shall check Open Date, Expiry Date, Reissue Date and Date of Birth, in that order, as calendar dates in year-month-day form, naming the date in any error message. (rules ABTP-BR-135)
2. GIVEN changes: none WHEN the Account Update screen processes these inputs THEN No date is checked. (ABTP-C14-AC-01; ABTP-BR-135)

### Requirement 2: ABTP-REQ-F-112 (business rule)

**Business need (ABTP-C14-N-02):** The system shall check a date's year, month and day separately and mark every failing part in error, even when an earlier part already failed.

**As built today:** The system shall check the year, month and day of a date separately, so each part that fails is marked in error even when an earlier part already failed.

#### Acceptance criteria

1. The system shall check the year, month and day of a date separately, so each part that fails is marked in error even when an earlier part already failed. (rules ABTP-BR-136)
2. GIVEN A changed account with Open Date year 'AB12' and month '13' WHEN The dates are validated THEN Both the Open Date year and the Open Date month are marked in error (ABTP-C14-AC-09; ABTP-BR-136)

### Requirement 3: ABTP-REQ-F-113 (business rule)

**Business need (ABTP-C14-N-03):** The system shall require a 4-digit year beginning 19 or 20, rejecting it with '<date name> : Year must be supplied.', '<date name> must be 4 digit number.' or '<date name> : Century is not valid.'

**As built today:** If a date's year is blank, then the system shall reject it with '<date name> : Year must be supplied.'

#### Acceptance criteria

1. If a date's year is blank, then the system shall reject it with '<date name> : Year must be supplied.' (rules ABTP-BR-137)
2. GIVEN A changed account with a blank Open Date year and no earlier error WHEN The dates are validated THEN The change is rejected with 'Open Date : Year must be supplied.' (ABTP-C14-AC-10; ABTP-BR-137)

### Requirement 4: ABTP-REQ-F-114 (business rule)

**Business need (ABTP-C14-N-03):** The system shall require a 4-digit year beginning 19 or 20, rejecting it with '<date name> : Year must be supplied.', '<date name> must be 4 digit number.' or '<date name> : Century is not valid.'

**As built today:** If a date's year is not a 4-digit number, then the system shall reject it with '<date name> must be 4 digit number.'

#### Acceptance criteria

1. If a date's year is not a 4-digit number, then the system shall reject it with '<date name> must be 4 digit number.' (rules ABTP-BR-138)
2. GIVEN A changed account with Expiry Date year '20A5' and no earlier error WHEN The dates are validated THEN The change is rejected with 'Expiry Date must be 4 digit number.' (ABTP-C14-AC-11; ABTP-BR-138)

### Requirement 5: ABTP-REQ-F-115 (business rule)

**Business need (ABTP-C14-N-03):** The system shall require a 4-digit year beginning 19 or 20, rejecting it with '<date name> : Year must be supplied.', '<date name> must be 4 digit number.' or '<date name> : Century is not valid.'

**As built today:** If a date's year does not begin with 19 or 20, then the system shall reject it with '<date name> : Century is not valid.'

#### Acceptance criteria

1. If a date's year does not begin with 19 or 20, then the system shall reject it with '<date name> : Century is not valid.' (rules ABTP-BR-139)
2. GIVEN Expiry Date: 2030-01-15 WHEN the Account Update screen processes these inputs THEN Year accepted. (ABTP-C14-AC-02; ABTP-BR-139)

### Requirement 6: ABTP-REQ-F-116 (business rule)

**Business need (ABTP-C14-N-04):** The system shall require a month from 1 to 12 and a day from 1 to 31, rejecting them with '<date name> : Month must be supplied.', '<date name>: Month must be a number between 1 and 12.', '<date name> : Day must be supplied.' or '<date name>:day must be a number between 1 and 31.'

**As built today:** If a date's month is blank, then the system shall reject it with '<date name> : Month must be supplied.'

#### Acceptance criteria

1. If a date's month is blank, then the system shall reject it with '<date name> : Month must be supplied.' (rules ABTP-BR-140)
2. GIVEN A changed account with Reissue Date year 2024 and a blank month, and no earlier error WHEN The dates are validated THEN The change is rejected with 'Reissue Date : Month must be supplied.' (ABTP-C14-AC-12; ABTP-BR-140)

### Requirement 7: ABTP-REQ-F-117 (business rule)

**Business need (ABTP-C14-N-04):** The system shall require a month from 1 to 12 and a day from 1 to 31, rejecting them with '<date name> : Month must be supplied.', '<date name>: Month must be a number between 1 and 12.', '<date name> : Day must be supplied.' or '<date name>:day must be a number between 1 and 31.'

**As built today:** If a date's month is not a number from 1 to 12, then the system shall reject it with '<date name>: Month must be a number between 1 and 12.'

#### Acceptance criteria

1. If a date's month is not a number from 1 to 12, then the system shall reject it with '<date name>: Month must be a number between 1 and 12.' (rules ABTP-BR-141)
2. GIVEN A changed account with Open Date month '13' and no earlier error WHEN The dates are validated THEN The change is rejected with 'Open Date: Month must be a number between 1 and 12.' (ABTP-C14-AC-13; ABTP-BR-141)

### Requirement 8: ABTP-REQ-F-118 (business rule)

**Business need (ABTP-C14-N-04):** The system shall require a month from 1 to 12 and a day from 1 to 31, rejecting them with '<date name> : Month must be supplied.', '<date name>: Month must be a number between 1 and 12.', '<date name> : Day must be supplied.' or '<date name>:day must be a number between 1 and 31.'

**As built today:** If a date's day is blank, then the system shall reject it with '<date name> : Day must be supplied.'

#### Acceptance criteria

1. If a date's day is blank, then the system shall reject it with '<date name> : Day must be supplied.' (rules ABTP-BR-142)
2. GIVEN A changed customer with Date of Birth year 1980, month 05 and a blank day, and no earlier error WHEN The dates are validated THEN The change is rejected with 'Date of Birth : Day must be supplied.' (ABTP-C14-AC-14; ABTP-BR-142)

### Requirement 9: ABTP-REQ-F-119 (business rule)

**Business need (ABTP-C14-N-04):** The system shall require a month from 1 to 12 and a day from 1 to 31, rejecting them with '<date name> : Month must be supplied.', '<date name>: Month must be a number between 1 and 12.', '<date name> : Day must be supplied.' or '<date name>:day must be a number between 1 and 31.'

**As built today:** If a date's day is not a number or is outside 1 to 31, then the system shall reject it with '<date name>:day must be a number between 1 and 31.', and otherwise accept the day.

#### Acceptance criteria

1. If a date's day is not a number or is outside 1 to 31, then the system shall reject it with '<date name>:day must be a number between 1 and 31.', and otherwise accept the day. (rules ABTP-BR-143)
2. GIVEN Open Date day: AB WHEN the Account Update screen processes these inputs THEN Rejected with the same message. (ABTP-C14-AC-03; ABTP-BR-143)
3. GIVEN Open Date day: 15 WHEN the Account Update screen processes these inputs THEN Day accepted. (ABTP-C14-AC-04; ABTP-BR-143)

### Requirement 10: ABTP-REQ-F-120 (business rule)

**Business need (ABTP-C14-N-05):** The system shall reject days that do not exist in the month: day 31 outside months 1, 3, 5, 7, 8, 10 and 12 ('<date name>:Cannot have 31 days in this month.'), 30 February ('<date name>:Cannot have 30 days in this month.') and 29 February outside a leap year ('<date name>:Not a leap year.Cannot have 29 days in this month.'), where a year ending 00 is a leap year only if it divides by 400 and any other year if it divides by 4.

**As built today:** If a date has day 31 in a month other than 1, 3, 5, 7, 8, 10 or 12, then the system shall reject it with '<date name>:Cannot have 31 days in this month.', marking day and month in error.

#### Acceptance criteria

1. If a date has day 31 in a month other than 1, 3, 5, 7, 8, 10 or 12, then the system shall reject it with '<date name>:Cannot have 31 days in this month.', marking day and month in error. (rules ABTP-BR-144)
2. GIVEN A changed account with Open Date 2023-04-31 and no earlier error WHEN The dates are validated THEN The change is rejected with 'Open Date:Cannot have 31 days in this month.' and both the day and the month are marked in error (ABTP-C14-AC-15; ABTP-BR-144)

### Requirement 11: ABTP-REQ-F-121 (business rule)

**Business need (ABTP-C14-N-05):** The system shall reject days that do not exist in the month: day 31 outside months 1, 3, 5, 7, 8, 10 and 12 ('<date name>:Cannot have 31 days in this month.'), 30 February ('<date name>:Cannot have 30 days in this month.') and 29 February outside a leap year ('<date name>:Not a leap year.Cannot have 29 days in this month.'), where a year ending 00 is a leap year only if it divides by 400 and any other year if it divides by 4.

**As built today:** If a date is 30 February, then the system shall reject it with '<date name>:Cannot have 30 days in this month.', marking day and month in error.

#### Acceptance criteria

1. If a date is 30 February, then the system shall reject it with '<date name>:Cannot have 30 days in this month.', marking day and month in error. (rules ABTP-BR-145)
2. GIVEN A changed account with Expiry Date 2025-02-30 and no earlier error WHEN The dates are validated THEN The change is rejected with 'Expiry Date:Cannot have 30 days in this month.' and both the day and the month are marked in error (ABTP-C14-AC-16; ABTP-BR-145)

### Requirement 12: ABTP-REQ-F-122 (business rule)

**Business need (ABTP-C14-N-05):** The system shall reject days that do not exist in the month: day 31 outside months 1, 3, 5, 7, 8, 10 and 12 ('<date name>:Cannot have 31 days in this month.'), 30 February ('<date name>:Cannot have 30 days in this month.') and 29 February outside a leap year ('<date name>:Not a leap year.Cannot have 29 days in this month.'), where a year ending 00 is a leap year only if it divides by 400 and any other year if it divides by 4.

**As built today:** When a date is 29 February, the system shall accept it only in a leap year (a year ending 00 must divide by 400, any other by 4), and otherwise reject it with '<date name>:Not a leap year.Cannot have 29 days in this month.'

#### Acceptance criteria

1. When a date is 29 February, the system shall accept it only in a leap year (a year ending 00 must divide by 400, any other by 4), and otherwise reject it with '<date name>:Not a leap year.Cannot have 29 days in this month.' (rules ABTP-BR-146)
2. GIVEN Date of Birth: 2000-02-29 WHEN the Account Update screen processes these inputs THEN Accepted by this check. (ABTP-C14-AC-05; ABTP-BR-146)

### Requirement 13: ABTP-REQ-F-123 (business rule)

**Business need (ABTP-C14-N-06):** The system shall confirm each date that passes its part checks with the standard date service in YYYYMMDD form, and reject a date the service refuses with '<date name> validation error Sev code: <severity> Message code: <code>', leaving its year, month and day marked valid; a date with a failed part is not sent to the service.

**As built today:** When any part of a date has failed its checks, the system shall skip the final date-service check for that date.

#### Acceptance criteria

1. When any part of a date has failed its checks, the system shall skip the final date-service check for that date. (rules ABTP-BR-147)
2. GIVEN Reissue Date: 2024-13-01 WHEN the Account Update screen processes these inputs THEN Month error raised; the date service is not called. (ABTP-C14-AC-06; ABTP-BR-147)

### Requirement 14: ABTP-REQ-F-124 (business rule)

**Business need (ABTP-C14-N-06):** The system shall confirm each date that passes its part checks with the standard date service in YYYYMMDD form, and reject a date the service refuses with '<date name> validation error Sev code: <severity> Message code: <code>', leaving its year, month and day marked valid; a date with a failed part is not sent to the service.

**As built today:** When a date passes all year, month and day checks, the system shall confirm it with the date service (CSUTLDTC) in format 'YYYYMMDD' and, if the service returns a non-zero severity, record an input error with '<date name> validation error Sev code: <severity> Message code: <code>'.

#### Acceptance criteria

1. When a date passes all year, month and day checks, the system shall confirm it with the date service (CSUTLDTC) in format 'YYYYMMDD' and, if the service returns a non-zero severity, record an input error with '<date name> validation error Sev code: <severity> Message code: <code>'. (rules ABTP-BR-148)
2. GIVEN Open Date: 2023-05-15; date service severity: 0 WHEN the Account Update screen processes these inputs THEN Date accepted. (ABTP-C14-AC-07; ABTP-BR-148)

### Requirement 15: ABTP-REQ-F-125 (error handling)

**Business need (ABTP-C14-N-06):** The system shall confirm each date that passes its part checks with the standard date service in YYYYMMDD form, and reject a date the service refuses with '<date name> validation error Sev code: <severity> Message code: <code>', leaving its year, month and day marked valid; a date with a failed part is not sent to the service.

**As built today:** If the date service rejects a date, then the system shall still end with that date's year, month and day marked valid, so only the overall input error and the message show the failure.

#### Acceptance criteria

1. If the date service rejects a date, then the system shall still end with that date's year, month and day marked valid, so only the overall input error and the message show the failure. (rules ABTP-BR-149)
2. GIVEN Date of Birth: passes own checks, date service severity non-zero WHEN the Account Update screen processes these inputs THEN Input error and service message raised, but the Date of Birth parts are marked valid and the birth-date-in-future check still runs. (ABTP-C14-AC-08; ABTP-BR-149)

### Requirement 16: ABTP-REQ-F-126 (formatting)

**Business need (ABTP-C14-N-07):** The system shall keep the first error message already raised on the screen rather than replace it with a later date's message.

**As built today:** When a date fails a check after an error message has already been raised on the screen, the system shall keep the first error message and not replace it with this date's message.

#### Acceptance criteria

1. When a date fails a check after an error message has already been raised on the screen, the system shall keep the first error message and not replace it with this date's message. (rules ABTP-BR-150)
2. GIVEN A changed account whose Open Date year is blank, raising 'Open Date : Year must be supplied.', and whose Expiry Date month is '13' WHEN The dates are validated THEN The Expiry Date month is marked in error but the message shown stays 'Open Date : Year must be supplied.' (ABTP-C14-AC-17; ABTP-BR-150)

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
