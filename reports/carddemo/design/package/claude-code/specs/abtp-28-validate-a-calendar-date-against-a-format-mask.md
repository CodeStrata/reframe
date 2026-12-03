# Validate a calendar date against a format mask (ABTP-C28)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk low

## Introduction

Checks a date entered on the Add transaction and Transaction reports screens against its expected format, such as YYYY-MM-DD. It returns a severity, a message number and a readable verdict, so that the screen can accept or reject the date. It must never let an invalid date through, apart from the unsupported-range case (message 2513), which the screens accept.

**User story:** As a user of the Transaction Add and Transaction Reports screens, I want dates I enter checked against their expected format, so that transactions and reports are not built on invalid dates.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C28-N-01**: The system shall check each entered date against its expected format and report whether it is a real calendar date, with severity '0000' and the verdict 'Date is valid' when it is. (restates ABTP-REQ-F-235, ABTP-REQ-F-236, ABTP-REQ-F-239, ABTP-REQ-F-240)
- **ABTP-C28-N-02**: The system shall say why a date failed. The verdicts are: 'Datevalue error' (2508), 'Invalid month ' (2517), 'Insufficient' (2507), 'Invalid Era ' (2509), 'Unsupp. Range ' (2513), 'Bad Pic String ' (2518), 'Nonnumeric data' (2520) and 'YearInEra is 0 ' (2521), each with its severity. Any other problem gets 'Date is invalid'. (restates ABTP-REQ-F-241, ABTP-REQ-F-242, ABTP-REQ-F-243, ABTP-REQ-F-244)
- **ABTP-C28-N-03**: The system shall return a result message for diagnosis. It gives the severity, the message number, 'Mesg Code:', the verdict, 'TstDate:' with the date tested and 'Mask used:' with the format, even where the calling screen uses only the severity and the message number. (restates ABTP-REQ-F-237, ABTP-REQ-F-238, ABTP-REQ-F-245)
- **ABTP-C28-N-04**: The system shall reject a date on the Add transaction and Transaction reports screens when the check returns a severity other than '0000' and a message number other than '2513'. It shall tell the user which date failed, for example 'Orig Date - Not a valid date...' or 'Start Date - Not a valid date...'. (restates ABTP-REQ-F-246)

## Requirements

### Requirement 1: ABTP-REQ-F-235 (design note)

**Business need (ABTP-C28-N-01):** The system shall check each entered date against its expected format and report whether it is a real calendar date, with severity '0000' and the verdict 'Date is valid' when it is.

**As built today:** The system shall pass the caller's 10-character date and 10-character format mask to the IBM date service, with the output day number first reset to 0, so that the service converts the date to a day number and reports any problem.

#### Acceptance criteria

1. The system shall pass the caller's 10-character date and 10-character format mask to the IBM date service, with the output day number first reset to 0, so that the service converts the date to a day number and reports any problem. (rules ABTP-BR-269)
2. GIVEN date: 2024-02-29; mask: YYYY-MM-DD WHEN the date validation routine (CSUTLDTC) processes these inputs THEN The date and mask are sent to the date service, which returns a day number and an all-zero feedback (ABTP-C28-AC-01; ABTP-BR-269)

### Requirement 2: ABTP-REQ-F-236 (design note)

**Business need (ABTP-C28-N-01):** The system shall check each entered date against its expected format and report whether it is a real calendar date, with severity '0000' and the verdict 'Date is valid' when it is.

**As built today:** The system shall clear its result message, run the validation and return the 80-character result message to the caller.

#### Acceptance criteria

1. The system shall clear its result message, run the validation and return the 80-character result message to the caller. (rules ABTP-BR-270)
2. GIVEN An earlier validation left text in the result message, and the caller now passes date '2024-01-15' with mask 'YYYY-MM-DD' WHEN The date validation runs THEN The caller receives an 80-character result message built only from this validation, with no text left over from the earlier one (ABTP-C28-AC-18; ABTP-BR-270)

### Requirement 3: ABTP-REQ-F-237 (design note)

**Business need (ABTP-C28-N-03):** The system shall return a result message for diagnosis. It gives the severity, the message number, 'Mesg Code:', the verdict, 'TstDate:' with the date tested and 'Mask used:' with the format, even where the calling screen uses only the severity and the message number.

**As built today:** The system shall build the result message from the severity and message number the date service returned, the label 'Mesg Code:', the verdict text, the label 'TstDate:' with the tested date, and the label 'Mask used:' with the mask.

#### Acceptance criteria

