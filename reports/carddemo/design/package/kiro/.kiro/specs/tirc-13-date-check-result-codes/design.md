# Design: Date check result codes (TIRC-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Every date check returns a reason text, a severity and a message number, so support analysts can tell why a date was refused. The Add transaction and Transaction reports screens use this check. The screens must decide whether to accept a date from the severity and message number alone, never from the reason text, and each outcome must always return the same text, severity and message number.

Runs as online. Journeys: J05, J06.

## Screens and components

No screens: it runs as online. Also in its journeys, with nothing of this capability: Add transaction (S-TRANSACTION-ADD), Transaction reports (S-REPORT-REQUEST).

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TIRC-BR-139 | Report year-in-era zero | historical artifact | WHEN the date service (CEEDAYS) reports that the year within the era is zero (FC-YEAR-IN-ERA-ZERO), THE date validation routine SHALL return the text 'YearInEra is 0 ' with severity 0003 and message number 2521; neither calling screen reads this text. | medium | app/cbl/CSUTLDTC.cbl:145-146, app/cbl/CSUTLDTC.cbl:70, app/cbl/CSUTLDTC.cbl:97-98, app/cbl/CORPT00C.cbl:132-136 |
| TIRC-BR-140 | Report non-numeric date data | historical artifact | WHEN the date service (CEEDAYS) reports non-numeric data in the date (FC-NON-NUMERIC-DATA), THE date validation routine SHALL return the text 'Nonnumeric data' with severity 0003 and message number 2520; neither calling screen reads this text. | medium | app/cbl/CSUTLDTC.cbl:143-144, app/cbl/CSUTLDTC.cbl:69, app/cbl/CSUTLDTC.cbl:97-98, app/cbl/CORPT00C.cbl:132-136 |
| TIRC-BR-141 | Report unsupported date range | historical artifact | WHEN the date service (CEEDAYS) reports that the date is outside its supported range (FC-UNSUPP-RANGE), THE date validation routine SHALL return the text 'Unsupp. Range ' with severity 0003 and message number 2513; neither calling screen reads this text. | medium | app/cbl/CSUTLDTC.cbl:137-138, app/cbl/CSUTLDTC.cbl:66, app/cbl/CSUTLDTC.cbl:97-98, app/cbl/CORPT00C.cbl:132-136 |
| TIRC-BR-142 | Report invalid era | historical artifact | WHEN the date service (CEEDAYS) reports an invalid era (FC-INVALID-ERA), THE date validation routine SHALL return the text 'Invalid Era ' with severity 0003 and message number 2509; neither calling screen reads this text. | medium | app/cbl/CSUTLDTC.cbl:135-136, app/cbl/CSUTLDTC.cbl:65, app/cbl/CSUTLDTC.cbl:97-98, app/cbl/CORPT00C.cbl:132-136 |
| TIRC-BR-143 | Report insufficient date data | historical artifact | WHEN the date service (CEEDAYS) reports insufficient data in the date (FC-INSUFFICIENT-DATA), THE date validation routine SHALL return the text 'Insufficient' with severity 0003 and message number 2507; neither calling screen reads this text. | medium | app/cbl/CSUTLDTC.cbl:131-132, app/cbl/CSUTLDTC.cbl:63, app/cbl/CSUTLDTC.cbl:97-98, app/cbl/CORPT00C.cbl:132-136 |
| TIRC-BR-144 | Report invalid date format mask | historical artifact | WHEN the date service reports that the date format mask is invalid (feedback code X'000309D659C3C5C5'), THE date validation utility SHALL set the result text (WS-RESULT) to 'Bad Pic String '; no calling screen in the source shows this text. | medium | app/cbl/CSUTLDTC.cbl:68, app/cbl/CSUTLDTC.cbl:141-142, app/cbl/CSUTLDTC.cbl:97-98, app/cbl/COTRN02C.cbl:397-407 |
| TIRC-BR-145 | Report unrecognized feedback as invalid date | historical artifact | WHEN the date service's feedback code matches none of the recognised outcomes (valid, insufficient data, bad date value, invalid era, unsupported range, invalid month, bad picture string, non-numeric data, year-in-era zero), THE date validation utility SHALL set the result text (WS-RESULT) to 'Date is invalid'; no calling screen in the source shows this text. | medium | app/cbl/CSUTLDTC.cbl:128-149, app/cbl/CSUTLDTC.cbl:97-98, app/cbl/COTRN02C.cbl:397-407, app/cbl/CORPT00C.cbl:396-406 |

