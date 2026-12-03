# Feature specification: Date check result codes

**Feature:** TIRC-C13 · Transaction Inquiry Reporting and Consolidation · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TIRC-C13)

As a support analyst, I want the date check to return a defined text, severity and message number for each outcome of the date service, so that the reason a date failed can be identified.

Every date check returns a reason text, a severity and a message number, so support analysts can tell why a date was refused. The Add transaction and Transaction reports screens use this check. The screens must decide whether to accept a date from the severity and message number alone, never from the reason text, and each outcome must always return the same text, severity and message number.

**Acceptance scenarios:**

1. **Given** date entered: 0000-01-15; date format: YYYY-MM-DD; date service feedback: year-in-era zero (X'000309D959C3C5C5'), **when** the date validation routine processes these inputs, **then** The result text is 'YearInEra is 0'; the screen rejects the date because of the severity, not because of this text. (TIRC-C13-AC-01)
2. **Given** date entered: 2024-AB-15; date format: YYYY-MM-DD; date service feedback: non-numeric data (X'000309D859C3C5C5'), **when** the date validation routine processes these inputs, **then** The result text is 'Nonnumeric data'; the screen rejects the date because of the severity, not because of this text. (TIRC-C13-AC-02)
3. **Given** date entered: 1500-01-01; date format: YYYY-MM-DD; date service feedback: unsupported range (X'000309D159C3C5C5'), **when** the date validation routine processes these inputs, **then** The result text is 'Unsupp. Range'; the calling screens accept the date anyway because message number 2513 is exempted. (TIRC-C13-AC-03)
4. **Given** date format: YYYY-MM-DD; date service feedback: invalid era (X'000309CD59C3C5C5'), **when** the date validation routine processes these inputs, **then** The result text is 'Invalid Era'; the screen rejects the date because of the severity, not because of this text. (TIRC-C13-AC-04)
5. **Given** date entered: 2024-01-; date format: YYYY-MM-DD; date service feedback: insufficient data (X'000309CB59C3C5C5'), **when** the date validation routine processes these inputs, **then** The result text is 'Insufficient'; the screen rejects the date because of the severity, not because of this text. (TIRC-C13-AC-05)
6. **Given** Date format mask: QQQQ-ZZ-WW; Date service feedback: X'000309D659C3C5C5', **when** the date validation utility processes these inputs, **then** The result text is 'Bad Pic String '. Callers act only on the non-zero severity and the message number. (TIRC-C13-AC-06)
7. **Given** Date: 2024-13-45; Date service feedback: a code not in the recognised list, **when** the date validation utility processes these inputs, **then** The result text is 'Date is invalid'. The severity and message number go back to the caller, which decides from those alone. (TIRC-C13-AC-07)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TIRC-C13-N-01**: The system shall give each recognised date-check failure a fixed reason, severity and message number: 'YearInEra is 0 ' (severity 0003, message 2521), 'Nonnumeric data' (severity 0003, message 2520), 'Unsupp. Range ' (severity 0003, message 2513), 'Invalid Era ' (severity 0003, message 2509), 'Insufficient' (severity 0003, message 2507), and 'Bad Pic String ' when the date format itself is invalid. (restates TIRC-REQ-F-140, TIRC-REQ-F-141, TIRC-REQ-F-142, TIRC-REQ-F-143, TIRC-REQ-F-144, TIRC-REQ-F-145)
- **TIRC-C13-N-02**: The system shall report any date-check outcome it does not recognise as 'Date is invalid', so that no failure goes without a reason. (restates TIRC-REQ-F-146)
- **TIRC-C13-N-03**: The system shall treat the date-check reason text as diagnostic information only: the Add transaction and Transaction reports screens shall neither read nor show it, and shall accept or reject a date using only the severity and message number. (restates TIRC-REQ-N-004)

## Requirements

### Functional requirements

