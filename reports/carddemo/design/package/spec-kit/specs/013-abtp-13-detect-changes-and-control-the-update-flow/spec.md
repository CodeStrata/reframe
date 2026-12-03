# Feature specification: Detect changes and control the update flow

**Feature:** ABTP-C13 · Account Balance and Transaction Processing · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ABTP-C13)

As an account maintenance operator, I want the system to tell me whether I changed anything, validate my changes and ask me to confirm before saving, so that only real, valid changes are saved.

When an operator resubmits an account shown for update, the system works out whether anything actually changed, validates real changes and asks the operator to confirm with F5 before anything is saved. It is for account maintenance operators. It must never save, or demand validation, when nothing changed, and must never move to confirmation while any field fails.

**Acceptance scenarios:**

1. **Given** fetched last name: Smith; screen last name: "SMITH ", **when** the Account Update processes these inputs, **then** Treated as unchanged (ABTP-C13-AC-01)
2. **Given** fetched credit limit: 5000.00; screen credit limit: 6000.00, **when** the Account Update processes these inputs, **then** A change is detected (ABTP-C13-AC-02)
3. **Given** credit limit: changed 5000.00 to 6000.00; all other fields: valid, **when** the Account Update processes these inputs, **then** Message 'Changes validated.Press F5 to save' (ABTP-C13-AC-03)
4. **Given** change state: 'N' (awaiting confirmation); key pressed: F5, **when** the Account Update processes these inputs, **then** Field validation is not repeated; processing goes on to the save (ABTP-C13-AC-04)
5. **Given** Credit limit entered: abc; Current balance entered: (blank), **when** the Account Update screen processes these inputs, **then** Only 'Credit Limit is not valid' is shown. (ABTP-C13-AC-05)
6. **Given** An account is shown for update and the operator retypes the first name 'john ' where 'JOHN' was fetched, leaving every other value as fetched, **when** The operator presses Enter, **then** The message 'No change detected with respect to values fetched.' is shown, no field is validated or flagged, nothing is saved and the prompt stays 'Update account details presented above.' (ABTP-C13-AC-06)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C13-N-01**: The system shall decide whether the operator changed an account or its customer by comparing every shown value with the value fetched, ignoring case and surrounding spaces for names, addresses, state, country, ZIP, group, government ID, account status and primary-holder flag, and requiring an exact match for amounts, dates, phones, SSN, FICO score and EFT account. (restates ABTP-REQ-F-106)
- **ABTP-C13-N-02**: The system shall tell the operator 'No change detected with respect to values fetched.' when nothing changed, save nothing and keep prompting 'Update account details presented above.' (restates ABTP-REQ-F-107)
- **ABTP-C13-N-03**: The system shall validate every account and customer field of a real change and offer 'Changes validated.Press F5 to save' only when no field fails, without re-validating changes that are already validated or saved. (restates ABTP-REQ-F-108, ABTP-REQ-F-109)
- **ABTP-C13-N-04**: The system shall flag every field that fails validation but show only the message of the first failing field in screen order (status, open date, credit limit, expiry date, cash credit limit, reissue date, current balance, cycle credit, cycle debit, then customer fields). (restates ABTP-REQ-F-110)

## Requirements

### Functional requirements

