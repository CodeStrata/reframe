# Requirements: Validate a calendar date against a format mask (ABTP-C28)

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
