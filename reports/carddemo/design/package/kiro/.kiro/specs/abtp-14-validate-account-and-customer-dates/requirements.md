# Requirements: Validate account and customer dates (ABTP-C14)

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
