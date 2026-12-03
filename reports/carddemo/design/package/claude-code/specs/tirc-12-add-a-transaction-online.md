# Add a transaction online (TIRC-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Transaction Inquiry Reporting and Consolidation · runs as online · risk high

## Introduction

An operator keys a new transaction on the Transaction Add screen. It is checked for numeric codes, valid dates and a merchant ID, and must be confirmed with 'Y' before it is recorded under the next transaction ID. An unchecked or unconfirmed transaction must never be written.

**User story:** As an operator, I want to key a new transaction on the Transaction Add screen and have it checked and confirmed before it is recorded, so that only valid, confirmed transactions are added to the transaction file.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TIRC-C12-N-01**: The system shall check each entry and either add it or ask for confirmation, writing nothing until the operator confirms with 'Y' or 'y'. Confirmation 'N', 'n' or blank gets 'Confirm to add this transaction...', and any other value gets 'Invalid value. Valid values are (Y/N)...'. (restates TIRC-REQ-F-122, TIRC-REQ-F-132, TIRC-REQ-F-133, TIRC-REQ-F-134)
- **TIRC-C12-N-02**: The system shall require a merchant ID, replying 'Merchant ID can NOT be empty...' when it is blank. (restates TIRC-REQ-F-123)
- **TIRC-C12-N-03**: The system shall require numeric type code, category code and merchant ID, replying 'Type CD must be Numeric...', 'Category CD must be Numeric...' or 'Merchant ID must be Numeric...'. (restates TIRC-REQ-F-124, TIRC-REQ-F-125, TIRC-REQ-F-131)
- **TIRC-C12-N-04**: The system shall require origination and processing dates in YYYY-MM-DD form that are real dates, replying 'Orig Date should be in format YYYY-MM-DD', 'Proc Date should be in format YYYY-MM-DD', 'Orig Date - Not a valid date...' or 'Proc Date - Not a valid date...'. Dates that the date check flags only with message 2513 are accepted. (restates TIRC-REQ-F-126, TIRC-REQ-F-127, TIRC-REQ-F-128, TIRC-REQ-F-129, TIRC-REQ-F-130)
- **TIRC-C12-N-05**: The system shall record a confirmed transaction under an ID one higher than the highest on file (or 1), with the card, type, category, source, description, amount, merchant details and dates entered, and tell the operator its new ID. (restates TIRC-REQ-F-135, TIRC-REQ-F-136, TIRC-REQ-F-137)
- **TIRC-C12-N-06**: The system shall let the operator clear the form, or prefill the details from the most recent transaction on file for a valid account or card. (restates TIRC-REQ-F-138, TIRC-REQ-F-139)

## Requirements

### Requirement 1: TIRC-REQ-F-122 (design note)

**Business need (TIRC-C12-N-01):** The system shall check each entry and either add it or ask for confirmation, writing nothing until the operator confirms with 'Y' or 'y'. Confirmation 'N', 'n' or blank gets 'Confirm to add this transaction...', and any other value gets 'Invalid value. Valid values are (Y/N)...'.

**As built today:** When the operator presses Enter on the Transaction Add screen, the system shall check the entry and either add the transaction or prompt for confirmation.

#### Acceptance criteria

1. When the operator presses Enter on the Transaction Add screen, the system shall check the entry and either add the transaction or prompt for confirmation. (rules TIRC-BR-121)
2. GIVEN Key pressed: Enter WHEN the Transaction Add screen processes these inputs THEN The entry is validated and the confirmation step runs (TIRC-C12-AC-01; TIRC-BR-121) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: TIRC-REQ-F-123 (business rule)

**Business need (TIRC-C12-N-02):** The system shall require a merchant ID, replying 'Merchant ID can NOT be empty...' when it is blank.

**As built today:** If every field before it is filled and the merchant ID is blank, then the system shall show 'Merchant ID can NOT be empty...', put the cursor on the merchant ID and redisplay the screen without adding the transaction.

#### Acceptance criteria

1. If every field before it is filled and the merchant ID is blank, then the system shall show 'Merchant ID can NOT be empty...', put the cursor on the merchant ID and redisplay the screen without adding the transaction. (rules TIRC-BR-122)
2. GIVEN Proc Date: 2026-12-01; Merchant ID: (blank) WHEN the Transaction Add screen processes these inputs THEN 'Merchant ID can NOT be empty...' (TIRC-C12-AC-02; TIRC-BR-122) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: TIRC-REQ-F-124 (business rule)

**Business need (TIRC-C12-N-03):** The system shall require numeric type code, category code and merchant ID, replying 'Type CD must be Numeric...', 'Category CD must be Numeric...' or 'Merchant ID must be Numeric...'.

**As built today:** If the type code is not numeric, then the system shall reject the entry with 'Type CD must be Numeric...' and not add the transaction.

#### Acceptance criteria