1. The system shall build the result message from the severity and message number the date service returned, the label 'Mesg Code:', the verdict text, the label 'TstDate:' with the tested date, and the label 'Mask used:' with the mask. (rules ABTP-BR-271)
2. GIVEN Date '2024-01-15', mask 'YYYY-MM-DD', and the date service returns an all-zero feedback WHEN The result message is built THEN The message contains the severity '0000' and the message number, then 'Mesg Code:', the verdict 'Date is valid', 'TstDate:' with the tested date, and 'Mask used:' followed by 'YYYY-MM-DD' (ABTP-C28-AC-19; ABTP-BR-271)

### Requirement 4: ABTP-REQ-F-238 (formatting)

**Business need (ABTP-C28-N-03):** The system shall return a result message for diagnosis. It gives the severity, the message number, 'Mesg Code:', the verdict, 'TstDate:' with the date tested and 'Mask used:' with the format, even where the calling screen uses only the severity and the message number.

**As built today:** The system shall show after 'TstDate:' two length bytes followed by only the first 8 characters of the date, not the full date that was entered.

#### Acceptance criteria

1. The system shall show after 'TstDate:' two length bytes followed by only the first 8 characters of the date, not the full date that was entered. (rules ABTP-BR-272)
2. GIVEN Date '2024-01-15' (10 characters) and mask 'YYYY-MM-DD' WHEN The result message is built THEN 'TstDate:' is followed by two length bytes and then '2024-01-', the first 8 characters of the date only; the trailing '15' is not shown (ABTP-C28-AC-20; ABTP-BR-272)

### Requirement 5: ABTP-REQ-F-239 (design note)

**Business need (ABTP-C28-N-01):** The system shall check each entered date against its expected format and report whether it is a real calendar date, with severity '0000' and the verdict 'Date is valid' when it is.

**As built today:** The system shall set the program return code to the severity number the date service returned.

#### Acceptance criteria

1. The system shall set the program return code to the severity number the date service returned. (rules ABTP-BR-273)
2. GIVEN date: 2024-13-01 WHEN the date validation routine processes these inputs THEN Return code 3 (ABTP-C28-AC-02; ABTP-BR-273)
3. GIVEN date: 2024-02-29 WHEN the date validation routine processes these inputs THEN Return code 0 (ABTP-C28-AC-03; ABTP-BR-273)

### Requirement 6: ABTP-REQ-F-240 (business rule)

**Business need (ABTP-C28-N-01):** The system shall check each entered date against its expected format and report whether it is a real calendar date, with severity '0000' and the verdict 'Date is valid' when it is.

**As built today:** When the date service returns an all-zero feedback, the system shall return severity '0000' and the verdict 'Date is valid'.

#### Acceptance criteria

1. When the date service returns an all-zero feedback, the system shall return severity '0000' and the verdict 'Date is valid'. (rules ABTP-BR-274)
2. GIVEN date: 2024-02-29; mask: YYYY-MM-DD WHEN the date validation routine processes these inputs THEN Severity '0000', verdict 'Date is valid' (ABTP-C28-AC-04; ABTP-BR-274)

### Requirement 7: ABTP-REQ-F-241 (business rule)

**Business need (ABTP-C28-N-02):** The system shall say why a date failed. The verdicts are: 'Datevalue error' (2508), 'Invalid month ' (2517), 'Insufficient' (2507), 'Invalid Era ' (2509), 'Unsupp. Range ' (2513), 'Bad Pic String ' (2518), 'Nonnumeric data' (2520) and 'YearInEra is 0 ' (2521), each with its severity. Any other problem gets 'Date is invalid'.

**As built today:** When the date service reports a bad date value (message number 2508), the system shall return the service's non-zero severity and the verdict 'Datevalue error'.

#### Acceptance criteria

1. When the date service reports a bad date value (message number 2508), the system shall return the service's non-zero severity and the verdict 'Datevalue error'. (rules ABTP-BR-275)
2. GIVEN Mask 'YYYY-MM-DD', and the date service reports a bad date value with message number 2508 and a non-zero severity WHEN The date validation runs THEN The result carries the service's non-zero severity, message number 2508 and the verdict 'Datevalue error' (ABTP-C28-AC-21; ABTP-BR-275)

### Requirement 8: ABTP-REQ-F-242 (business rule)

