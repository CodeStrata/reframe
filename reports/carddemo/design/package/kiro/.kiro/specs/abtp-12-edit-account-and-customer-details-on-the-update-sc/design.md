# Design: Edit account and customer details on the update screen (ABTP-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

The account update screen lets the operator edit only the fields that may change at each step, and reads their entries so that blank or '*' means no change. It serves account maintenance operators. It must never let anyone change the account id, customer number or country, and must allow no edits while a change awaits confirmation or after it has been saved.

Runs as online. Journeys: J02.

## Screens and components

### Update account (S-ACCOUNT-EDIT)

Change an account's status, dates, limits and balances and its customer's personal and contact details; every field is checked, the changes are reviewed against the stored values in a dialog, and then saved as one unit.

Prototype: `ui-reference/index.html#/S-ACCOUNT-EDIT`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Account number | text | 11-digit account number; prefilled and read-only when opened from Account view or once details are loaded. Until an account is loaded, the other fields are empty and cannot be edited. | Required: 'No input received'. Must be an 11-digit number that is not all zeros: 'Account Number if supplied must be a 11 digit Non-Zero Number'. |  |  |
| Account status | radio | Active / Inactive | Required: 'Account Status must be supplied.' Only Active (Y) or Inactive (N): 'Account Status must be Y or N.' |  | ABTP-REQ-F-104 |
| Customer ID | display | Customer ID linked to the account (not editable) |  |  | ABTP-REQ-F-099, ABTP-REQ-F-102 |
| FICO score | number | 3-digit FICO score | Required: 'FICO Score must be supplied.' Digits only: 'FICO Score must be all numeric.' Not zero: 'FICO Score must not be zero.' Range: 'FICO Score: should be between 300 and 850'. |  | ABTP-REQ-F-103 |
| Country | display | Country code (not editable; the checks are US-specific) |  |  | ABTP-REQ-F-099 |
| Review changes | button | Compares the entries with the stored values; if nothing changed shows 'No change detected with respect to values fetched.'; otherwise checks every field and, when all pass, opens the review dialog |  |  |  |
| Save these changes? | dialog | Each changed field with its stored and new value; the form behind cannot be edited while it is open. Save changes, or Back to editing (Esc). |  |  | ABTP-REQ-F-101 |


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
| ABTP-BR-121 | Fields editable during update | formatting | WHEN the account update screen is sent while the details are shown or the changes have failed validation, THE account update SHALL let the operator edit the account status, limits, balances, cycle amounts, open/expiry/reissue dates, customer SSN, date of birth, FICO score, names, address (except country), both phone numbers, government id, EFT account and primary holder flag. | medium | app/cbl/COACTUPC.cbl:2986-3007, app/cbl/COACTUPC.cbl:3441-3496, app/cbl/COACTUPC.cbl:3500-3564 |
| ABTP-BR-122 | Fields editable during update | formatting | WHEN the account update screen is sent while the details are shown or the changes have failed validation, THE account update SHALL protect the account id, customer number and country (country because most edits are USA-specific). | medium | app/cbl/COACTUPC.cbl:2986-3007, app/cbl/COACTUPC.cbl:3441-3496, app/cbl/COACTUPC.cbl:3500-3564 |
| ABTP-BR-123 | Fields editable during update | formatting | WHEN the account details have not been fetched, or the screen is in any state other than shown, failed validation, awaiting confirmation or done, THE account update SHALL protect all fields except the account id. | medium | app/cbl/COACTUPC.cbl:2986-3007, app/cbl/COACTUPC.cbl:3441-3496, app/cbl/COACTUPC.cbl:3500-3564 |
| ABTP-BR-124 | Fields editable during update | formatting | WHEN the changes have been validated and await confirmation, or have been saved, THE account update SHALL protect every field on the screen. | medium | app/cbl/COACTUPC.cbl:2986-3007, app/cbl/COACTUPC.cbl:3441-3496, app/cbl/COACTUPC.cbl:3500-3564 |
| ABTP-BR-125 | Stage entered customer identifier | design note | WHEN account details have already been fetched and the customer ID comes back from the screen as '*' or blank, THE Account Update screen SHALL treat it as not supplied, and otherwise take the returned value as the proposed customer ID; the operator cannot edit this field. | medium | app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1222-1229, app/cbl/COACTUPC.cbl:3531 |
| ABTP-BR-126 | Stage entered credit score | design note | WHEN the operator submits the account update screen after the account details have been fetched, THE account update SHALL treat a credit (FICO) score entry of '*' or blank as no score entered (low-values) and otherwise take the entered value as the proposed new score (ACUP-NEW-CUST-FICO-SCORE-X). | medium | app/cbl/COACTUPC.cbl:1279-1284, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:2514-2531 |
| ABTP-BR-127 | Stage entered account active status | design note | WHEN the operator submits the account update screen after the account details have been fetched, THE account update SHALL treat an account active status entry of '*' or blank as no status entered (low-values) and otherwise take the entered value as the proposed new active status (ACUP-NEW-ACTIVE-STATUS). | medium | app/cbl/COACTUPC.cbl:1065-1070, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1473-1474 |
| ABTP-BR-128 | Stage entered date of birth parts | design note | WHEN the operator submits the account update screen after the account details have been fetched, THE account update SHALL treat each part of the customer's date of birth (year, month, day) entered as '*' or blank as not entered (low-values) and otherwise take the entered part as the proposed new value. | medium | app/cbl/COACTUPC.cbl:1256-1275, app/cbl/COACTUPC.cbl:1060-1062 |