1. If the type code is not numeric, then the system shall reject the entry with 'Type CD must be Numeric...' and not add the transaction. (rules TIRC-BR-123)
2. GIVEN all fields are filled and the type code is 'A1' WHEN the operator presses Enter THEN 'Type CD must be Numeric...' is shown and the transaction is not added (TIRC-C12-AC-17; TIRC-BR-123)

### Requirement 4: TIRC-REQ-F-125 (business rule)

**Business need (TIRC-C12-N-03):** The system shall require numeric type code, category code and merchant ID, replying 'Type CD must be Numeric...', 'Category CD must be Numeric...' or 'Merchant ID must be Numeric...'.

**As built today:** If the type code is numeric but the category code is not numeric, then the system shall reject the entry with 'Category CD must be Numeric...' and not add the transaction.

#### Acceptance criteria

1. If the type code is numeric but the category code is not numeric, then the system shall reject the entry with 'Category CD must be Numeric...' and not add the transaction. (rules TIRC-BR-124)
2. GIVEN all fields are filled, the type code is '01' and the category code is '00X1' WHEN the operator presses Enter THEN 'Category CD must be Numeric...' is shown and the transaction is not added (TIRC-C12-AC-18; TIRC-BR-124)

### Requirement 5: TIRC-REQ-F-126 (business rule)

**Business need (TIRC-C12-N-04):** The system shall require origination and processing dates in YYYY-MM-DD form that are real dates, replying 'Orig Date should be in format YYYY-MM-DD', 'Proc Date should be in format YYYY-MM-DD', 'Orig Date - Not a valid date...' or 'Proc Date - Not a valid date...'. Dates that the date check flags only with message 2513 are accepted.

**As built today:** If the Orig Date is not four digits, '-', two digits, '-', two digits, then the system shall show 'Orig Date should be in format YYYY-MM-DD' and not add the transaction.

#### Acceptance criteria

1. If the Orig Date is not four digits, '-', two digits, '-', two digits, then the system shall show 'Orig Date should be in format YYYY-MM-DD' and not add the transaction. (rules TIRC-BR-125)
2. GIVEN Orig Date: 2024/02/10 WHEN the transaction add screen processes these inputs THEN Message 'Orig Date should be in format YYYY-MM-DD' is shown. (TIRC-C12-AC-03; TIRC-BR-125)

### Requirement 6: TIRC-REQ-F-127 (business rule)

**Business need (TIRC-C12-N-04):** The system shall require origination and processing dates in YYYY-MM-DD form that are real dates, replying 'Orig Date should be in format YYYY-MM-DD', 'Proc Date should be in format YYYY-MM-DD', 'Orig Date - Not a valid date...' or 'Proc Date - Not a valid date...'. Dates that the date check flags only with message 2513 are accepted.

**As built today:** If the Proc Date is not four digits, '-', two digits, '-', two digits, then the system shall show 'Proc Date should be in format YYYY-MM-DD' and not add the transaction.

#### Acceptance criteria

1. If the Proc Date is not four digits, '-', two digits, '-', two digits, then the system shall show 'Proc Date should be in format YYYY-MM-DD' and not add the transaction. (rules TIRC-BR-126)
2. GIVEN Proc Date: 10-02-2024 WHEN the transaction add screen processes these inputs THEN Message 'Proc Date should be in format YYYY-MM-DD' is shown. (TIRC-C12-AC-04; TIRC-BR-126)

### Requirement 7: TIRC-REQ-F-128 (business rule)

**Business need (TIRC-C12-N-04):** The system shall require origination and processing dates in YYYY-MM-DD form that are real dates, replying 'Orig Date should be in format YYYY-MM-DD', 'Proc Date should be in format YYYY-MM-DD', 'Orig Date - Not a valid date...' or 'Proc Date - Not a valid date...'. Dates that the date check flags only with message 2513 are accepted.

**As built today:** If the Orig Date has the right layout but the date check (format 'YYYY-MM-DD') returns a severity other than '0000' with a message number other than '2513', then the system shall show 'Orig Date - Not a valid date...' and not add the transaction.

#### Acceptance criteria

1. If the Orig Date has the right layout but the date check (format 'YYYY-MM-DD') returns a severity other than '0000' with a message number other than '2513', then the system shall show 'Orig Date - Not a valid date...' and not add the transaction. (rules TIRC-BR-127)
2. GIVEN Orig Date: 2024-02-30 WHEN the transaction add screen processes these inputs THEN Message 'Orig Date - Not a valid date...' is shown; nothing is added. (TIRC-C12-AC-05; TIRC-BR-127)
3. GIVEN Orig Date: 2024-02-29 WHEN the transaction add screen processes these inputs THEN The date is accepted. (TIRC-C12-AC-06; TIRC-BR-127)

### Requirement 8: TIRC-REQ-F-129 (business rule)