- **TIRC-REQ-F-140** (historical artifact): The system shall give each recognised date-check failure a fixed reason, severity and message number: 'YearInEra is 0 ' (severity 0003, message 2521), 'Nonnumeric data' (severity 0003, message 2520), 'Unsupp. Range ' (severity 0003, message 2513), 'Invalid Era ' (severity 0003, message 2509), 'Insufficient' (severity 0003, message 2507), and 'Bad Pic String ' when the date format itself is invalid. *As built today:* When the date service reports that the year within the era is zero, the system shall return the text 'YearInEra is 0 ' with severity 0003 and message number 2521. Rules: TIRC-BR-139.
- **TIRC-REQ-F-141** (historical artifact): The system shall give each recognised date-check failure a fixed reason, severity and message number: 'YearInEra is 0 ' (severity 0003, message 2521), 'Nonnumeric data' (severity 0003, message 2520), 'Unsupp. Range ' (severity 0003, message 2513), 'Invalid Era ' (severity 0003, message 2509), 'Insufficient' (severity 0003, message 2507), and 'Bad Pic String ' when the date format itself is invalid. *As built today:* When the date service reports non-numeric data in the date, the system shall return the text 'Nonnumeric data' with severity 0003 and message number 2520. Rules: TIRC-BR-140.
- **TIRC-REQ-F-142** (historical artifact): The system shall give each recognised date-check failure a fixed reason, severity and message number: 'YearInEra is 0 ' (severity 0003, message 2521), 'Nonnumeric data' (severity 0003, message 2520), 'Unsupp. Range ' (severity 0003, message 2513), 'Invalid Era ' (severity 0003, message 2509), 'Insufficient' (severity 0003, message 2507), and 'Bad Pic String ' when the date format itself is invalid. *As built today:* When the date service reports that the date is outside its supported range, the system shall return the text 'Unsupp. Range ' with severity 0003 and message number 2513. Rules: TIRC-BR-141.
- **TIRC-REQ-F-143** (historical artifact): The system shall give each recognised date-check failure a fixed reason, severity and message number: 'YearInEra is 0 ' (severity 0003, message 2521), 'Nonnumeric data' (severity 0003, message 2520), 'Unsupp. Range ' (severity 0003, message 2513), 'Invalid Era ' (severity 0003, message 2509), 'Insufficient' (severity 0003, message 2507), and 'Bad Pic String ' when the date format itself is invalid. *As built today:* When the date service reports an invalid era, the system shall return the text 'Invalid Era ' with severity 0003 and message number 2509. Rules: TIRC-BR-142.
- **TIRC-REQ-F-144** (historical artifact): The system shall give each recognised date-check failure a fixed reason, severity and message number: 'YearInEra is 0 ' (severity 0003, message 2521), 'Nonnumeric data' (severity 0003, message 2520), 'Unsupp. Range ' (severity 0003, message 2513), 'Invalid Era ' (severity 0003, message 2509), 'Insufficient' (severity 0003, message 2507), and 'Bad Pic String ' when the date format itself is invalid. *As built today:* When the date service reports insufficient data in the date, the system shall return the text 'Insufficient' with severity 0003 and message number 2507. Rules: TIRC-BR-143.
- **TIRC-REQ-F-145** (historical artifact): The system shall give each recognised date-check failure a fixed reason, severity and message number: 'YearInEra is 0 ' (severity 0003, message 2521), 'Nonnumeric data' (severity 0003, message 2520), 'Unsupp. Range ' (severity 0003, message 2513), 'Invalid Era ' (severity 0003, message 2509), 'Insufficient' (severity 0003, message 2507), and 'Bad Pic String ' when the date format itself is invalid. *As built today:* When the date service reports that the date format mask is invalid, the system shall set the result text to 'Bad Pic String '. Rules: TIRC-BR-144.
- **TIRC-REQ-F-146** (historical artifact): The system shall report any date-check outcome it does not recognise as 'Date is invalid', so that no failure goes without a reason. *As built today:* If the date service's feedback matches none of the recognised outcomes (valid, insufficient data, bad date value, invalid era, unsupported range, invalid month, bad picture string, non-numeric data, year-in-era zero), then the system shall set the result text to 'Date is invalid'. Rules: TIRC-BR-145.
- **TIRC-REQ-N-004** (historical artifact): The system shall treat the date-check reason text as diagnostic information only: the Add transaction and Transaction reports screens shall neither read nor show it, and shall accept or reject a date using only the severity and message number. *As built today:* The system shall treat the date check result text as information that neither calling screen reads or shows to the user. Rules: TIRC-BR-139, TIRC-BR-140, TIRC-BR-141, TIRC-BR-142, TIRC-BR-143, TIRC-BR-145, TIRC-BR-144.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TIRC-BR-139 | Report year-in-era zero | historical artifact | WHEN the date service (CEEDAYS) reports that the year within the era is zero (FC-YEAR-IN-ERA-ZERO), THE date validation routine SHALL return the text 'YearInEra is 0 ' with severity 0003 and message number 2521; neither calling screen reads this text. | medium | app/cbl/CSUTLDTC.cbl:145-146, app/cbl/CSUTLDTC.cbl:70, app/cbl/CSUTLDTC.cbl:97-98, app/cbl/CORPT00C.cbl:132-136 |
| TIRC-BR-140 | Report non-numeric date data | historical artifact | WHEN the date service (CEEDAYS) reports non-numeric data in the date (FC-NON-NUMERIC-DATA), THE date validation routine SHALL return the text 'Nonnumeric data' with severity 0003 and message number 2520; neither calling screen reads this text. | medium | app/cbl/CSUTLDTC.cbl:143-144, app/cbl/CSUTLDTC.cbl:69, app/cbl/CSUTLDTC.cbl:97-98, app/cbl/CORPT00C.cbl:132-136 |
| TIRC-BR-141 | Report unsupported date range | historical artifact | WHEN the date service (CEEDAYS) reports that the date is outside its supported range (FC-UNSUPP-RANGE), THE date validation routine SHALL return the text 'Unsupp. Range ' with severity 0003 and message number 2513; neither calling screen reads this text. | medium | app/cbl/CSUTLDTC.cbl:137-138, app/cbl/CSUTLDTC.cbl:66, app/cbl/CSUTLDTC.cbl:97-98, app/cbl/CORPT00C.cbl:132-136 |
| TIRC-BR-142 | Report invalid era | historical artifact | WHEN the date service (CEEDAYS) reports an invalid era (FC-INVALID-ERA), THE date validation routine SHALL return the text 'Invalid Era ' with severity 0003 and message number 2509; neither calling screen reads this text. | medium | app/cbl/CSUTLDTC.cbl:135-136, app/cbl/CSUTLDTC.cbl:65, app/cbl/CSUTLDTC.cbl:97-98, app/cbl/CORPT00C.cbl:132-136 |
| TIRC-BR-143 | Report insufficient date data | historical artifact | WHEN the date service (CEEDAYS) reports insufficient data in the date (FC-INSUFFICIENT-DATA), THE date validation routine SHALL return the text 'Insufficient' with severity 0003 and message number 2507; neither calling screen reads this text. | medium | app/cbl/CSUTLDTC.cbl:131-132, app/cbl/CSUTLDTC.cbl:63, app/cbl/CSUTLDTC.cbl:97-98, app/cbl/CORPT00C.cbl:132-136 |
| TIRC-BR-144 | Report invalid date format mask | historical artifact | WHEN the date service reports that the date format mask is invalid (feedback code X'000309D659C3C5C5'), THE date validation utility SHALL set the result text (WS-RESULT) to 'Bad Pic String '; no calling screen in the source shows this text. | medium | app/cbl/CSUTLDTC.cbl:68, app/cbl/CSUTLDTC.cbl:141-142, app/cbl/CSUTLDTC.cbl:97-98, app/cbl/COTRN02C.cbl:397-407 |
| TIRC-BR-145 | Report unrecognized feedback as invalid date | historical artifact | WHEN the date service's feedback code matches none of the recognised outcomes (valid, insufficient data, bad date value, invalid era, unsupported range, invalid month, bad picture string, non-numeric data, year-in-era zero), THE date validation utility SHALL set the result text (WS-RESULT) to 'Date is invalid'; no calling screen in the source shows this text. | medium | app/cbl/CSUTLDTC.cbl:128-149, app/cbl/CSUTLDTC.cbl:97-98, app/cbl/COTRN02C.cbl:397-407, app/cbl/CORPT00C.cbl:396-406 |