### Worked examples

- ABTP-BR-121: Screen state = details shown ('S') → Credit limit, names, address lines and phone numbers can be typed over.
- ABTP-BR-122: Screen state = changes not OK ('E') → Account id, customer number and country cannot be changed.
- ABTP-BR-123: Screen state = details not fetched → Only the account id can be entered.
- ABTP-BR-124: Screen state = changes validated, awaiting F5 confirmation → No field can be edited.
- ABTP-BR-125: Details fetched = yes; Customer ID shown = 000000001 → The proposed customer ID is 000000001, unchanged from the one shown
- ABTP-BR-126: FICO score entry = '*' → Proposed FICO score is empty (low-values); it is checked later against the 300-850 range.
- ABTP-BR-126: FICO score entry = 720 → Proposed FICO score is 720.
- ABTP-BR-127: Active status entry = blank → Proposed active status is empty (low-values); the later Y/N check flags it.
- ABTP-BR-127: Active status entry = 'N' → Proposed active status is 'N'.
- ABTP-BR-128: Birth year = 1980; Birth month = '*'; Birth day = 15 → Proposed birth year 1980, birth month empty (low-values), birth day 15.

## Decision tables

#### Field protection on the account update screen

| Account details fetched | Screen state | Fields | Editable or protected | Rule |
|---|---|---|---|---|
| No | any | all fields except the account id | Protected | ABTP-BR-123 |
| Yes | other than shown, failed validation, awaiting confirmation or done | all fields except the account id | Protected | ABTP-BR-123 |
| Yes | details shown or failed validation | account status, limits, balances, cycle amounts, open/expiry/reissue dates, SSN, date of birth, FICO score, names, address (except country), both phone numbers, government id, EFT account, primary holder flag | Editable | ABTP-BR-121 |
| Yes | details shown or failed validation | account id, customer number, country | Protected | ABTP-BR-122 |
| Yes | awaiting confirmation or saved | every field | Protected | ABTP-BR-124 |
| No | any | account id | **Gap:** The rules protect every field except the account id but do not state outright that the account id is editable before details are fetched; confirm. | |
| Yes | awaiting confirmation or saved | account id | **Gap:** R9 lists 'done' among the states it excludes while R10 says 'saved'; confirm that 'done' and 'saved' are the same state. | |


## Design notes

- ABTP-BR-125: The customer id is read-only on the edit form. Take it from the fetched snapshot rather than from the submitted form, so that it cannot be altered.
- ABTP-BR-126: Edit-form binding for the FICO score: blank or '*' means no change, and anything else is the proposed score.
- ABTP-BR-127: Edit-form binding for the account active status: blank or '*' means no change, and anything else is the proposed status.
- ABTP-BR-128: Edit-form binding for the year, month and day parts of the date of birth: blank or '*' means that part is not entered.

## Open questions

- SME-060: Should operators be able to change the customer identifier on the account update screen? The old system describes it as not editable, but it still captures what is typed there and checks it for changes. (Product owner) On ABTP-BR-125, ABTP-BR-126, ABTP-BR-127, ABTP-BR-128.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (10 in all).