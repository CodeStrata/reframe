# Save confirmed account and customer changes (ABTP-C21)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk medium

## Introduction

Saves validated account and customer changes together, only when the operator confirms with F5, and only if nobody else changed either record in the meantime. It serves account maintenance operators and keeps the account and customer master data consistent. It must never save one record without the other or overwrite another user's change.

**User story:** As an account maintenance operator, I want validated changes saved to the account and customer records together only when I confirm with F5, so that both records stay consistent and other users' changes are not overwritten.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C21-N-01**: The system shall save the account and its customer together as one unit of work when the operator confirms with F5, so either both are updated or neither is. (restates ABTP-REQ-F-172, ABTP-REQ-F-176, ABTP-REQ-F-177)
- **ABTP-C21-N-02**: The system shall not save, and shall show 'Record changed by some one else. Please review' and the current details, when the account or customer changed since it was shown. (restates ABTP-REQ-F-175)
- **ABTP-C21-N-03**: The system shall tell the operator 'Changes unsuccessful. Please try again' with the reason ('Could not lock account record for update' or 'Update of record failed') when the account cannot be locked or the save fails. (restates ABTP-REQ-F-173, ABTP-REQ-F-176, ABTP-REQ-F-177, ABTP-REQ-F-178)
- **ABTP-C21-N-04**: The system shall show 'Could not lock customer record for update', and save nothing, when the customer cannot be locked, marking the update as done rather than failed. (restates ABTP-REQ-F-174)
- **ABTP-C21-N-05**: The system shall confirm a successful save with 'Changes committed to database'. (restates ABTP-REQ-F-179)

## Requirements

### Requirement 1: ABTP-REQ-F-172 (business rule)

**Business need (ABTP-C21-N-01):** The system shall save the account and its customer together as one unit of work when the operator confirms with F5, so either both are updated or neither is.

**As built today:** When the operator presses F5 while validated changes await confirmation, the system shall lock the account record and then the customer record, and rewrite the account and then the customer as one unit of work.

#### Acceptance criteria

1. When the operator presses F5 while validated changes await confirmation, the system shall lock the account record and then the customer record, and rewrite the account and then the customer as one unit of work. (rules ABTP-BR-195)
2. GIVEN account: 00000012345; customer: 000000100; key: F5 WHEN the account update processes these inputs THEN Both records are rewritten and the update is reported as done (state 'C') (ABTP-C21-AC-01; ABTP-BR-195) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: ABTP-REQ-F-173 (error handling)

**Business need (ABTP-C21-N-03):** The system shall tell the operator 'Changes unsuccessful. Please try again' with the reason ('Could not lock account record for update' or 'Update of record failed') when the account cannot be locked or the save fails.

**As built today:** If the account record cannot be locked for update, then the system shall show 'Could not lock account record for update', write nothing and mark the update failed (state 'L').

#### Acceptance criteria

1. If the account record cannot be locked for update, then the system shall show 'Could not lock account record for update', write nothing and mark the update failed (state 'L'). (rules ABTP-BR-196)
2. GIVEN account lock: fails WHEN the account update processes these inputs THEN Message 'Could not lock account record for update'; nothing is written (ABTP-C21-AC-02; ABTP-BR-196)

### Requirement 3: ABTP-REQ-F-174 (error handling)

**Business need (ABTP-C21-N-04):** The system shall show 'Could not lock customer record for update', and save nothing, when the customer cannot be locked, marking the update as done rather than failed.

**As built today:** If the customer record cannot be locked for update, then the system shall show 'Could not lock customer record for update' and write nothing, but mark the update as done (state 'C') instead of failed.

#### Acceptance criteria

1. If the customer record cannot be locked for update, then the system shall show 'Could not lock customer record for update' and write nothing, but mark the update as done (state 'C') instead of failed. (rules ABTP-BR-197)
2. GIVEN account lock: succeeds; customer lock: fails WHEN the account update processes these inputs THEN Message 'Could not lock customer record for update'; nothing is written; the screen is treated as a completed update (ABTP-C21-AC-03; ABTP-BR-197)

### Requirement 4: ABTP-REQ-F-175 (error handling)

**Business need (ABTP-C21-N-02):** The system shall not save, and shall show 'Record changed by some one else. Please review' and the current details, when the account or customer changed since it was shown.