### Worked examples

- TIRC-BR-139: date entered = 0000-01-15; date format = YYYY-MM-DD; date service feedback = year-in-era zero (X'000309D959C3C5C5') → The result text is 'YearInEra is 0'; the screen rejects the date because of the severity, not because of this text.
- TIRC-BR-140: date entered = 2024-AB-15; date format = YYYY-MM-DD; date service feedback = non-numeric data (X'000309D859C3C5C5') → The result text is 'Nonnumeric data'; the screen rejects the date because of the severity, not because of this text.
- TIRC-BR-141: date entered = 1500-01-01; date format = YYYY-MM-DD; date service feedback = unsupported range (X'000309D159C3C5C5') → The result text is 'Unsupp. Range'; the calling screens accept the date anyway because message number 2513 is exempted.
- TIRC-BR-142: date format = YYYY-MM-DD; date service feedback = invalid era (X'000309CD59C3C5C5') → The result text is 'Invalid Era'; the screen rejects the date because of the severity, not because of this text.
- TIRC-BR-143: date entered = 2024-01-; date format = YYYY-MM-DD; date service feedback = insufficient data (X'000309CB59C3C5C5') → The result text is 'Insufficient'; the screen rejects the date because of the severity, not because of this text.
- TIRC-BR-144: Date format mask = QQQQ-ZZ-WW; Date service feedback = X'000309D659C3C5C5' → The result text is 'Bad Pic String '. Callers act only on the non-zero severity and the message number.
- TIRC-BR-145: Date = 2024-13-45; Date service feedback = a code not in the recognised list → The result text is 'Date is invalid'. The severity and message number go back to the caller, which decides from those alone.

## Decision tables

#### Date service outcome to date check result

| Date service outcome | Result text, severity and message number returned | Rule |
|---|---|---|
| Year within era is zero | 'YearInEra is 0 ', severity 0003, message 2521 | TIRC-BR-139 |
| Non-numeric data | 'Nonnumeric data', severity 0003, message 2520 | TIRC-BR-140 |
| Unsupported range | 'Unsupp. Range ', severity 0003, message 2513 | TIRC-BR-141 |
| Invalid era | 'Invalid Era ', severity 0003, message 2509 | TIRC-BR-142 |
| Insufficient data | 'Insufficient', severity 0003, message 2507 | TIRC-BR-143 |
| Invalid date format mask | Result text 'Bad Pic String ' | TIRC-BR-144 |
| None of the recognised outcomes | Result text 'Date is invalid' | TIRC-BR-145 |
| Bad date value | **Gap:** Recognised outcome, but no rule gives its result text, severity or message number. | |
| Invalid month | **Gap:** Recognised outcome, but no rule gives its result text, severity or message number. | |
| Valid | **Gap:** No rule gives the result text for a valid date; only severity '0000' is implied by the Transaction Add checks. | |
| Invalid date format mask | **Gap:** No rule gives the severity or message number for this outcome. | |


## Design notes

None.

## Open questions

- SME-223: The date check reports its results through mainframe-specific codes. What result codes should the new date check return, while keeping the same messages for the operator? (Architecture team) On TIRC-BR-139, TIRC-BR-140, TIRC-BR-141, TIRC-BR-142, TIRC-BR-143, TIRC-BR-145, TIRC-BR-144.
- SME-224: In the date check, a result of all zeros is labelled in the code as an invalid date, yet it produces 'Date is valid'. Please confirm that an all-zero result must always mean the date is valid. (Business analyst) On TIRC-BR-139, TIRC-BR-140, TIRC-BR-141, TIRC-BR-142, TIRC-BR-143, TIRC-BR-145, TIRC-BR-144.
- DEF-129: Confirm this is deliberate: Both callers (add transaction and transaction report screens) treat message number 2513 as acceptable even though severity is not 0000, so a date the date service reports as outside its supported range is accepted as valid. (Subject-matter expert) On TIRC-BR-141.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (7 in all).