### Key entities

None found in the source.

### Needs clarification

- SME-223: The date check reports its results through mainframe-specific codes. What result codes should the new date check return, while keeping the same messages for the operator? (Architecture team) On TIRC-BR-139, TIRC-BR-140, TIRC-BR-141, TIRC-BR-142, TIRC-BR-143, TIRC-BR-145, TIRC-BR-144.
- SME-224: In the date check, a result of all zeros is labelled in the code as an invalid date, yet it produces 'Date is valid'. Please confirm that an all-zero result must always mean the date is valid. (Business analyst) On TIRC-BR-139, TIRC-BR-140, TIRC-BR-141, TIRC-BR-142, TIRC-BR-143, TIRC-BR-145, TIRC-BR-144.
- DEF-129: Confirm this is deliberate: Both callers (add transaction and transaction report screens) treat message number 2513 as acceptable even though severity is not 0000, so a date the date service reports as outside its supported range is accepted as valid. (Subject-matter expert) On TIRC-BR-141.

### Decision table gaps

- Date service outcome to date check result: Recognised outcome, but no rule gives its result text, severity or message number.
- Date service outcome to date check result: Recognised outcome, but no rule gives its result text, severity or message number.
- Date service outcome to date check result: No rule gives the result text for a valid date; only severity '0000' is implied by the Transaction Add checks.
- Date service outcome to date check result: No rule gives the severity or message number for this outcome.