**As built today:** If the locked account or customer record differs from the values first fetched, then the system shall not save, show 'Record changed by some one else. Please review' and return to show-details ('S').

#### Acceptance criteria

1. If the locked account or customer record differs from the values first fetched, then the system shall not save, show 'Record changed by some one else. Please review' and return to show-details ('S'). (rules ABTP-BR-198, ABTP-BR-199)
2. GIVEN credit limit on file at save: changed by another user since fetch WHEN the account update processes these inputs THEN Message 'Record changed by some one else. Please review'; no rewrite (ABTP-C21-AC-04; ABTP-BR-198)

### Requirement 5: ABTP-REQ-F-176 (error handling)

**Business need (ABTP-C21-N-01, ABTP-C21-N-03):** The system shall save the account and its customer together as one unit of work when the operator confirms with F5, so either both are updated or neither is. The system shall tell the operator 'Changes unsuccessful. Please try again' with the reason ('Could not lock account record for update' or 'Update of record failed') when the account cannot be locked or the save fails.

**As built today:** If the account rewrite fails, then the system shall show 'Update of record failed', skip the customer rewrite and mark the update failed (state 'F').

#### Acceptance criteria

1. If the account rewrite fails, then the system shall show 'Update of record failed', skip the customer rewrite and mark the update failed (state 'F'). (rules ABTP-BR-200)
2. GIVEN account rewrite: fails WHEN the account update processes these inputs THEN Message 'Update of record failed'; the customer is not rewritten (ABTP-C21-AC-05; ABTP-BR-200)

### Requirement 6: ABTP-REQ-F-177 (error handling)

**Business need (ABTP-C21-N-01, ABTP-C21-N-03):** The system shall save the account and its customer together as one unit of work when the operator confirms with F5, so either both are updated or neither is. The system shall tell the operator 'Changes unsuccessful. Please try again' with the reason ('Could not lock account record for update' or 'Update of record failed') when the account cannot be locked or the save fails.

**As built today:** If the customer rewrite fails after the account was rewritten, then the system shall show 'Update of record failed', roll back the account rewrite and mark the update failed (state 'F').

#### Acceptance criteria

1. If the customer rewrite fails after the account was rewritten, then the system shall show 'Update of record failed', roll back the account rewrite and mark the update failed (state 'F'). (rules ABTP-BR-201)
2. GIVEN account rewrite: succeeds; customer rewrite: fails WHEN the account update processes these inputs THEN Message 'Update of record failed'; the account change is rolled back (ABTP-C21-AC-06; ABTP-BR-201)

### Requirement 7: ABTP-REQ-F-178 (error handling)

**Business need (ABTP-C21-N-03):** The system shall tell the operator 'Changes unsuccessful. Please try again' with the reason ('Could not lock account record for update' or 'Update of record failed') when the account cannot be locked or the save fails.

**As built today:** If the account record cannot be locked (state 'L') or the update fails (state 'F') after the operator presses F5, then the system shall show 'Changes unsuccessful. Please try again' with the reason, such as 'Could not lock account record for update' or 'Update of record failed'.

#### Acceptance criteria

1. If the account record cannot be locked (state 'L') or the update fails (state 'F') after the operator presses F5, then the system shall show 'Changes unsuccessful. Please try again' with the reason, such as 'Could not lock account record for update' or 'Update of record failed'. (rules ABTP-BR-202)
2. GIVEN state: N; key: F5; account record: held by another user WHEN the account update processes these inputs THEN 'Changes unsuccessful. Please try again'; error 'Could not lock account record for update' (ABTP-C21-AC-07; ABTP-BR-202) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: ABTP-REQ-F-179 (business rule)

**Business need (ABTP-C21-N-05):** The system shall confirm a successful save with 'Changes committed to database'.

**As built today:** When the operator presses F5 to confirm and the save hits none of the lock, changed-record or rewrite failures, the system shall mark the change done (state 'C') and show 'Changes committed to database'.

#### Acceptance criteria

1. When the operator presses F5 to confirm and the save hits none of the lock, changed-record or rewrite failures, the system shall mark the change done (state 'C') and show 'Changes committed to database'. (rules ABTP-BR-203)
2. GIVEN state: N; key: F5; save: succeeds WHEN the account update processes these inputs THEN 'Changes committed to database' (ABTP-C21-AC-08; ABTP-BR-203) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