**Business need (ABTP-C28-N-02):** The system shall say why a date failed. The verdicts are: 'Datevalue error' (2508), 'Invalid month ' (2517), 'Insufficient' (2507), 'Invalid Era ' (2509), 'Unsupp. Range ' (2513), 'Bad Pic String ' (2518), 'Nonnumeric data' (2520) and 'YearInEra is 0 ' (2521), each with its severity. Any other problem gets 'Date is invalid'.

**As built today:** When the date service reports an invalid month (message number 2517), the system shall return the service's severity and the verdict 'Invalid month '.

#### Acceptance criteria

1. When the date service reports an invalid month (message number 2517), the system shall return the service's severity and the verdict 'Invalid month '. (rules ABTP-BR-276)
2. GIVEN Mask 'YYYY-MM-DD', and the date service reports an invalid month with message number 2517 WHEN The date validation runs THEN The result carries the service's severity, message number 2517 and the verdict 'Invalid month ' (ABTP-C28-AC-22; ABTP-BR-276)

### Requirement 9: ABTP-REQ-F-243 (business rule)

**Business need (ABTP-C28-N-02):** The system shall say why a date failed. The verdicts are: 'Datevalue error' (2508), 'Invalid month ' (2517), 'Insufficient' (2507), 'Invalid Era ' (2509), 'Unsupp. Range ' (2513), 'Bad Pic String ' (2518), 'Nonnumeric data' (2520) and 'YearInEra is 0 ' (2521), each with its severity. Any other problem gets 'Date is invalid'.

**As built today:** When the date service reports another problem, the system shall give the verdict 'Insufficient' (message 2507), 'Invalid Era ' (2509), 'Unsupp. Range ' (2513), 'Bad Pic String ' (2518), 'Nonnumeric data' (2520) or 'YearInEra is 0 ' (2521) to match it, each with severity 0003.

#### Acceptance criteria

1. When the date service reports another problem, the system shall give the verdict 'Insufficient' (message 2507), 'Invalid Era ' (2509), 'Unsupp. Range ' (2513), 'Bad Pic String ' (2518), 'Nonnumeric data' (2520) or 'YearInEra is 0 ' (2521) to match it, each with severity 0003. (rules ABTP-BR-277, ABTP-BR-278, ABTP-BR-279, ABTP-BR-280, ABTP-BR-281, ABTP-BR-282, ABTP-BR-283)
2. GIVEN date: 2024-AB-01; mask: YYYY-MM-DD WHEN the date validation routine processes these inputs THEN Verdict 'Nonnumeric data' (message number 2520) (ABTP-C28-AC-05; ABTP-BR-277)
3. GIVEN feedback: unsupported range (message number 2513) WHEN the date validation routine processes these inputs THEN Verdict 'Unsupp. Range ' (ABTP-C28-AC-06; ABTP-BR-277)
4. GIVEN date entered: 0000-01-15; date format: YYYY-MM-DD; date service feedback: year-in-era zero (X'000309D959C3C5C5') WHEN the date validation routine processes these inputs THEN The result text is 'YearInEra is 0'; the screen rejects the date because of the severity, not because of this text. (ABTP-C28-AC-07; ABTP-BR-278)
5. GIVEN date entered: 2024-AB-15; date format: YYYY-MM-DD; date service feedback: non-numeric data (X'000309D859C3C5C5') WHEN the date validation routine processes these inputs THEN The result text is 'Nonnumeric data'; the screen rejects the date because of the severity, not because of this text. (ABTP-C28-AC-08; ABTP-BR-279)
6. GIVEN date entered: 1500-01-01; date format: YYYY-MM-DD; date service feedback: unsupported range (X'000309D159C3C5C5') WHEN the date validation routine processes these inputs THEN The result text is 'Unsupp. Range'; the calling screens accept the date anyway because message number 2513 is exempted. (ABTP-C28-AC-09; ABTP-BR-280)
7. GIVEN date format: YYYY-MM-DD; date service feedback: invalid era (X'000309CD59C3C5C5') WHEN the date validation routine processes these inputs THEN The result text is 'Invalid Era'; the screen rejects the date because of the severity, not because of this text. (ABTP-C28-AC-10; ABTP-BR-281)
8. GIVEN date entered: 2024-01-; date format: YYYY-MM-DD; date service feedback: insufficient data (X'000309CB59C3C5C5') WHEN the date validation routine processes these inputs THEN The result text is 'Insufficient'; the screen rejects the date because of the severity, not because of this text. (ABTP-C28-AC-11; ABTP-BR-282)
9. GIVEN date format: YYYY-MM-DD; date service feedback: bad picture string (X'000309D659C3C5C5') WHEN the date validation routine processes these inputs THEN The result text is 'Bad Pic String'; the screen rejects the date because of the severity, not because of this text. (ABTP-C28-AC-12; ABTP-BR-283)

