# Validate account changes before saving (ABTP-C20)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk medium

## Introduction

Validates every account and customer field once the operator has really changed something, including that the ZIP code fits the state, and decides whether the change can go forward to confirmation. It serves account maintenance operators. It must never offer to save a change that failed any check, nor treat an unchanged screen as a change.

**User story:** As an account maintenance operator, I want my changes to an account and its customer validated before I can save them, so that only checked, intended changes reach the account and customer records.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C20-N-01**: The system shall validate every account and customer field of a changed account and keep it in error with 'Update account details presented above.' and the error message if any check fails. (restates ABTP-REQ-F-166, ABTP-REQ-F-169)
- **ABTP-C20-N-02**: The system shall tell the operator 'No change detected with respect to values fetched.' and keep showing the details when Enter is pressed without changes. (restates ABTP-REQ-F-167)
- **ABTP-C20-N-03**: The system shall mark a change that passes every check as validated but not confirmed and show 'Changes validated.Press F5 to save'. (restates ABTP-REQ-F-168, ABTP-REQ-F-169)
- **ABTP-C20-N-04**: The system shall accept a valid state and ZIP only if the state code with the first two ZIP digits is in the valid state/ZIP-prefix list, otherwise reject both with 'Invalid zip code for state', and make this check only when both passed their own checks. (restates ABTP-REQ-F-170, ABTP-REQ-F-171)

## Requirements

### Requirement 1: ABTP-REQ-F-166 (business rule)

**Business need (ABTP-C20-N-01):** The system shall validate every account and customer field of a changed account and keep it in error with 'Update account details presented above.' and the error message if any check fails.

**As built today:** When account details are shown and the operator's entries differ from the stored values, the system shall validate every account and customer field and, if any check fails, keep the screen in error state ('E') with 'Update account details presented above.' and the error message.

#### Acceptance criteria

1. When account details are shown and the operator's entries differ from the stored values, the system shall validate every account and customer field and, if any check fails, keep the screen in error state ('E') with 'Update account details presented above.' and the error message. (rules ABTP-BR-189)
2. GIVEN account status typed: X WHEN the account update processes these inputs THEN State 'E'; error 'Account Active Status must be Y or N' shown; nothing saved (ABTP-C20-AC-01; ABTP-BR-189)

### Requirement 2: ABTP-REQ-F-167 (business rule)

**Business need (ABTP-C20-N-02):** The system shall tell the operator 'No change detected with respect to values fetched.' and keep showing the details when Enter is pressed without changes.

**As built today:** When account details are shown and the operator presses Enter without changing any value, the system shall stay in show-details state ('S') and show 'No change detected with respect to values fetched.'.

#### Acceptance criteria

1. When account details are shown and the operator presses Enter without changing any value, the system shall stay in show-details state ('S') and show 'No change detected with respect to values fetched.'. (rules ABTP-BR-190)
2. GIVEN fields changed: none WHEN the account update processes these inputs THEN 'No change detected with respect to values fetched.'; no save (ABTP-C20-AC-02; ABTP-BR-190) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: ABTP-REQ-F-168 (business rule)

**Business need (ABTP-C20-N-03):** The system shall mark a change that passes every check as validated but not confirmed and show 'Changes validated.Press F5 to save'.

**As built today:** When the changed entries pass every check, the system shall mark the changes as validated but not confirmed (state 'N') and show 'Changes validated.Press F5 to save'.

#### Acceptance criteria

1. When the changed entries pass every check, the system shall mark the changes as validated but not confirmed (state 'N') and show 'Changes validated.Press F5 to save'. (rules ABTP-BR-191)
2. GIVEN credit limit typed: 7500.00; other fields: valid WHEN the account update processes these inputs THEN 'Changes validated.Press F5 to save'; nothing saved yet (ABTP-C20-AC-03; ABTP-BR-191) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: ABTP-REQ-F-169 (business rule)

**Business need (ABTP-C20-N-01, ABTP-C20-N-03):** The system shall validate every account and customer field of a changed account and keep it in error with 'Update account details presented above.' and the error message if any check fails. The system shall mark a change that passes every check as validated but not confirmed and show 'Changes validated.Press F5 to save'.

**As built today:** When all checks on a changed account have finished, the system shall leave the change marked in error ('E') if any check failed, or mark it as valid and awaiting the user's confirmation ('N') if none failed.

#### Acceptance criteria

