# Requirements: Add a transaction online (TIRC-C12)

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