### Requirement 10: ABTP-REQ-F-244 (business rule)

**Business need (ABTP-C28-N-02):** The system shall say why a date failed. The verdicts are: 'Datevalue error' (2508), 'Invalid month ' (2517), 'Insufficient' (2507), 'Invalid Era ' (2509), 'Unsupp. Range ' (2513), 'Bad Pic String ' (2518), 'Nonnumeric data' (2520) and 'YearInEra is 0 ' (2521), each with its severity. Any other problem gets 'Date is invalid'.

**As built today:** If the date service returns a feedback code that is neither success nor one of the eight listed error codes, then the system shall return the verdict 'Date is invalid'.

#### Acceptance criteria

1. If the date service returns a feedback code that is neither success nor one of the eight listed error codes, then the system shall return the verdict 'Date is invalid'. (rules ABTP-BR-284, ABTP-BR-277)
2. GIVEN date service feedback: an error code not in the list WHEN the date validation routine processes these inputs THEN The result text is 'Date is invalid'; the screen decides only on the severity and message number. (ABTP-C28-AC-13; ABTP-BR-284)

### Requirement 11: ABTP-REQ-F-245 (historical artifact)

**Business need (ABTP-C28-N-03):** The system shall return a result message for diagnosis. It gives the severity, the message number, 'Mesg Code:', the verdict, 'TstDate:' with the date tested and 'Mask used:' with the format, even where the calling screen uses only the severity and the message number.

**As built today:** The system shall return the verdict text, the test date, the mask and the return code even though neither calling screen reads them, the screens using only the severity and the message number.

#### Acceptance criteria

1. The system shall return the verdict text, the test date, the mask and the return code even though neither calling screen reads them, the screens using only the severity and the message number. (rules ABTP-BR-285, ABTP-BR-278, ABTP-BR-279, ABTP-BR-280, ABTP-BR-281, ABTP-BR-282, ABTP-BR-284, ABTP-BR-283)
2. GIVEN date entered: 0000-01-15; date format: YYYY-MM-DD; date service feedback: year-in-era zero (X'000309D959C3C5C5') WHEN the date validation routine processes these inputs THEN The result text is 'YearInEra is 0'; the screen rejects the date because of the severity, not because of this text. (ABTP-C28-AC-07; ABTP-BR-278)
3. GIVEN date entered: 2024-AB-15; date format: YYYY-MM-DD; date service feedback: non-numeric data (X'000309D859C3C5C5') WHEN the date validation routine processes these inputs THEN The result text is 'Nonnumeric data'; the screen rejects the date because of the severity, not because of this text. (ABTP-C28-AC-08; ABTP-BR-279)
4. GIVEN date entered: 1500-01-01; date format: YYYY-MM-DD; date service feedback: unsupported range (X'000309D159C3C5C5') WHEN the date validation routine processes these inputs THEN The result text is 'Unsupp. Range'; the calling screens accept the date anyway because message number 2513 is exempted. (ABTP-C28-AC-09; ABTP-BR-280)
5. GIVEN date format: YYYY-MM-DD; date service feedback: invalid era (X'000309CD59C3C5C5') WHEN the date validation routine processes these inputs THEN The result text is 'Invalid Era'; the screen rejects the date because of the severity, not because of this text. (ABTP-C28-AC-10; ABTP-BR-281)
6. GIVEN date entered: 2024-01-; date format: YYYY-MM-DD; date service feedback: insufficient data (X'000309CB59C3C5C5') WHEN the date validation routine processes these inputs THEN The result text is 'Insufficient'; the screen rejects the date because of the severity, not because of this text. (ABTP-C28-AC-11; ABTP-BR-282)
7. GIVEN date format: YYYY-MM-DD; date service feedback: bad picture string (X'000309D659C3C5C5') WHEN the date validation routine processes these inputs THEN The result text is 'Bad Pic String'; the screen rejects the date because of the severity, not because of this text. (ABTP-C28-AC-12; ABTP-BR-283)
8. GIVEN date service feedback: an error code not in the list WHEN the date validation routine processes these inputs THEN The result text is 'Date is invalid'; the screen decides only on the severity and message number. (ABTP-C28-AC-13; ABTP-BR-284)
9. GIVEN date service feedback: success (all zeros) WHEN the date validation routine processes these inputs THEN The result text is 'Date is valid', not 'Date is invalid'. (ABTP-C28-AC-14; ABTP-BR-284)
10. GIVEN date: 2024-13-01; screen: Transaction Add WHEN the date validation routine processes these inputs THEN The screen shows 'Orig Date - Not a valid date...', not 'Invalid month ' (ABTP-C28-AC-15; ABTP-BR-285)