**Business need (TIRC-C12-N-04):** The system shall require origination and processing dates in YYYY-MM-DD form that are real dates, replying 'Orig Date should be in format YYYY-MM-DD', 'Proc Date should be in format YYYY-MM-DD', 'Orig Date - Not a valid date...' or 'Proc Date - Not a valid date...'. Dates that the date check flags only with message 2513 are accepted.

**As built today:** If the Proc Date has the right layout but the date check (format 'YYYY-MM-DD') returns a severity other than '0000' with a message number other than '2513', then the system shall show 'Proc Date - Not a valid date...' and not add the transaction.

#### Acceptance criteria

1. If the Proc Date has the right layout but the date check (format 'YYYY-MM-DD') returns a severity other than '0000' with a message number other than '2513', then the system shall show 'Proc Date - Not a valid date...' and not add the transaction. (rules TIRC-BR-128)
2. GIVEN Orig Date: 2024-03-01; Proc Date: 2024-13-01 WHEN the transaction add screen processes these inputs THEN Message 'Proc Date - Not a valid date...' is shown; nothing is added. (TIRC-C12-AC-07; TIRC-BR-128)

### Requirement 9: TIRC-REQ-F-130 (business rule)

**Business need (TIRC-C12-N-04):** The system shall require origination and processing dates in YYYY-MM-DD form that are real dates, replying 'Orig Date should be in format YYYY-MM-DD', 'Proc Date should be in format YYYY-MM-DD', 'Orig Date - Not a valid date...' or 'Proc Date - Not a valid date...'. Dates that the date check flags only with message 2513 are accepted.

**As built today:** When the date check returns a non-zero severity with message number '2513' for the Orig Date or Proc Date, the system shall accept that date as valid.

#### Acceptance criteria

1. When the date check returns a non-zero severity with message number '2513' for the Orig Date or Proc Date, the system shall accept that date as valid. (rules TIRC-BR-129)
2. GIVEN Date utility result for Orig Date: severity non-zero, message number '2513' WHEN the transaction add screen processes these inputs THEN No error is shown for the Orig Date and validation continues. (TIRC-C12-AC-08; TIRC-BR-129)

### Requirement 10: TIRC-REQ-F-131 (business rule)

**Business need (TIRC-C12-N-03):** The system shall require numeric type code, category code and merchant ID, replying 'Type CD must be Numeric...', 'Category CD must be Numeric...' or 'Merchant ID must be Numeric...'.

**As built today:** If the merchant ID is not numeric, then the system shall reject the entry with 'Merchant ID must be Numeric...' and not add the transaction, making this check after the amount and date checks.

#### Acceptance criteria

1. If the merchant ID is not numeric, then the system shall reject the entry with 'Merchant ID must be Numeric...' and not add the transaction, making this check after the amount and date checks. (rules TIRC-BR-130)
2. GIVEN all fields are filled, the amount and both dates are valid and the merchant ID is 'MERCH01' WHEN the operator presses Enter THEN 'Merchant ID must be Numeric...' is shown and the transaction is not added (TIRC-C12-AC-19; TIRC-BR-130)

### Requirement 11: TIRC-REQ-F-132 (business rule)

**Business need (TIRC-C12-N-01):** The system shall check each entry and either add it or ask for confirmation, writing nothing until the operator confirms with 'Y' or 'y'. Confirmation 'N', 'n' or blank gets 'Confirm to add this transaction...', and any other value gets 'Invalid value. Valid values are (Y/N)...'.

**As built today:** When a new transaction entry passes all key and data checks and the confirmation field is 'Y' or 'y', the system shall add the transaction to the transaction file.

#### Acceptance criteria

1. When a new transaction entry passes all key and data checks and the confirmation field is 'Y' or 'y', the system shall add the transaction to the transaction file. (rules TIRC-BR-131)
2. GIVEN All entry fields: valid; Confirm: Y WHEN the Transaction Add screen processes these inputs THEN The transaction is written to the transaction file (TIRC-C12-AC-09; TIRC-BR-131)
3. GIVEN All entry fields: valid; Confirm: y WHEN the Transaction Add screen processes these inputs THEN The transaction is written to the transaction file (TIRC-C12-AC-10; TIRC-BR-131)

### Requirement 12: TIRC-REQ-F-133 (business rule)

**Business need (TIRC-C12-N-01):** The system shall check each entry and either add it or ask for confirmation, writing nothing until the operator confirms with 'Y' or 'y'. Confirmation 'N', 'n' or blank gets 'Confirm to add this transaction...', and any other value gets 'Invalid value. Valid values are (Y/N)...'.

**As built today:** When a valid entry has the confirmation field 'N', 'n' or blank, the system shall write nothing, redisplay the entry with the message 'Confirm to add this transaction...' and place the cursor on the confirmation field.

#### Acceptance criteria