1. When all checks on a changed account have finished, the system shall leave the change marked in error ('E') if any check failed, or mark it as valid and awaiting the user's confirmation ('N') if none failed. (rules ABTP-BR-192)
2. GIVEN Errors found: none WHEN the account update screen processes these inputs THEN Change marked 'N': valid, waiting for the user to confirm (ABTP-C20-AC-04; ABTP-BR-192)
3. GIVEN FICO Score: 200 WHEN the account update screen processes these inputs THEN Change stays marked 'E' (in error) (ABTP-C20-AC-05; ABTP-BR-192)

### Requirement 5: ABTP-REQ-F-170 (business rule)

**Business need (ABTP-C20-N-04):** The system shall accept a valid state and ZIP only if the state code with the first two ZIP digits is in the valid state/ZIP-prefix list, otherwise reject both with 'Invalid zip code for state', and make this check only when both passed their own checks.

**As built today:** When the state code and ZIP code have each passed their own checks, the system shall accept them only if the state code plus the first two ZIP digits is in the valid state/ZIP-prefix list, and otherwise reject both fields with 'Invalid zip code for state'.

#### Acceptance criteria

1. When the state code and ZIP code have each passed their own checks, the system shall accept them only if the state code plus the first two ZIP digits is in the valid state/ZIP-prefix list, and otherwise reject both fields with 'Invalid zip code for state'. (rules ABTP-BR-193)
2. GIVEN State: TX; Zip: 75001 WHEN the account update screen processes these inputs THEN 'TX75' is in the list; accepted (ABTP-C20-AC-06; ABTP-BR-193)

### Requirement 6: ABTP-REQ-F-171 (business rule)

**Business need (ABTP-C20-N-04):** The system shall accept a valid state and ZIP only if the state code with the first two ZIP digits is in the valid state/ZIP-prefix list, otherwise reject both with 'Invalid zip code for state', and make this check only when both passed their own checks.

**As built today:** When either the state code or the ZIP code has failed its own check, the system shall skip the state/ZIP combination check.

#### Acceptance criteria

1. When either the state code or the ZIP code has failed its own check, the system shall skip the state/ZIP combination check. (rules ABTP-BR-194)
2. GIVEN A changed account with State 'XX' (letters, but not a listed state code) and ZIP 10001 WHEN The change is validated THEN 'State: is not a valid state code' is the state error, the state/ZIP combination check is not made and 'Invalid zip code for state' is not raised (ABTP-C20-AC-07; ABTP-BR-194)
3. GIVEN A changed account with State 'NY' and ZIP 00000 WHEN The change is validated THEN The ZIP fails its own check with 'Zip must not be zero.', the state/ZIP combination check is not made and 'Invalid zip code for state' is not raised (ABTP-C20-AC-08; ABTP-BR-194)

## Screens and components

### Update account (S-ACCOUNT-EDIT)

Change an account's status, dates, limits and balances and its customer's personal and contact details; every field is checked, the changes are reviewed against the stored values in a dialog, and then saved as one unit.

Prototype: `ui-reference/index.html#/S-ACCOUNT-EDIT`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Status | message | Where the update stands: 'Enter or update id of account to update', 'Update account details presented above.', 'Changes validated. Review and save.', 'Changes committed to database' |  |  |  |
| Fix these fields | message | Error summary at the top of the form after Review: every failing field listed in screen order, each a link that moves focus to the field, first error first; each field also shows its own message beside it |  |  |  |
| ZIP code | text | 5-digit ZIP code | Required: 'Zip must be supplied.' Digits only: 'Zip must be all numeric.' Not zero: 'Zip must not be zero.' The state and the first two ZIP digits must agree, else both are flagged: 'Invalid zip code for state'. |  | ABTP-REQ-F-170, ABTP-REQ-F-171 |
| Review changes | button | Compares the entries with the stored values; if nothing changed shows 'No change detected with respect to values fetched.'; otherwise checks every field and, when all pass, opens the review dialog |  |  |  |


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
| ABTP-BR-189 | Validate each changed field | business rule | WHEN account details are shown and the operator's entries differ from the stored values, THE account update SHALL validate every account and customer field and, if any check fails, keep the screen in error state ('E') with 'Update account details presented above.' and the error message. | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |
| ABTP-BR-190 | Request confirmation for valid changes | business rule | WHEN account details are shown and the operator presses Enter without changing any value, THE account update SHALL stay in show-details state ('S') and show 'No change detected with respect to values fetched.'. | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |
| ABTP-BR-191 | Request confirmation for valid changes | business rule | WHEN the changed entries pass every check, THE account update SHALL mark the changes as validated but not confirmed (state 'N') and show 'Changes validated.Press F5 to save'. | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |
| ABTP-BR-192 | Cross-check state and zip, set verdict | business rule | WHEN all checks on a changed account have finished, THE account update screen SHALL leave the change marked in error ('E') if any check failed, or mark it as valid and awaiting the user's confirmation ('N') if none failed. | high | app/cbl/COACTUPC.cbl:1470, app/cbl/COACTUPC.cbl:1594-1612, app/cbl/COACTUPC.cbl:1664-1676, app/cbl/COACTUPC.cbl:2534-2561 |
| ABTP-BR-193 | Validate state and zip prefix combination | business rule | WHEN the state code and ZIP code have each passed their own checks, THE account update screen SHALL accept them only if the state code plus the first two ZIP digits is in the valid state/ZIP-prefix list; otherwise it SHALL reject both fields with 'Invalid zip code for state'. | high | app/cbl/COACTUPC.cbl:1470, app/cbl/COACTUPC.cbl:1594-1612, app/cbl/COACTUPC.cbl:1664-1676, app/cbl/COACTUPC.cbl:2534-2561 |
| ABTP-BR-194 | Cross-check state and zip, set verdict | business rule | WHEN either the state code or the ZIP code has failed its own check, THE account update screen SHALL skip the state/ZIP combination check. | high | app/cbl/COACTUPC.cbl:1470, app/cbl/COACTUPC.cbl:1594-1612, app/cbl/COACTUPC.cbl:1664-1676, app/cbl/COACTUPC.cbl:2534-2561 |