### Requirement 12: ABTP-REQ-F-246 (business rule)

**Business need (ABTP-C28-N-04):** The system shall reject a date on the Add transaction and Transaction reports screens when the check returns a severity other than '0000' and a message number other than '2513'. It shall tell the user which date failed, for example 'Orig Date - Not a valid date...' or 'Start Date - Not a valid date...'.

**As built today:** When the date validation returns a severity other than '0000' and a message number other than '2513', the Transaction Add and Transaction Reports screens shall treat the date as invalid and show a message such as 'Orig Date - Not a valid date...' or 'Start Date - Not a valid date...'.

#### Acceptance criteria

1. When the date validation returns a severity other than '0000' and a message number other than '2513', the Transaction Add and Transaction Reports screens shall treat the date as invalid and show a message such as 'Orig Date - Not a valid date...' or 'Start Date - Not a valid date...'. (rules ABTP-BR-286)
2. GIVEN screen: Transaction Add; original date: 2024-02-30 WHEN the Transaction Add and Transaction Reports screens processes these inputs THEN 'Orig Date - Not a valid date...' is shown (ABTP-C28-AC-16; ABTP-BR-286)
3. GIVEN screen: Transaction Reports; start date: 2024-02-29 WHEN the Transaction Add and Transaction Reports screens processes these inputs THEN Severity '0000'; the date is accepted (ABTP-C28-AC-17; ABTP-BR-286)

## Screens and components