1. When a valid entry has the confirmation field 'N', 'n' or blank, the system shall write nothing, redisplay the entry with the message 'Confirm to add this transaction...' and place the cursor on the confirmation field. (rules TIRC-BR-132)
2. GIVEN All entry fields: valid; Confirm: (blank) WHEN the Transaction Add screen processes these inputs THEN 'Confirm to add this transaction...' is shown and nothing is written (TIRC-C12-AC-11; TIRC-BR-132) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN All entry fields: valid; Confirm: N WHEN the Transaction Add screen processes these inputs THEN 'Confirm to add this transaction...' is shown and nothing is written (TIRC-C12-AC-12; TIRC-BR-132) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 13: TIRC-REQ-F-134 (business rule)

**Business need (TIRC-C12-N-01):** The system shall check each entry and either add it or ask for confirmation, writing nothing until the operator confirms with 'Y' or 'y'. Confirmation 'N', 'n' or blank gets 'Confirm to add this transaction...', and any other value gets 'Invalid value. Valid values are (Y/N)...'.

**As built today:** If a valid entry has any confirmation value other than Y, y, N, n or blank, then the system shall write nothing and show 'Invalid value. Valid values are (Y/N)...' with the cursor on the confirmation field.

#### Acceptance criteria

1. If a valid entry has any confirmation value other than Y, y, N, n or blank, then the system shall write nothing and show 'Invalid value. Valid values are (Y/N)...' with the cursor on the confirmation field. (rules TIRC-BR-133)
2. GIVEN All entry fields: valid; Confirm: X WHEN the Transaction Add screen processes these inputs THEN 'Invalid value. Valid values are (Y/N)...' is shown and nothing is written (TIRC-C12-AC-13; TIRC-BR-133) *Legacy interaction: (Y/N), cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 14: TIRC-REQ-F-135 (business rule)

**Business need (TIRC-C12-N-05):** The system shall record a confirmed transaction under an ID one higher than the highest on file (or 1), with the card, type, category, source, description, amount, merchant details and dates entered, and tell the operator its new ID.

**As built today:** When a confirmed transaction is added, the system shall give it a transaction ID one higher than the highest ID currently on the transaction file, or 1 if the file has none.

#### Acceptance criteria

1. When a confirmed transaction is added, the system shall give it a transaction ID one higher than the highest ID currently on the transaction file, or 1 if the file has none. (rules TIRC-BR-134)
2. GIVEN Highest transaction ID on file: 0000000000000122 WHEN the Transaction Add screen processes these inputs THEN The new transaction gets ID 0000000000000123 (TIRC-C12-AC-14; TIRC-BR-134)

### Requirement 15: TIRC-REQ-F-136 (business rule)

**Business need (TIRC-C12-N-05):** The system shall record a confirmed transaction under an ID one higher than the highest on file (or 1), with the card, type, category, source, description, amount, merchant details and dates entered, and tell the operator its new ID.

**As built today:** When a confirmed transaction is added, the system shall record the card number (taken from the cross-reference when an account was entered), type, category, source, description, amount, merchant details and the entered original and processing dates in YYYY-MM-DD form.

#### Acceptance criteria

1. When a confirmed transaction is added, the system shall record the card number (taken from the cross-reference when an account was entered), type, category, source, description, amount, merchant details and the entered original and processing dates in YYYY-MM-DD form. (rules TIRC-BR-135)
2. GIVEN Card number: 4111000000000011; Amount: -00000050.00; Orig Date: 2024-03-15 WHEN the Transaction Add screen processes these inputs THEN The transaction record holds card 4111000000000011, amount -50.00 and original date 2024-03-15 (TIRC-C12-AC-15; TIRC-BR-135)

### Requirement 16: TIRC-REQ-F-137 (formatting)

**Business need (TIRC-C12-N-05):** The system shall record a confirmed transaction under an ID one higher than the highest on file (or 1), with the card, type, category, source, description, amount, merchant details and dates entered, and tell the operator its new ID.

**As built today:** When the transaction is written successfully, the system shall clear all entry fields and show in green 'Transaction added successfully. Your Tran ID is <new ID>.'

#### Acceptance criteria

1. When the transaction is written successfully, the system shall clear all entry fields and show in green 'Transaction added successfully. Your Tran ID is <new ID>.' (rules TIRC-BR-136)
2. GIVEN a confirmed transaction has been written successfully with new ID 0000000000000043 WHEN the screen is redisplayed THEN all entry fields are cleared and 'Transaction added successfully. Your Tran ID is 0000000000000043.' is shown in green (TIRC-C12-AC-20; TIRC-BR-136)

### Requirement 17: TIRC-REQ-F-138 (legacy interaction)

**Business need (TIRC-C12-N-06):** The system shall let the operator clear the form, or prefill the details from the most recent transaction on file for a valid account or card.

**As built today:** When the operator presses PF4 on the Transaction Add screen, the system shall clear every entry field, including the confirmation, and redisplay the empty screen with the cursor on the account ID.

#### Acceptance criteria

1. When the operator presses PF4 on the Transaction Add screen, the system shall clear every entry field, including the confirmation, and redisplay the empty screen with the cursor on the account ID. (rules TIRC-BR-137)

