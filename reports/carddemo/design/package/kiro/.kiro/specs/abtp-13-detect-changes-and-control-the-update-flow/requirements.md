# Requirements: Detect changes and control the update flow (ABTP-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk high

## Introduction

When an operator resubmits an account shown for update, the system works out whether anything actually changed, validates real changes and asks the operator to confirm with F5 before anything is saved. It is for account maintenance operators. It must never save, or demand validation, when nothing changed, and must never move to confirmation while any field fails.

**User story:** As an account maintenance operator, I want the system to tell me whether I changed anything, validate my changes and ask me to confirm before saving, so that only real, valid changes are saved.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C13-N-01**: The system shall decide whether the operator changed an account or its customer by comparing every shown value with the value fetched, ignoring case and surrounding spaces for names, addresses, state, country, ZIP, group, government ID, account status and primary-holder flag, and requiring an exact match for amounts, dates, phones, SSN, FICO score and EFT account. (restates ABTP-REQ-F-106)
- **ABTP-C13-N-02**: The system shall tell the operator 'No change detected with respect to values fetched.' when nothing changed, save nothing and keep prompting 'Update account details presented above.' (restates ABTP-REQ-F-107)
- **ABTP-C13-N-03**: The system shall validate every account and customer field of a real change and offer 'Changes validated.Press F5 to save' only when no field fails, without re-validating changes that are already validated or saved. (restates ABTP-REQ-F-108, ABTP-REQ-F-109)
- **ABTP-C13-N-04**: The system shall flag every field that fails validation but show only the message of the first failing field in screen order (status, open date, credit limit, expiry date, cash credit limit, reissue date, current balance, cycle credit, cycle debit, then customer fields). (restates ABTP-REQ-F-110)

## Requirements

### Requirement 1: ABTP-REQ-F-106 (business rule)

**Business need (ABTP-C13-N-01):** The system shall decide whether the operator changed an account or its customer by comparing every shown value with the value fetched, ignoring case and surrounding spaces for names, addresses, state, country, ZIP, group, government ID, account status and primary-holder flag, and requiring an exact match for amounts, dates, phones, SSN, FICO score and EFT account.

**As built today:** When an operator presses Enter on an account already shown for update, the system shall compare every account and customer value on the screen with the values fetched from the files, treating names, addresses, state, country, ZIP, group, government ID, account status and primary-holder flag as equal if they match ignoring case and leading/trailing spaces, and all other values (amounts, dates, phones, SSN, FICO, EFT account) as equal only if exactly equal.

#### Acceptance criteria

1. When an operator presses Enter on an account already shown for update, the system shall compare every account and customer value on the screen with the values fetched from the files, treating names, addresses, state, country, ZIP, group, government ID, account status and primary-holder flag as equal if they match ignoring case and leading/trailing spaces, and all other values (amounts, dates, phones, SSN, FICO, EFT account) as equal only if exactly equal. (rules ABTP-BR-129)
2. GIVEN fetched last name: Smith; screen last name: "SMITH " WHEN the Account Update processes these inputs THEN Treated as unchanged (ABTP-C13-AC-01; ABTP-BR-129) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN fetched credit limit: 5000.00; screen credit limit: 6000.00 WHEN the Account Update processes these inputs THEN A change is detected (ABTP-C13-AC-02; ABTP-BR-129) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: ABTP-REQ-F-107 (business rule)

**Business need (ABTP-C13-N-02):** The system shall tell the operator 'No change detected with respect to values fetched.' when nothing changed, save nothing and keep prompting 'Update account details presented above.'

**As built today:** When every screen value matches the fetched value under these comparisons, the system shall show the message 'No change detected with respect to values fetched.', run no field validation, save nothing and keep prompting 'Update account details presented above.'

#### Acceptance criteria

1. When every screen value matches the fetched value under these comparisons, the system shall show the message 'No change detected with respect to values fetched.', run no field validation, save nothing and keep prompting 'Update account details presented above.' (rules ABTP-BR-130)
2. GIVEN An account is shown for update and the operator retypes the first name 'john ' where 'JOHN' was fetched, leaving every other value as fetched WHEN The operator presses Enter THEN The message 'No change detected with respect to values fetched.' is shown, no field is validated or flagged, nothing is saved and the prompt stays 'Update account details presented above.' (ABTP-C13-AC-06; ABTP-BR-130)

### Requirement 3: ABTP-REQ-F-108 (business rule)

**Business need (ABTP-C13-N-03):** The system shall validate every account and customer field of a real change and offer 'Changes validated.Press F5 to save' only when no field fails, without re-validating changes that are already validated or saved.

**As built today:** While the changes are not awaiting confirmation or saved, when a change is detected, the system shall mark the changes as not yet accepted (state 'E') and validate every account and customer field, moving to 'Changes validated.Press F5 to save' (state 'N') only if no field fails.

#### Acceptance criteria

1. While the changes are not awaiting confirmation or saved, when a change is detected, the system shall mark the changes as not yet accepted (state 'E') and validate every account and customer field, moving to 'Changes validated.Press F5 to save' (state 'N') only if no field fails. (rules ABTP-BR-131)
2. GIVEN credit limit: changed 5000.00 to 6000.00; all other fields: valid WHEN the Account Update processes these inputs THEN Message 'Changes validated.Press F5 to save' (ABTP-C13-AC-03; ABTP-BR-131) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: ABTP-REQ-F-109 (design note)

**Business need (ABTP-C13-N-03):** The system shall validate every account and customer field of a real change and offer 'Changes validated.Press F5 to save' only when no field fails, without re-validating changes that are already validated or saved.

**As built today:** While changes have already been validated and are awaiting the operator's F5 confirmation (change state 'N') or have been saved (state 'C'), the system shall clear the field validation flags and skip the field-by-field validation.

#### Acceptance criteria

1. While changes have already been validated and are awaiting the operator's F5 confirmation (change state 'N') or have been saved (state 'C'), the system shall clear the field validation flags and skip the field-by-field validation. (rules ABTP-BR-132)
2. GIVEN change state: 'N' (awaiting confirmation); key pressed: F5 WHEN the Account Update processes these inputs THEN Field validation is not repeated; processing goes on to the save (ABTP-C13-AC-04; ABTP-BR-132) *Legacy interaction: F5, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: ABTP-REQ-F-110 (formatting)

**Business need (ABTP-C13-N-04):** The system shall flag every field that fails validation but show only the message of the first failing field in screen order (status, open date, credit limit, expiry date, cash credit limit, reissue date, current balance, cycle credit, cycle debit, then customer fields).

**As built today:** When several fields fail validation on one submission, the system shall show only the message of the first failing field in screen order (status, open date, credit limit, expiry date, cash credit limit, reissue date, current balance, cycle credit, cycle debit, then customer fields), while flagging every failing field as in error.

#### Acceptance criteria

1. When several fields fail validation on one submission, the system shall show only the message of the first failing field in screen order (status, open date, credit limit, expiry date, cash credit limit, reissue date, current balance, cycle credit, cycle debit, then customer fields), while flagging every failing field as in error. (rules ABTP-BR-133, ABTP-BR-134)
2. GIVEN Credit limit entered: abc; Current balance entered: (blank) WHEN the Account Update screen processes these inputs THEN Only 'Credit Limit is not valid' is shown. (ABTP-C13-AC-05; ABTP-BR-134)