No screens: it runs as online. Also in its journeys, with nothing of this capability: Add transaction (S-TRANSACTION-ADD), Transaction reports (S-REPORT-REQUEST).

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-269 | Submit date and mask for conversion | design note | THE date validation routine (CSUTLDTC) SHALL pass the caller's 10-character date and 10-character format mask to the IBM date service (CEEDAYS), with the output day number first reset to 0, so the service converts the date to a day number and reports any problem. | high | app/cbl/CSUTLDTC.cbl:103-124, app/cbl/CSUTLDTC.cbl:42-57, app/cbl/CSUTLDTC.cbl:60-70, app/cbl/CSUTLDTC.cbl:128-134 |
| ABTP-BR-270 | Return composed date validation message | design note | THE date validation routine SHALL clear its result message, run the validation, and return the 80-character result message to the caller. | high | app/cbl/CSUTLDTC.cbl:86-100, app/cbl/CSUTLDTC.cbl:122-124, app/cbl/CSUTLDTC.cbl:128-149, app/cbl/CSUTLDTC.cbl:42-57 |
| ABTP-BR-271 | Submit date and mask for conversion | design note | THE date validation routine SHALL build its result message from the severity and message number the date service returned, the label 'Mesg Code:', the verdict text, the label 'TstDate:' with the tested date, and the label 'Mask used:' with the mask. | high | app/cbl/CSUTLDTC.cbl:103-124, app/cbl/CSUTLDTC.cbl:42-57, app/cbl/CSUTLDTC.cbl:60-70, app/cbl/CSUTLDTC.cbl:128-134 |
| ABTP-BR-272 | Date-validation outcome classification and return contract | formatting | THE date validation routine SHALL show after 'TstDate:' two length bytes followed by only the first 8 characters of the date, not the full date that was entered. | high | app/cbl/CSUTLDTC.cbl:86-100, app/cbl/CSUTLDTC.cbl:122-124, app/cbl/CSUTLDTC.cbl:128-149, app/cbl/CSUTLDTC.cbl:42-57 |
| ABTP-BR-273 | Date-validation outcome classification and return contract | design note | THE date validation routine SHALL set the program return code to the severity number the date service returned. | high | app/cbl/CSUTLDTC.cbl:86-100, app/cbl/CSUTLDTC.cbl:122-124, app/cbl/CSUTLDTC.cbl:128-149, app/cbl/CSUTLDTC.cbl:42-57 |
| ABTP-BR-274 | Report date as valid | business rule | WHEN the date service returns an all-zero feedback, THE date validation routine SHALL return severity '0000' and the verdict 'Date is valid'. | high | app/cbl/CSUTLDTC.cbl:103-124, app/cbl/CSUTLDTC.cbl:42-57, app/cbl/CSUTLDTC.cbl:60-70, app/cbl/CSUTLDTC.cbl:128-134 |
| ABTP-BR-275 | Report bad date value | business rule | WHEN the date service reports a bad date value (message number 2508), THE date validation routine SHALL return the service's non-zero severity and the verdict 'Datevalue error'. | high | app/cbl/CSUTLDTC.cbl:103-124, app/cbl/CSUTLDTC.cbl:42-57, app/cbl/CSUTLDTC.cbl:60-70, app/cbl/CSUTLDTC.cbl:128-134 |
| ABTP-BR-276 | Report invalid month | business rule | WHEN the date service reports an invalid month (message number 2517), THE date validation routine SHALL return the service's severity and the verdict 'Invalid month '. | high | app/cbl/CSUTLDTC.cbl:86-100, app/cbl/CSUTLDTC.cbl:122-124, app/cbl/CSUTLDTC.cbl:128-149, app/cbl/CSUTLDTC.cbl:42-57 |
| ABTP-BR-277 | Date-validation outcome classification and return contract | business rule | WHEN the date service reports another problem, THE date validation routine SHALL give the verdict 'Insufficient', 'Invalid Era ', 'Unsupp. Range ', 'Bad Pic String ', 'Nonnumeric data' or 'YearInEra is 0 ' to match it, and 'Date is invalid' for any feedback it does not recognise. | high | app/cbl/CSUTLDTC.cbl:86-100, app/cbl/CSUTLDTC.cbl:122-124, app/cbl/CSUTLDTC.cbl:128-149, app/cbl/CSUTLDTC.cbl:42-57 |
| ABTP-BR-278 | Report year-in-era zero | historical artifact | WHEN the date service (CEEDAYS) reports that the year within the era is zero (FC-YEAR-IN-ERA-ZERO), THE date validation routine SHALL return the text 'YearInEra is 0 ' with severity 0003 and message number 2521; neither calling screen reads this text. | medium | app/cbl/CSUTLDTC.cbl:145-146, app/cbl/CSUTLDTC.cbl:70, app/cbl/CSUTLDTC.cbl:97-98, app/cbl/COTRN02C.cbl:65-69 |
| ABTP-BR-279 | Report non-numeric date data | historical artifact | WHEN the date service (CEEDAYS) reports non-numeric data in the date (FC-NON-NUMERIC-DATA), THE date validation routine SHALL return the text 'Nonnumeric data' with severity 0003 and message number 2520; neither calling screen reads this text. | medium | app/cbl/CSUTLDTC.cbl:143-144, app/cbl/CSUTLDTC.cbl:69, app/cbl/CSUTLDTC.cbl:97-98, app/cbl/COTRN02C.cbl:65-69 |
| ABTP-BR-280 | Report unsupported date range | historical artifact | WHEN the date service (CEEDAYS) reports that the date is outside its supported range (FC-UNSUPP-RANGE), THE date validation routine SHALL return the text 'Unsupp. Range ' with severity 0003 and message number 2513; neither calling screen reads this text. | medium | app/cbl/CSUTLDTC.cbl:137-138, app/cbl/CSUTLDTC.cbl:66, app/cbl/CSUTLDTC.cbl:97-98, app/cbl/COTRN02C.cbl:65-69 |
| ABTP-BR-281 | Report invalid era | historical artifact | WHEN the date service (CEEDAYS) reports an invalid era (FC-INVALID-ERA), THE date validation routine SHALL return the text 'Invalid Era ' with severity 0003 and message number 2509; neither calling screen reads this text. | medium | app/cbl/CSUTLDTC.cbl:135-136, app/cbl/CSUTLDTC.cbl:65, app/cbl/CSUTLDTC.cbl:97-98, app/cbl/COTRN02C.cbl:65-69 |
| ABTP-BR-282 | Report insufficient date data | historical artifact | WHEN the date service (CEEDAYS) reports insufficient data in the date (FC-INSUFFICIENT-DATA), THE date validation routine SHALL return the text 'Insufficient' with severity 0003 and message number 2507; neither calling screen reads this text. | medium | app/cbl/CSUTLDTC.cbl:131-132, app/cbl/CSUTLDTC.cbl:63, app/cbl/CSUTLDTC.cbl:97-98, app/cbl/COTRN02C.cbl:65-69 |
| ABTP-BR-283 | Report invalid date format mask | historical artifact | WHEN the date service (CEEDAYS) reports a bad date format mask (FC-BAD-PIC-STRING), THE date validation routine SHALL return the text 'Bad Pic String ' with severity 0003 and message number 2518; neither calling screen reads this text. | medium | app/cbl/CSUTLDTC.cbl:141-142, app/cbl/CSUTLDTC.cbl:68, app/cbl/CSUTLDTC.cbl:97-98, app/cbl/COTRN02C.cbl:60 |
| ABTP-BR-284 | Report unrecognized feedback as invalid date | historical artifact | WHEN the date service (CEEDAYS) returns a feedback code that is neither success nor one of the eight listed error codes, THE date validation routine SHALL return the text 'Date is invalid'; neither calling screen reads this text. | medium | app/cbl/CSUTLDTC.cbl:128-149, app/cbl/CSUTLDTC.cbl:59-70, app/cbl/COTRN02C.cbl:65-69, app/cbl/COTRN02C.cbl:397-407 |
| ABTP-BR-285 | Date-validation outcome classification and return contract | historical artifact | THE date validation routine SHALL return the verdict text, the test date, the mask and the return code even though neither calling screen reads them; the screens use only the severity and the message number. | high | app/cbl/CSUTLDTC.cbl:86-100, app/cbl/CSUTLDTC.cbl:122-124, app/cbl/CSUTLDTC.cbl:128-149, app/cbl/CSUTLDTC.cbl:42-57 |
| ABTP-BR-286 | Calendar date validation against a format mask (CEEDAYS) | business rule | WHEN the date validation routine returns a severity other than '0000' and a message number other than '2513', THE Transaction Add and Transaction Reports screens SHALL treat the date as invalid and show a message such as 'Orig Date - Not a valid date...' or 'Start Date - Not a valid date...'. | high | app/cbl/CSUTLDTC.cbl:103-124, app/cbl/CSUTLDTC.cbl:42-57, app/cbl/CSUTLDTC.cbl:60-70, app/cbl/CSUTLDTC.cbl:128-134 |