## Screens and components

### Update account (S-ACCOUNT-EDIT)

Change an account's status, dates, limits and balances and its customer's personal and contact details; every field is checked, the changes are reviewed against the stored values in a dialog, and then saved as one unit.

Prototype: `ui-reference/index.html#/S-ACCOUNT-EDIT`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Save changes | button | Saves the account and then the customer as one unit, after checking nobody else changed them since they were loaded |  |  |  |
| Save result | message | Success: 'Changes committed to database' (then another account can be loaded). Failure: 'Changes unsuccessful. Please try again' with the reason: 'Could not lock account record for update', 'Could not lock customer record for update', 'Update of record failed', or 'Record changed by some one else. Please review' (stored values reloaded) |  |  | ABTP-REQ-F-173, ABTP-REQ-F-174, ABTP-REQ-F-175 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- ABTP-BR-199 Save confirmed changes and map outcome: an exit key.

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
| ABTP-BR-195 | Rewrite account and customer records | business rule | WHEN the operator presses F5 while validated changes await confirmation, THE account update SHALL lock the account record and then the customer record, and rewrite the account and then the customer as one unit of work. | high | app/cbl/COACTUPC.cbl:3888-3946, app/cbl/COACTUPC.cbl:4065-4103, app/cbl/COACTUPC.cbl:2602-2615, app/cbl/COACTUPC.cbl:517-524 |
| ABTP-BR-196 | Account and customer are locked and updated together as one unit | error handling | WHEN the account record cannot be locked for update, THE account update SHALL show 'Could not lock account record for update', write nothing and mark the update failed (state 'L'). | high | app/cbl/COACTUPC.cbl:3888-3946, app/cbl/COACTUPC.cbl:4065-4103, app/cbl/COACTUPC.cbl:2602-2615, app/cbl/COACTUPC.cbl:517-524 |
| ABTP-BR-197 | Account and customer are locked and updated together as one unit | error handling | WHEN the customer record cannot be locked for update, THE account update SHALL show 'Could not lock customer record for update' and write nothing, but mark the update as done (state 'C') instead of failed. | high | app/cbl/COACTUPC.cbl:3888-3946, app/cbl/COACTUPC.cbl:4065-4103, app/cbl/COACTUPC.cbl:2602-2615, app/cbl/COACTUPC.cbl:517-524 |
| ABTP-BR-198 | Account and customer are locked and updated together as one unit | error handling | WHEN the locked account or customer record differs from the values first fetched, THE account update SHALL show 'Record changed by some one else. Please review', write nothing and return to showing details. | high | app/cbl/COACTUPC.cbl:3888-3946, app/cbl/COACTUPC.cbl:4065-4103, app/cbl/COACTUPC.cbl:2602-2615, app/cbl/COACTUPC.cbl:517-524 |
| ABTP-BR-199 | Save confirmed changes and map outcome | legacy interaction | WHEN the operator presses F5 to confirm and the account or customer was changed by someone else since it was shown, THE account update SHALL not save, return to show-details ('S') and show 'Record changed by some one else. Please review'. | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |
| ABTP-BR-200 | Rewrite account and customer records | error handling | WHEN the account rewrite fails, THE account update SHALL show 'Update of record failed', skip the customer rewrite and mark the update failed (state 'F'). | high | app/cbl/COACTUPC.cbl:3888-3946, app/cbl/COACTUPC.cbl:4065-4103, app/cbl/COACTUPC.cbl:2602-2615, app/cbl/COACTUPC.cbl:517-524 |
| ABTP-BR-201 | Rewrite account and customer records | error handling | WHEN the customer rewrite fails after the account was rewritten, THE account update SHALL show 'Update of record failed', roll back the account rewrite and mark the update failed (state 'F'). | high | app/cbl/COACTUPC.cbl:3888-3946, app/cbl/COACTUPC.cbl:4065-4103, app/cbl/COACTUPC.cbl:2602-2615, app/cbl/COACTUPC.cbl:517-524 |
| ABTP-BR-202 | Save confirmed changes and map outcome | error handling | WHEN the operator presses F5 to confirm and the account record cannot be locked (state 'L') or the update fails (state 'F'), THE account update SHALL show 'Changes unsuccessful. Please try again' with the reason, such as 'Could not lock account record for update' or 'Update of record failed'. | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |
| ABTP-BR-203 | Save confirmed changes and map outcome | business rule | WHEN the operator presses F5 to confirm and the save hits none of the failures above, THE account update SHALL mark the change done (state 'C') and show 'Changes committed to database'. | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |

### Worked examples

- ABTP-BR-195: account = 00000012345; customer = 000000100; key = F5 → Both records are rewritten and the update is reported as done (state 'C')
- ABTP-BR-196: account lock = fails → Message 'Could not lock account record for update'; nothing is written
- ABTP-BR-197: account lock = succeeds; customer lock = fails → Message 'Could not lock customer record for update'; nothing is written; the screen is treated as a completed update
- ABTP-BR-198: credit limit on file at save = changed by another user since fetch → Message 'Record changed by some one else. Please review'; no rewrite
- ABTP-BR-199: key = F5; stored balance changed since display = yes → No save; 'Record changed by some one else. Please review'
- ABTP-BR-200: account rewrite = fails → Message 'Update of record failed'; the customer is not rewritten
- ABTP-BR-201: account rewrite = succeeds; customer rewrite = fails → Message 'Update of record failed'; the account change is rolled back
- ABTP-BR-202: state = N; key = F5; account record = held by another user → 'Changes unsuccessful. Please try again'; error 'Could not lock account record for update'
- ABTP-BR-203: state = N; key = F5; save = succeeds → 'Changes committed to database'

## Decision tables

#### Outcome of confirming a save with F5

| Account record locked | Customer record locked | Records unchanged since fetched | Account rewrite succeeds | Customer rewrite succeeds | Save result, state and message | Rule |
|---|---|---|---|---|---|---|
| No | - | - | - | - | Nothing written; state 'L'; 'Could not lock account record for update' ('Changes unsuccessful. Please try again') | ABTP-BR-196 |
| Yes | No | - | - | - | Nothing written; state 'C'; 'Could not lock customer record for update' | ABTP-BR-197 |
| Yes | Yes | No | - | - | Nothing written; back to show-details 'S'; 'Record changed by some one else. Please review' | ABTP-BR-198 |
| Yes | Yes | Yes | No | - | Customer rewrite skipped; state 'F'; 'Update of record failed' | ABTP-BR-200 |
| Yes | Yes | Yes | Yes | No | Account rewrite rolled back; state 'F'; 'Update of record failed' | ABTP-BR-201 |
| Yes | Yes | Yes | Yes | Yes | Both records saved; state 'C'; 'Changes committed to database' | ABTP-BR-203 |


## Design notes

None.

## Open questions

- SME-067: When an account update is saved, must the account and customer changes succeed or fail together? Today the account change can be saved even if the customer change then fails. (Architecture team) On ABTP-BR-201, ABTP-BR-203.
- SME-068: How should the account and customer records be locked while an update is saved, and when should the operator see 'Could not lock account record for update'? (Architecture team) On ABTP-BR-201, ABTP-BR-203.
- SME-071: Is this rule correct: 'when account changes are saved, the account and customer records are locked and updated together as one unit, with a check for changes made by someone else and a rollback on failure'? (Account servicing business owner) On ABTP-BR-201.
- DEF-064: Is this intended? A customer-lock failure is not tested in 2000-DECIDE-ACTION, so it falls into WHEN OTHER and the update is marked done ('C') with the success info message, though nothing was written. Lock messages are also set only when no other message is pending. (Subject-matter expert) On ABTP-BR-201.
- DEF-076: Is this intended? There are three possible defects. (1) If the customer record cannot be locked at save time (only the message 'Could not lock customer record for update' is set), none of the failure outcomes match, so the state becomes 'C' and 'Changes committed to database' is shown although nothing was saved. (2) In state 'N' the field checks are skipped, so values the operator types after validation are saved by F5 without being checked. (3) The decision step's branch for state 'C' can never run, because the main dispatch handles 'C' before that step is reached. (Subject-matter expert) On ABTP-BR-203, ABTP-BR-202.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (8 in all).