### Requirement 18: TIRC-REQ-F-139 (business rule)

**Business need (TIRC-C12-N-06):** The system shall let the operator clear the form, or prefill the details from the most recent transaction on file for a valid account or card.

**As built today:** When the operator presses PF5 with a valid account ID or card number, the system shall fill type, category, source, amount, description, original and processing dates and merchant ID, name, city and zip from the most recently numbered transaction in the whole transaction file, then process the entry as for Enter.

#### Acceptance criteria

1. When the operator presses PF5 with a valid account ID or card number, the system shall fill type, category, source, amount, description, original and processing dates and merchant ID, name, city and zip from the most recently numbered transaction in the whole transaction file, then process the entry as for Enter. (rules TIRC-BR-138)
2. GIVEN Account ID: (blank); Card number: (blank); Key pressed: PF5 WHEN the Transaction Add screen processes these inputs THEN 'Account or Card Number must be entered...' is shown and nothing is copied (TIRC-C12-AC-16; TIRC-BR-138) *Legacy interaction: PF5, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

## Screens and components

### Add transaction (S-TRANSACTION-ADD)

Key in a new transaction for an account or card, have every field checked, confirm it and record it; can start from a copy of the last transaction.

Prototype: `ui-reference/index.html#/S-TRANSACTION-ADD`. Replaces the legacy screens COTRN2A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Copy last transaction | button | Fills the transaction and merchant fields from the last transaction on the given account or card |  |  | TIRC-REQ-F-139 |
| Type code | text | 2-digit transaction type code | Required: 'Type CD can NOT be empty...' Digits only: 'Type CD must be Numeric...' |  | TIRC-REQ-F-124 |
| Category code | text | 4-digit transaction category code | Required: 'Category CD can NOT be empty...' Digits only: 'Category CD must be Numeric...' |  | TIRC-REQ-F-125 |
| Original date | date | YYYY-MM-DD | Required: 'Orig Date can NOT be empty...' Format: 'Orig Date should be in format YYYY-MM-DD'. Real date: 'Orig Date - Not a valid date...' (dates outside the checker's supported range are accepted) |  | TIRC-REQ-F-126, TIRC-REQ-F-128 |
| Processed date | date | YYYY-MM-DD | Required: 'Proc Date can NOT be empty...' Format: 'Proc Date should be in format YYYY-MM-DD'. Real date: 'Proc Date - Not a valid date...' |  | TIRC-REQ-F-127, TIRC-REQ-F-129 |
| Merchant ID | text | Up to 9 digits | Required: 'Merchant ID can NOT be empty...' Digits only: 'Merchant ID must be Numeric...' |  | TIRC-REQ-F-123, TIRC-REQ-F-131 |
| Add transaction | button | Checks every field (errors listed in an error summary and beside each field) and, when all pass, opens the confirmation dialog |  |  | TIRC-REQ-F-122 |
| Clear | button | Clears every field and returns focus to Account ID |  |  | TIRC-REQ-F-138 |
| Result | message | Success (green, icon and text): 'Transaction added successfully. Your Tran ID is <id>.' Failure: 'Unable to lookup Acct in XREF AIX file...', 'Tran ID already exist...' or 'Unable to Add Transaction...'. Other keys do nothing (no 'Invalid key pressed' message) |  |  |  |
| Add this transaction? | dialog | Summary of the transaction. 'Add transaction' (Enter) or 'Back to editing' (Esc). Replaces typing Y/N, so 'Invalid value. Valid values are (Y/N)...' cannot occur and 'Confirm to add this transaction...' becomes the dialog itself |  |  | TIRC-REQ-F-133, TIRC-REQ-F-134 |
| Add transaction | button | Records the transaction with the next transaction ID |  |  |  |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TIRC-BR-137 Route operator action on re-entry: session plumbing.

## Data models

#### CVACT03Y

File record of COTRN02C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| FILLER |  | X(14) | text, 14 characters |  |  |  |

#### CVTRA05Y

File record of COTRN02C. Source: `app/cpy/CVTRA05Y.cpy`.

Record `TRAN-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-ID |  | X(16) | text, 16 characters |  |  |  |
| TRAN-TYPE-CD |  | X(02) | text, 2 characters |  |  |  |
| TRAN-CAT-CD |  | 9(04) | unsigned integer, 4 digits (zoned decimal) |  |  |  |
| TRAN-SOURCE |  | X(10) | text, 10 characters |  |  |  |
| TRAN-DESC |  | X(100) | text, 100 characters |  |  |  |
| TRAN-AMT |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) |  |  |  |
| TRAN-MERCHANT-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| TRAN-MERCHANT-NAME |  | X(50) | text, 50 characters |  |  |  |
| TRAN-MERCHANT-CITY |  | X(50) | text, 50 characters |  |  |  |
| TRAN-MERCHANT-ZIP |  | X(10) | text, 10 characters |  |  |  |
| TRAN-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| TRAN-ORIG-TS |  | X(26) | text, 26 characters |  |  |  |
| TRAN-PROC-TS |  | X(26) | text, 26 characters |  |  |  |
| FILLER |  | X(20) | text, 20 characters |  |  |  |

- COCOM01Y (working storage of COTRN02C): see data-contracts.md.
- COTTL01Y (working storage of COTRN02C): see data-contracts.md.
- CSDAT01Y (working storage of COTRN02C): see data-contracts.md.
- CSMSG01Y (working storage of COTRN02C): see data-contracts.md.
- CVACT01Y (working storage of COTRN02C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TIRC-BR-121 | Route operator action on re-entry | design note | WHEN the operator presses Enter on the Transaction Add screen, THE Transaction Add screen SHALL check the entry and add it or prompt for confirmation. | high | app/cbl/COTRN02C.cbl:131-154, app/cbl/COTRN02C.cbl:471-495, app/cbl/COTRN02C.cbl:754-779, app/cpy/CVTRA05Y.cpy:5-17 |
| TIRC-BR-122 | Reject empty merchant ID | business rule | WHEN every field before it is filled and the merchant ID is blank, THE Transaction Add screen SHALL show 'Merchant ID can NOT be empty...', put the cursor on the merchant ID and redisplay the screen without adding the transaction. | high | app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-534, app/cbl/COTRN02C.cbl:163-166 |
| TIRC-BR-123 | Require numeric type and category | business rule | WHEN the type code is not numeric, THE Transaction Add screen SHALL reject the entry with 'Type CD must be Numeric...' and not add the transaction. | high | app/cbl/COTRN02C.cbl:322-337, app/cbl/COTRN02C.cbl:430-436, app/cbl/COTRN02C.cbl:516-534 |
| TIRC-BR-124 | Require numeric type and category | business rule | WHEN the type code is numeric but the category code is not, THE Transaction Add screen SHALL reject the entry with 'Category CD must be Numeric...' and not add the transaction. | high | app/cbl/COTRN02C.cbl:322-337, app/cbl/COTRN02C.cbl:430-436, app/cbl/COTRN02C.cbl:516-534 |
| TIRC-BR-125 | Enforce origination date format | business rule | WHEN the Orig Date is not four digits, '-', two digits, '-', two digits, THE transaction add screen SHALL show 'Orig Date should be in format YYYY-MM-DD' and SHALL not add the transaction. | high | app/cbl/COTRN02C.cbl:353-381, app/cbl/COTRN02C.cbl:388-427, app/cbl/COTRN02C.cbl:60, app/cbl/COTRN02C.cbl:65-69 |
| TIRC-BR-126 | Enforce processing date format | business rule | WHEN the Proc Date is not four digits, '-', two digits, '-', two digits, THE transaction add screen SHALL show 'Proc Date should be in format YYYY-MM-DD' and SHALL not add the transaction. | high | app/cbl/COTRN02C.cbl:353-381, app/cbl/COTRN02C.cbl:388-427, app/cbl/COTRN02C.cbl:60, app/cbl/COTRN02C.cbl:65-69 |
| TIRC-BR-127 | Validate origination date calendar value | business rule | WHEN the Orig Date has the right layout but the date utility (CSUTLDTC, format 'YYYY-MM-DD') returns a severity other than '0000' with a message number other than '2513', THE transaction add screen SHALL show 'Orig Date - Not a valid date...' and SHALL not add the transaction. | high | app/cbl/COTRN02C.cbl:353-381, app/cbl/COTRN02C.cbl:388-427, app/cbl/COTRN02C.cbl:60, app/cbl/COTRN02C.cbl:65-69 |
| TIRC-BR-128 | Validate processing date calendar value | business rule | WHEN the Proc Date has the right layout but the date utility (CSUTLDTC, format 'YYYY-MM-DD') returns a severity other than '0000' with a message number other than '2513', THE transaction add screen SHALL show 'Proc Date - Not a valid date...' and SHALL not add the transaction. | high | app/cbl/COTRN02C.cbl:353-381, app/cbl/COTRN02C.cbl:388-427, app/cbl/COTRN02C.cbl:60, app/cbl/COTRN02C.cbl:65-69 |
| TIRC-BR-129 | Validate origination date calendar value | business rule | WHEN the date utility returns a non-zero severity with message number '2513' for the Orig Date or Proc Date, THE transaction add screen SHALL accept that date as valid. | high | app/cbl/COTRN02C.cbl:353-381, app/cbl/COTRN02C.cbl:388-427, app/cbl/COTRN02C.cbl:60, app/cbl/COTRN02C.cbl:65-69 |
| TIRC-BR-130 | Require numeric merchant ID | business rule | WHEN the merchant ID is not numeric, THE Transaction Add screen SHALL reject the entry with 'Merchant ID must be Numeric...' and not add the transaction; this check runs after the amount and date checks. | high | app/cbl/COTRN02C.cbl:322-337, app/cbl/COTRN02C.cbl:430-436, app/cbl/COTRN02C.cbl:516-534 |
| TIRC-BR-131 | Add transaction upon confirmation | business rule | WHEN a new transaction entry passes all key and data checks and the confirmation field is 'Y' or 'y', THE Transaction Add screen SHALL add the transaction to the transaction file. | high | app/cbl/COTRN02C.cbl:164-188, app/cbl/COTRN02C.cbl:516-534 |
| TIRC-BR-132 | Prompt for add confirmation | business rule | WHEN a valid entry has the confirmation field 'N', 'n' or blank, THE Transaction Add screen SHALL write nothing, redisplay the entry with the message 'Confirm to add this transaction...' and place the cursor on the confirmation field. | high | app/cbl/COTRN02C.cbl:164-188, app/cbl/COTRN02C.cbl:516-534 |
| TIRC-BR-133 | Explicit Y confirmation required before adding a transaction | business rule | WHEN a valid entry has any confirmation value other than Y, y, N, n or blank, THE Transaction Add screen SHALL write nothing and show 'Invalid value. Valid values are (Y/N)...' with the cursor on the confirmation field. | high | app/cbl/COTRN02C.cbl:164-188, app/cbl/COTRN02C.cbl:516-534 |
| TIRC-BR-134 | Recording a manually entered transaction | business rule | WHEN a confirmed transaction is added, THE Transaction Add screen SHALL give it a transaction ID one higher than the highest ID currently on the transaction file, or 1 if the file has none. | high | app/cbl/COTRN02C.cbl:442-466, app/cbl/COTRN02C.cbl:673-689, app/cbl/COTRN02C.cbl:711-734, app/cbl/COTRN02C.cbl:762-779 |
| TIRC-BR-135 | Confirm successful transaction add | business rule | WHEN a confirmed transaction is added, THE Transaction Add screen SHALL record the card number (taken from the cross-reference when an account was entered), type, category, source, description, amount, merchant details and the entered original and processing dates in YYYY-MM-DD form. | high | app/cbl/COTRN02C.cbl:442-466, app/cbl/COTRN02C.cbl:673-689, app/cbl/COTRN02C.cbl:711-734, app/cbl/COTRN02C.cbl:762-779 |
| TIRC-BR-136 | Confirm successful transaction add | formatting | WHEN the transaction is written successfully, THE Transaction Add screen SHALL clear all entry fields and show in green 'Transaction added successfully. Your Tran ID is <new ID>.' | high | app/cbl/COTRN02C.cbl:442-466, app/cbl/COTRN02C.cbl:673-689, app/cbl/COTRN02C.cbl:711-734, app/cbl/COTRN02C.cbl:762-779 |
| TIRC-BR-137 | Route operator action on re-entry | legacy interaction | WHEN the operator presses PF4 on the Transaction Add screen, THE Transaction Add screen SHALL clear every entry field, including the confirmation, and redisplay the empty screen with the cursor on the account ID. | high | app/cbl/COTRN02C.cbl:131-154, app/cbl/COTRN02C.cbl:471-495, app/cbl/COTRN02C.cbl:754-779, app/cpy/CVTRA05Y.cpy:5-17 |
| TIRC-BR-138 | Copy last transaction onto screen | business rule | WHEN the operator presses PF5 with a valid account ID or card number, THE Transaction Add screen SHALL fill type, category, source, amount, description, original and processing dates and merchant ID, name, city and zip from the most recently numbered transaction in the whole transaction file, then process the entry as for Enter. | high | app/cbl/COTRN02C.cbl:131-154, app/cbl/COTRN02C.cbl:471-495, app/cbl/COTRN02C.cbl:754-779, app/cpy/CVTRA05Y.cpy:5-17 |

### Worked examples

- TIRC-BR-121: Key pressed = Enter → The entry is validated and the confirmation step runs
- TIRC-BR-122: Proc Date = 2026-12-01; Merchant ID = (blank) → 'Merchant ID can NOT be empty...'
- TIRC-BR-125: Orig Date = 2024/02/10 → Message 'Orig Date should be in format YYYY-MM-DD' is shown.
- TIRC-BR-126: Proc Date = 10-02-2024 → Message 'Proc Date should be in format YYYY-MM-DD' is shown.
- TIRC-BR-127: Orig Date = 2024-02-30 → Message 'Orig Date - Not a valid date...' is shown; nothing is added.
- TIRC-BR-127: Orig Date = 2024-02-29 → The date is accepted.
- TIRC-BR-128: Orig Date = 2024-03-01; Proc Date = 2024-13-01 → Message 'Proc Date - Not a valid date...' is shown; nothing is added.
- TIRC-BR-129: Date utility result for Orig Date = severity non-zero, message number '2513' → No error is shown for the Orig Date and validation continues.
- TIRC-BR-131: All entry fields = valid; Confirm = Y → The transaction is written to the transaction file
- TIRC-BR-131: All entry fields = valid; Confirm = y → The transaction is written to the transaction file
- TIRC-BR-132: All entry fields = valid; Confirm = (blank) → 'Confirm to add this transaction...' is shown and nothing is written
- TIRC-BR-132: All entry fields = valid; Confirm = N → 'Confirm to add this transaction...' is shown and nothing is written
- TIRC-BR-133: All entry fields = valid; Confirm = X → 'Invalid value. Valid values are (Y/N)...' is shown and nothing is written
- TIRC-BR-134: Highest transaction ID on file = 0000000000000122 → The new transaction gets ID 0000000000000123
- TIRC-BR-135: Card number = 4111000000000011; Amount = -00000050.00; Orig Date = 2024-03-15 → The transaction record holds card 4111000000000011, amount -50.00 and original date 2024-03-15
- TIRC-BR-137: Key pressed = PF4; Amount = +00000025.00 → All fields are blank and the cursor is on Account ID
- TIRC-BR-138: Account ID = (blank); Card number = (blank); Key pressed = PF5 → 'Account or Card Number must be entered...' is shown and nothing is copied

## Decision tables

#### Confirmation of a transaction entry

| Entry passes all key and data checks | Confirmation value | What the Transaction Add screen does | Rule |
|---|---|---|---|
| Yes | 'Y' or 'y' | Add the transaction to the transaction file | TIRC-BR-131 |
| Yes | 'N', 'n' or blank | Write nothing; redisplay with 'Confirm to add this transaction...' and cursor on confirmation field | TIRC-BR-132 |
| Yes | Any other value | Write nothing; show 'Invalid value. Valid values are (Y/N)...' with cursor on confirmation field | TIRC-BR-133 |

#### Orig Date and Proc Date checks

| Date field | Layout is YYYY-MM-DD | Date check severity | Date check message number | Whether the date is accepted | Rule |
|---|---|---|---|---|---|
| Orig Date | No | - | - | Reject with 'Orig Date should be in format YYYY-MM-DD'; transaction not added | TIRC-BR-125 |
| Proc Date | No | - | - | Reject with 'Proc Date should be in format YYYY-MM-DD'; transaction not added | TIRC-BR-126 |
| Orig Date | Yes | Other than '0000' | Other than '2513' | Reject with 'Orig Date - Not a valid date...'; transaction not added | TIRC-BR-127 |
| Proc Date | Yes | Other than '0000' | Other than '2513' | Reject with 'Proc Date - Not a valid date...'; transaction not added | TIRC-BR-128 |
| Orig Date or Proc Date | Yes | Non-zero | '2513' | Accept the date as valid | TIRC-BR-129 |
| Orig Date or Proc Date | Yes | '0000' | Any | **Gap:** No rule states the outcome when the date check returns severity '0000'; the rules only imply the date is then accepted. Please confirm. | |


## Design notes

- TIRC-BR-121: Handle the add request in one server-side step that validates the whole entry and then either asks for confirmation or saves the transaction.

## Open questions

- SME-168: On the add-transaction screen, what should the exit key (PF3) do? (Business analyst) On TIRC-BR-138.
- SME-169: On the add-transaction screen, what should happen when someone opens it directly, with no information passed in from a previous screen? (Business analyst) On TIRC-BR-138.
- SME-170: When adding a transaction, the date check deliberately accepts dates that the date routine flags with message 2513, for both the original date and the processing date. What date condition does 2513 stand for, and should the new system still accept those dates? Should the processing date also have to be on or after the original date? (Card operations SME) On TIRC-BR-124, TIRC-BR-130, TIRC-BR-125, TIRC-BR-126, TIRC-BR-128, TIRC-BR-129.
- SME-171: What are the data type and length of the transaction ID that is generated for a new transaction? (Data architect) On TIRC-BR-136, TIRC-BR-131, TIRC-BR-132.
- SME-172: A new transaction ID is made by reading the last stored ID and adding one. If several operators add transactions at the same time, must the new system guarantee that each gets a unique ID, rather than relying on a duplicate being rejected? (Solution architect) On TIRC-BR-136, TIRC-BR-131, TIRC-BR-132.
- SME-173: On the add-transaction screen, should PF5 copy the last transaction for the card or account that was entered, rather than the last transaction in the whole file? (Card operations SME) On TIRC-BR-138.
- DEF-057: Confirm this is deliberate: A date the date utility rejects with message number '2513' (a Language Environment CEEDAYS feedback code) is accepted even though its severity is non-zero, so some invalid dates may pass. (Subject-matter expert) On TIRC-BR-125, TIRC-BR-126, TIRC-BR-128, TIRC-BR-129.
- DEF-103: Confirm this is deliberate: PF5 copies the newest transaction in the entire file, not the last transaction for the account or card entered, so the template may come from another customer's transaction. (Subject-matter expert) On TIRC-BR-138.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (20 in all).