### Worked examples

- ABTP-BR-269: date = 2024-02-29; mask = YYYY-MM-DD → The date and mask are sent to the date service, which returns a day number and an all-zero feedback
- ABTP-BR-273: date = 2024-13-01 → Return code 3
- ABTP-BR-273: date = 2024-02-29 → Return code 0
- ABTP-BR-274: date = 2024-02-29; mask = YYYY-MM-DD → Severity '0000', verdict 'Date is valid'
- ABTP-BR-277: date = 2024-AB-01; mask = YYYY-MM-DD → Verdict 'Nonnumeric data' (message number 2520)
- ABTP-BR-277: feedback = unsupported range (message number 2513) → Verdict 'Unsupp. Range '
- ABTP-BR-278: date entered = 0000-01-15; date format = YYYY-MM-DD; date service feedback = year-in-era zero (X'000309D959C3C5C5') → The result text is 'YearInEra is 0'; the screen rejects the date because of the severity, not because of this text.
- ABTP-BR-279: date entered = 2024-AB-15; date format = YYYY-MM-DD; date service feedback = non-numeric data (X'000309D859C3C5C5') → The result text is 'Nonnumeric data'; the screen rejects the date because of the severity, not because of this text.
- ABTP-BR-280: date entered = 1500-01-01; date format = YYYY-MM-DD; date service feedback = unsupported range (X'000309D159C3C5C5') → The result text is 'Unsupp. Range'; the calling screens accept the date anyway because message number 2513 is exempted.
- ABTP-BR-281: date format = YYYY-MM-DD; date service feedback = invalid era (X'000309CD59C3C5C5') → The result text is 'Invalid Era'; the screen rejects the date because of the severity, not because of this text.
- ABTP-BR-282: date entered = 2024-01-; date format = YYYY-MM-DD; date service feedback = insufficient data (X'000309CB59C3C5C5') → The result text is 'Insufficient'; the screen rejects the date because of the severity, not because of this text.
- ABTP-BR-283: date format = YYYY-MM-DD; date service feedback = bad picture string (X'000309D659C3C5C5') → The result text is 'Bad Pic String'; the screen rejects the date because of the severity, not because of this text.
- ABTP-BR-284: date service feedback = an error code not in the list → The result text is 'Date is invalid'; the screen decides only on the severity and message number.
- ABTP-BR-284: date service feedback = success (all zeros) → The result text is 'Date is valid', not 'Date is invalid'.
- ABTP-BR-285: date = 2024-13-01; screen = Transaction Add → The screen shows 'Orig Date - Not a valid date...', not 'Invalid month '
- ABTP-BR-286: screen = Transaction Add; original date = 2024-02-30 → 'Orig Date - Not a valid date...' is shown
- ABTP-BR-286: screen = Transaction Reports; start date = 2024-02-29 → Severity '0000'; the date is accepted

