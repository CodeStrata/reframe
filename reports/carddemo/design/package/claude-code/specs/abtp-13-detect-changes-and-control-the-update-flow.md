# Detect changes and control the update flow (ABTP-C13)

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

## Screens and components

### Update account (S-ACCOUNT-EDIT)

Change an account's status, dates, limits and balances and its customer's personal and contact details; every field is checked, the changes are reviewed against the stored values in a dialog, and then saved as one unit.

Prototype: `ui-reference/index.html#/S-ACCOUNT-EDIT`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Fix these fields | message | Error summary at the top of the form after Review: every failing field listed in screen order, each a link that moves focus to the field, first error first; each field also shows its own message beside it |  |  | ABTP-REQ-F-110 |
| Review changes | button | Compares the entries with the stored values; if nothing changed shows 'No change detected with respect to values fetched.'; otherwise checks every field and, when all pass, opens the review dialog |  |  |  |
| Save these changes? | dialog | Each changed field with its stored and new value; the form behind cannot be edited while it is open. Save changes, or Back to editing (Esc). |  |  | ABTP-REQ-F-109 |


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
| ABTP-BR-129 | Detect changes between old and new details | business rule | WHEN an operator presses Enter on an account already shown for update, THE Account Update SHALL compare every account and customer value on the screen with the values fetched from the files, treating names, addresses, state, country, ZIP, group, government ID, account status and primary-holder flag as equal if they match ignoring case and leading/trailing spaces, and all other values (amounts, dates, phones, SSN, FICO, EFT account) only if exactly equal. | high | app/cbl/COACTUPC.cbl:1429-1470, app/cbl/COACTUPC.cbl:1663-1676, app/cbl/COACTUPC.cbl:1681-1775, app/cbl/COACTUPC.cbl:168-170 |
| ABTP-BR-130 | Compare new values with fetched values | business rule | WHEN every screen value matches the fetched value under these comparisons, THE Account Update SHALL show the message 'No change detected with respect to values fetched.', run no field validation, save nothing and keep prompting 'Update account details presented above.' | high | app/cbl/COACTUPC.cbl:1429-1470, app/cbl/COACTUPC.cbl:1663-1676, app/cbl/COACTUPC.cbl:1681-1775, app/cbl/COACTUPC.cbl:168-170 |
| ABTP-BR-131 | Decide whether edits are needed | business rule | WHEN a change is detected and the changes are not awaiting confirmation or saved, THE Account Update SHALL mark the changes as not yet accepted (state 'E') and validate every account and customer field, moving to 'Changes validated.Press F5 to save' (state 'N') only if no field fails. | high | app/cbl/COACTUPC.cbl:1429-1470, app/cbl/COACTUPC.cbl:1663-1676, app/cbl/COACTUPC.cbl:1681-1775, app/cbl/COACTUPC.cbl:168-170 |
| ABTP-BR-132 | Stop editing when nothing new to validate | design note | WHEN changes have already been validated and are awaiting the operator's F5 confirmation (change state 'N') or have been saved (state 'C'), THE Account Update SHALL clear the field validation flags and skip the field-by-field validation. | high | app/cbl/COACTUPC.cbl:1429-1470, app/cbl/COACTUPC.cbl:1663-1676, app/cbl/COACTUPC.cbl:1681-1775, app/cbl/COACTUPC.cbl:168-170 |
| ABTP-BR-133 | Require alphabetic-only value | formatting | WHEN several fields fail validation, THE Account Update SHALL show only the message of the first failing field in screen order, while flagging every failing field as in error. | high | app/cbl/COACTUPC.cbl:1555-1578, app/cbl/COACTUPC.cbl:1898-1951, app/cbl/COACTUPC.cbl:2012-2056, app/cbl/COACTUPC.cbl:585-592 |
| ABTP-BR-134 | Validate signed currency amount | formatting | WHEN several fields fail validation on one submission, THE Account Update screen SHALL show only the message for the first field that failed, checking in screen order (status, open date, credit limit, expiry date, cash credit limit, reissue date, current balance, cycle credit, cycle debit, then customer fields). | high | app/cbl/COACTUPC.cbl:1072-1140, app/cbl/COACTUPC.cbl:1460-1527, app/cbl/COACTUPC.cbl:2180-2223, app/cbl/COACTUPC.cbl:1681-1705 |

### Worked examples

- ABTP-BR-129: fetched last name = Smith; screen last name = SMITH → Treated as unchanged
- ABTP-BR-129: fetched credit limit = 5000.00; screen credit limit = 6000.00 → A change is detected
- ABTP-BR-131: credit limit = changed 5000.00 to 6000.00; all other fields = valid → Message 'Changes validated.Press F5 to save'
- ABTP-BR-132: change state = 'N' (awaiting confirmation); key pressed = F5 → Field validation is not repeated; processing goes on to the save
- ABTP-BR-134: Credit limit entered = abc; Current balance entered = (blank) → Only 'Credit Limit is not valid' is shown.

## Decision tables

#### Update flow on Enter

| Change detected against fetched values | Change state | All fields pass validation | Result | Rule |
|---|---|---|---|---|
| No | any | not checked | Show 'No change detected with respect to values fetched.', save nothing, keep prompting 'Update account details presented above.' | ABTP-BR-130 |
| Yes | not awaiting confirmation or saved | Yes | Move to state 'N' with 'Changes validated.Press F5 to save' | ABTP-BR-131 |
| Yes | not awaiting confirmation or saved | No | Stay in state 'E' (changes not yet accepted) | ABTP-BR-131 |
| any | awaiting F5 confirmation ('N') or saved ('C') | not checked | Clear field validation flags and skip field-by-field validation | ABTP-BR-132 |
| No | awaiting F5 confirmation ('N') or saved ('C') | not checked | **Gap:** Both R49 and R50 could apply; the rules do not say whether the 'No change detected' message is shown while changes await confirmation or after they are saved. | |


## Design notes

- ABTP-BR-132: Keep the change state (not validated / validated awaiting confirmation / saved) with the operator's edit session; when it is 'validated awaiting confirmation' or 'saved', a resubmission clears the field error flags and skips field validation instead of running it again.

## Open questions

- SME-061: Where is the complete official list of valid state and ZIP-code-prefix pairs? The old system's check is described as rough and gives only examples. Should the new system keep this check, or use a stricter ZIP-code check instead? (Data governance) On ABTP-BR-133, ABTP-BR-134.
- SME-062: Are customer phone numbers optional? Should a phone number count as 'not supplied' only when all three parts (area code, prefix and line number) are blank? Today, a number with a blank area code and prefix but a filled-in line number is accepted as empty. (Customer data owner) On ABTP-BR-133.
- SME-063: Where is the complete official list of valid North American area codes (about 400 codes, from 201 to 989) that phone numbers must be checked against? (Data governance) On ABTP-BR-133.
- SME-069: Should the second and third parts of a social security number be checked only when the first part passes its check, or always? (Business analyst) On ABTP-BR-133.
- SME-070: What limits apply to account amounts? Must the credit limit be positive, and must the cash credit limit be no higher than the credit limit? Should operators be able to edit the current balance and the current-cycle credit and debit totals directly? (Credit policy owner) On ABTP-BR-134.
- DEF-044: Is this intended? The cycle credit and cycle debit amounts are named 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit' in their error messages, though they are cycle totals, not limits. (Subject-matter expert) On ABTP-BR-134.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (6 in all).