### Worked examples

- ABTP-BR-189: account status typed = X → State 'E'; error 'Account Active Status must be Y or N' shown; nothing saved
- ABTP-BR-190: fields changed = none → 'No change detected with respect to values fetched.'; no save
- ABTP-BR-191: credit limit typed = 7500.00; other fields = valid → 'Changes validated.Press F5 to save'; nothing saved yet
- ABTP-BR-192: Errors found = none → Change marked 'N': valid, waiting for the user to confirm
- ABTP-BR-192: FICO Score = 200 → Change stays marked 'E' (in error)
- ABTP-BR-193: State = TX; Zip = 75001 → 'TX75' is in the list; accepted

## Decision tables

#### Outcome of submitting shown account details

| Entries differ from stored values | All checks pass | Screen state and message | Rule |
|---|---|---|---|
| No | - | Stay in show-details ('S'); 'No change detected with respect to values fetched.' | ABTP-BR-190 |
| Yes | No | Error state ('E'); 'Update account details presented above.' and the error message | ABTP-BR-189 |
| Yes | Yes | Validated, awaiting confirmation ('N'); 'Changes validated.Press F5 to save' | ABTP-BR-191 |


## Design notes

None.

## Open questions

- SME-061: Where is the complete official list of valid state and ZIP-code-prefix pairs? The old system's check is described as rough and gives only examples. Should the new system keep this check, or use a stricter ZIP-code check instead? (Data governance) On ABTP-BR-193, ABTP-BR-194, ABTP-BR-191.
- SME-062: Are customer phone numbers optional? Should a phone number count as 'not supplied' only when all three parts (area code, prefix and line number) are blank? Today, a number with a blank area code and prefix but a filled-in line number is accepted as empty. (Customer data owner) On ABTP-BR-193.
- SME-063: Where is the complete official list of valid North American area codes (about 400 codes, from 201 to 989) that phone numbers must be checked against? (Data governance) On ABTP-BR-193.
- SME-067: When an account update is saved, must the account and customer changes succeed or fail together? Today the account change can be saved even if the customer change then fails. (Architecture team) On ABTP-BR-189, ABTP-BR-191.
- SME-068: How should the account and customer records be locked while an update is saved, and when should the operator see 'Could not lock account record for update'? (Architecture team) On ABTP-BR-189, ABTP-BR-191.
- SME-069: Should the second and third parts of a social security number be checked only when the first part passes its check, or always? (Business analyst) On ABTP-BR-193.
- DEF-046: Confirm this is deliberate: The state/ZIP check looks only at the first two ZIP digits, so it will accept a ZIP that does not belong to the state if its first two digits match. (Subject-matter expert) On ABTP-BR-193, ABTP-BR-194.
- DEF-076: Is this intended? There are three possible defects. (1) If the customer record cannot be locked at save time (only the message 'Could not lock customer record for update' is set), none of the failure outcomes match, so the state becomes 'C' and 'Changes committed to database' is shown although nothing was saved. (2) In state 'N' the field checks are skipped, so values the operator types after validation are saved by F5 without being checked. (3) The decision step's branch for state 'C' can never run, because the main dispatch handles 'C' before that step is reached. (Subject-matter expert) On ABTP-BR-189, ABTP-BR-191.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (8 in all).