- **ABTP-REQ-F-106** (business rule): The system shall decide whether the operator changed an account or its customer by comparing every shown value with the value fetched, ignoring case and surrounding spaces for names, addresses, state, country, ZIP, group, government ID, account status and primary-holder flag, and requiring an exact match for amounts, dates, phones, SSN, FICO score and EFT account. *As built today:* When an operator presses Enter on an account already shown for update, the system shall compare every account and customer value on the screen with the values fetched from the files, treating names, addresses, state, country, ZIP, group, government ID, account status and primary-holder flag as equal if they match ignoring case and leading/trailing spaces, and all other values (amounts, dates, phones, SSN, FICO, EFT account) as equal only if exactly equal. Rules: ABTP-BR-129.
- **ABTP-REQ-F-107** (business rule): The system shall tell the operator 'No change detected with respect to values fetched.' when nothing changed, save nothing and keep prompting 'Update account details presented above.' *As built today:* When every screen value matches the fetched value under these comparisons, the system shall show the message 'No change detected with respect to values fetched.', run no field validation, save nothing and keep prompting 'Update account details presented above.' Rules: ABTP-BR-130.
- **ABTP-REQ-F-108** (business rule): The system shall validate every account and customer field of a real change and offer 'Changes validated.Press F5 to save' only when no field fails, without re-validating changes that are already validated or saved. *As built today:* While the changes are not awaiting confirmation or saved, when a change is detected, the system shall mark the changes as not yet accepted (state 'E') and validate every account and customer field, moving to 'Changes validated.Press F5 to save' (state 'N') only if no field fails. Rules: ABTP-BR-131.
- **ABTP-REQ-F-109** (design note): The system shall validate every account and customer field of a real change and offer 'Changes validated.Press F5 to save' only when no field fails, without re-validating changes that are already validated or saved. *As built today:* While changes have already been validated and are awaiting the operator's F5 confirmation (change state 'N') or have been saved (state 'C'), the system shall clear the field validation flags and skip the field-by-field validation. Rules: ABTP-BR-132.
- **ABTP-REQ-F-110** (formatting): The system shall flag every field that fails validation but show only the message of the first failing field in screen order (status, open date, credit limit, expiry date, cash credit limit, reissue date, current balance, cycle credit, cycle debit, then customer fields). *As built today:* When several fields fail validation on one submission, the system shall show only the message of the first failing field in screen order (status, open date, credit limit, expiry date, cash credit limit, reissue date, current balance, cycle credit, cycle debit, then customer fields), while flagging every failing field as in error. Rules: ABTP-BR-133, ABTP-BR-134.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-129 | Detect changes between old and new details | business rule | WHEN an operator presses Enter on an account already shown for update, THE Account Update SHALL compare every account and customer value on the screen with the values fetched from the files, treating names, addresses, state, country, ZIP, group, government ID, account status and primary-holder flag as equal if they match ignoring case and leading/trailing spaces, and all other values (amounts, dates, phones, SSN, FICO, EFT account) only if exactly equal. | high | app/cbl/COACTUPC.cbl:1429-1470, app/cbl/COACTUPC.cbl:1663-1676, app/cbl/COACTUPC.cbl:1681-1775, app/cbl/COACTUPC.cbl:168-170 |
| ABTP-BR-130 | Compare new values with fetched values | business rule | WHEN every screen value matches the fetched value under these comparisons, THE Account Update SHALL show the message 'No change detected with respect to values fetched.', run no field validation, save nothing and keep prompting 'Update account details presented above.' | high | app/cbl/COACTUPC.cbl:1429-1470, app/cbl/COACTUPC.cbl:1663-1676, app/cbl/COACTUPC.cbl:1681-1775, app/cbl/COACTUPC.cbl:168-170 |
| ABTP-BR-131 | Decide whether edits are needed | business rule | WHEN a change is detected and the changes are not awaiting confirmation or saved, THE Account Update SHALL mark the changes as not yet accepted (state 'E') and validate every account and customer field, moving to 'Changes validated.Press F5 to save' (state 'N') only if no field fails. | high | app/cbl/COACTUPC.cbl:1429-1470, app/cbl/COACTUPC.cbl:1663-1676, app/cbl/COACTUPC.cbl:1681-1775, app/cbl/COACTUPC.cbl:168-170 |
| ABTP-BR-132 | Stop editing when nothing new to validate | design note | WHEN changes have already been validated and are awaiting the operator's F5 confirmation (change state 'N') or have been saved (state 'C'), THE Account Update SHALL clear the field validation flags and skip the field-by-field validation. | high | app/cbl/COACTUPC.cbl:1429-1470, app/cbl/COACTUPC.cbl:1663-1676, app/cbl/COACTUPC.cbl:1681-1775, app/cbl/COACTUPC.cbl:168-170 |
| ABTP-BR-133 | Require alphabetic-only value | formatting | WHEN several fields fail validation, THE Account Update SHALL show only the message of the first failing field in screen order, while flagging every failing field as in error. | high | app/cbl/COACTUPC.cbl:1555-1578, app/cbl/COACTUPC.cbl:1898-1951, app/cbl/COACTUPC.cbl:2012-2056, app/cbl/COACTUPC.cbl:585-592 |
| ABTP-BR-134 | Validate signed currency amount | formatting | WHEN several fields fail validation on one submission, THE Account Update screen SHALL show only the message for the first field that failed, checking in screen order (status, open date, credit limit, expiry date, cash credit limit, reissue date, current balance, cycle credit, cycle debit, then customer fields). | high | app/cbl/COACTUPC.cbl:1072-1140, app/cbl/COACTUPC.cbl:1460-1527, app/cbl/COACTUPC.cbl:2180-2223, app/cbl/COACTUPC.cbl:1681-1705 |

### Key entities

- CSMSG02Y (file record)
- CVACT01Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSLKPCDY (working storage)
- CSMSG01Y (working storage)
- CSSETATY (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CSUTLDPY (working storage)
- CSUTLDWY (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- SME-061: Where is the complete official list of valid state and ZIP-code-prefix pairs? The old system's check is described as rough and gives only examples. Should the new system keep this check, or use a stricter ZIP-code check instead? (Data governance) On ABTP-BR-133, ABTP-BR-134.
- SME-062: Are customer phone numbers optional? Should a phone number count as 'not supplied' only when all three parts (area code, prefix and line number) are blank? Today, a number with a blank area code and prefix but a filled-in line number is accepted as empty. (Customer data owner) On ABTP-BR-133.
- SME-063: Where is the complete official list of valid North American area codes (about 400 codes, from 201 to 989) that phone numbers must be checked against? (Data governance) On ABTP-BR-133.
- SME-069: Should the second and third parts of a social security number be checked only when the first part passes its check, or always? (Business analyst) On ABTP-BR-133.
- SME-070: What limits apply to account amounts? Must the credit limit be positive, and must the cash credit limit be no higher than the credit limit? Should operators be able to edit the current balance and the current-cycle credit and debit totals directly? (Credit policy owner) On ABTP-BR-134.
- DEF-044: Is this intended? The cycle credit and cycle debit amounts are named 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit' in their error messages, though they are cycle totals, not limits. (Subject-matter expert) On ABTP-BR-134.

### Decision table gaps

- Update flow on Enter: Both R49 and R50 could apply; the rules do not say whether the 'No change detected' message is shown while changes await confirmation or after they are saved.