## Decision tables

#### Date validation verdict by date service feedback

| Date service feedback | Severity, message number and verdict returned | Rule |
|---|---|---|
| all zero | Severity '0000', 'Date is valid' | ABTP-BR-274 |
| bad date value (2508) | Service's non-zero severity, 'Datevalue error' | ABTP-BR-275 |
| invalid month (2517) | Service's severity, 'Invalid month ' | ABTP-BR-276 |
| insufficient data (2507) | Severity 0003, 'Insufficient' | ABTP-BR-282 |
| invalid era (2509) | Severity 0003, 'Invalid Era ' | ABTP-BR-281 |
| unsupported range (2513) | Severity 0003, 'Unsupp. Range ' | ABTP-BR-280 |
| bad format mask (2518) | Severity 0003, 'Bad Pic String ' | ABTP-BR-283 |
| non-numeric data (2520) | Severity 0003, 'Nonnumeric data' | ABTP-BR-279 |
| year in era is zero (2521) | Severity 0003, 'YearInEra is 0 ' | ABTP-BR-278 |
| any other feedback | 'Date is invalid' | ABTP-BR-284 |
| unsupported range (2513) | **Gap:** The routine returns severity 0003, but under R40 the calling screens do not treat message 2513 as invalid; an expert should confirm that dates outside the supported range are meant to be accepted. | |
| any other feedback | **Gap:** R34 gives no severity or message number for unrecognised feedback, so it is not stated whether the screens treat such a date as invalid. | |


## Design notes

- ABTP-BR-269: Provide a date-parsing service that takes a date of up to 10 characters and a format mask of up to 10 characters. It converts the date to a day number, starting from 0, and returns a severity and a message number for any problem. Use the platform's date library in place of the IBM date service, and keep the same message numbers.
- ABTP-BR-270: Build a fresh 80-character result on every call to the date check and return it to the caller. Nothing may carry over from the previous call.
- ABTP-BR-271: Return a structured result with severity, message number, verdict, tested date and mask. Also provide a formatted text form using the labels 'Mesg Code:', 'TstDate:' and 'Mask used:', for logs and diagnostics.
- ABTP-BR-273: Give the severity from the date service back to the caller as the call's status code, so that callers can branch on it without parsing the message.

## Open questions

- SME-223: The date check reports its results through mainframe-specific codes. What result codes should the new date check return, while keeping the same messages for the operator? (Architecture team) On ABTP-BR-271, ABTP-BR-274, ABTP-BR-275, ABTP-BR-270, ABTP-BR-276.
- SME-224: In the date check, a result of all zeros is labelled in the code as an invalid date, yet it produces 'Date is valid'. Please confirm that an all-zero result must always mean the date is valid. (Business analyst) On ABTP-BR-271, ABTP-BR-274, ABTP-BR-275, ABTP-BR-270, ABTP-BR-276.
- SME-225: How critical is checking calendar dates against an expected date format? Is it central to the system's purpose, or costly if wrong? (Application architect) On ABTP-BR-286.
- DEF-062: Is this intended? After the call, the routine copies the whole variable-length date structure (a 2-byte binary length followed by the text) over the 10-character test-date field. So the 'TstDate:' part of the result shows two binary bytes and only the first 8 characters of the date, not the date that was entered. The condition that means 'valid' is also named as if it meant invalid (FC-INVALID-DATE). (Subject-matter expert) On ABTP-BR-271, ABTP-BR-274, ABTP-BR-275, ABTP-BR-286.
- DEF-099: Is this intended? The test date in the result is overwritten by the variable-length structure: a 2-byte binary length plus the first 8 characters. So the result never shows the date as entered. The callers ignore the verdict text, so the problem cannot be seen on screen. (Subject-matter expert) On ABTP-BR-270, ABTP-BR-276, ABTP-BR-285.
- DEF-112: Confirm this is deliberate: Both callers (add transaction and transaction report screens) treat message number 2513 as acceptable even though severity is not 0000, so a date the date service reports as outside its supported range is accepted as valid. (Subject-matter expert) On ABTP-BR-280.
- DEF-118: Is this intended? The condition named as an invalid date (FC-INVALID-DATE) is the all-zero success feedback and sets 'Date is valid'; the name is misleading although the behaviour is correct. (Subject-matter expert) On ABTP-BR-284.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (22 in all).
