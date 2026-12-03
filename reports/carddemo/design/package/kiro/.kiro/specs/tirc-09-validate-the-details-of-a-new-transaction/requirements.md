# Requirements: Validate the details of a new transaction (TIRC-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Transaction Inquiry Reporting and Consolidation · runs as online · risk high

## Introduction

Every detail of a new transaction is checked before it can be saved. The user is told about the first empty field in a fixed order, and the amount must be in the form -99999999.99. An incomplete transaction, or one with a malformed amount, must never be recorded.

**User story:** As a signed-on user adding a transaction, I want every detail field checked before it is saved, so that only complete transactions with a correctly formatted amount are recorded.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TIRC-C09-N-01**: The system shall require every detail of a new transaction, checking type code, category code, source, description, amount, origination date, processing date, merchant ID, merchant name, merchant city and merchant ZIP in that order, and shall report only the first empty one. (restates TIRC-REQ-F-097, TIRC-REQ-F-108)
- **TIRC-C09-N-02**: The system shall name the empty field with its message: 'Type CD can NOT be empty...', 'Category CD can NOT be empty...', 'Source can NOT be empty...', 'Description can NOT be empty...', 'Amount can NOT be empty...', 'Orig Date can NOT be empty...', 'Proc Date can NOT be empty...', 'Merchant Name can NOT be empty...', 'Merchant City can NOT be empty...' or 'Merchant Zip can NOT be empty...'. (restates TIRC-REQ-F-098, TIRC-REQ-F-099, TIRC-REQ-F-100, TIRC-REQ-F-101, TIRC-REQ-F-102, TIRC-REQ-F-103, TIRC-REQ-F-104, TIRC-REQ-F-105, TIRC-REQ-F-106, TIRC-REQ-F-107)
- **TIRC-C09-N-03**: The system shall accept an amount only in the form of a sign, 8 digits, a point and 2 digits, replying 'Amount should be in format -99999999.99' otherwise. (restates TIRC-REQ-F-109)
- **TIRC-C09-N-04**: The system shall record the amount exactly as entered, to 2 decimals with its sign, and show it back as +99999999.99. (restates TIRC-REQ-F-110)

## Requirements

### Requirement 1: TIRC-REQ-F-097 (business rule)

**Business need (TIRC-C09-N-01):** The system shall require every detail of a new transaction, checking type code, category code, source, description, amount, origination date, processing date, merchant ID, merchant name, merchant city and merchant ZIP in that order, and shall report only the first empty one.

**As built today:** When an operator presses Enter on the Transaction Add screen and the account or card number has passed its checks, the system shall check the fields in this order: type code, category code, source, description, amount, origination date, processing date, merchant ID, merchant name, merchant city, merchant ZIP, report only the first empty field and not add the transaction.

#### Acceptance criteria

1. When an operator presses Enter on the Transaction Add screen and the account or card number has passed its checks, the system shall check the fields in this order: type code, category code, source, description, amount, origination date, processing date, merchant ID, merchant name, merchant city, merchant ZIP, report only the first empty field and not add the transaction. (rules TIRC-BR-096)
2. GIVEN Type CD: (blank); Merchant City: (blank) WHEN the Transaction Add screen processes these inputs THEN Only 'Type CD can NOT be empty...' is shown; no transaction is written (TIRC-C09-AC-01; TIRC-BR-096) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Merchant City: (blank); All other fields: filled WHEN the Transaction Add screen processes these inputs THEN 'Merchant City can NOT be empty...' is shown, the cursor is on Merchant City, and no transaction is written (TIRC-C09-AC-02; TIRC-BR-096) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: TIRC-REQ-F-098 (business rule)

**Business need (TIRC-C09-N-02):** The system shall name the empty field with its message: 'Type CD can NOT be empty...', 'Category CD can NOT be empty...', 'Source can NOT be empty...', 'Description can NOT be empty...', 'Amount can NOT be empty...', 'Orig Date can NOT be empty...', 'Proc Date can NOT be empty...', 'Merchant Name can NOT be empty...', 'Merchant City can NOT be empty...' or 'Merchant Zip can NOT be empty...'.

**As built today:** If the transaction type code is blank, then the system shall show 'Type CD can NOT be empty...', put the cursor on the type code and redisplay the screen without adding the transaction.

#### Acceptance criteria

1. If the transaction type code is blank, then the system shall show 'Type CD can NOT be empty...', put the cursor on the type code and redisplay the screen without adding the transaction. (rules TIRC-BR-097)
2. GIVEN Type CD: (blank) WHEN the Transaction Add screen processes these inputs THEN 'Type CD can NOT be empty...' with the cursor on Type CD (TIRC-C09-AC-03; TIRC-BR-097) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: TIRC-REQ-F-099 (business rule)

**Business need (TIRC-C09-N-02):** The system shall name the empty field with its message: 'Type CD can NOT be empty...', 'Category CD can NOT be empty...', 'Source can NOT be empty...', 'Description can NOT be empty...', 'Amount can NOT be empty...', 'Orig Date can NOT be empty...', 'Proc Date can NOT be empty...', 'Merchant Name can NOT be empty...', 'Merchant City can NOT be empty...' or 'Merchant Zip can NOT be empty...'.

**As built today:** If the type code is filled and the category code is blank, then the system shall show 'Category CD can NOT be empty...', put the cursor on the category code and redisplay the screen without adding the transaction.

#### Acceptance criteria

1. If the type code is filled and the category code is blank, then the system shall show 'Category CD can NOT be empty...', put the cursor on the category code and redisplay the screen without adding the transaction. (rules TIRC-BR-098)
2. GIVEN Type CD: 01; Category CD: (blank) WHEN the Transaction Add screen processes these inputs THEN 'Category CD can NOT be empty...' (TIRC-C09-AC-04; TIRC-BR-098) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: TIRC-REQ-F-100 (business rule)

**Business need (TIRC-C09-N-02):** The system shall name the empty field with its message: 'Type CD can NOT be empty...', 'Category CD can NOT be empty...', 'Source can NOT be empty...', 'Description can NOT be empty...', 'Amount can NOT be empty...', 'Orig Date can NOT be empty...', 'Proc Date can NOT be empty...', 'Merchant Name can NOT be empty...', 'Merchant City can NOT be empty...' or 'Merchant Zip can NOT be empty...'.

**As built today:** If every field before it is filled and the transaction source is blank, then the system shall show 'Source can NOT be empty...', put the cursor on the source and redisplay the screen without adding the transaction.

#### Acceptance criteria

1. If every field before it is filled and the transaction source is blank, then the system shall show 'Source can NOT be empty...', put the cursor on the source and redisplay the screen without adding the transaction. (rules TIRC-BR-099)
2. GIVEN Type CD: 01; Category CD: 0001; Source: (blank) WHEN the Transaction Add screen processes these inputs THEN 'Source can NOT be empty...' (TIRC-C09-AC-05; TIRC-BR-099) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: TIRC-REQ-F-101 (business rule)

**Business need (TIRC-C09-N-02):** The system shall name the empty field with its message: 'Type CD can NOT be empty...', 'Category CD can NOT be empty...', 'Source can NOT be empty...', 'Description can NOT be empty...', 'Amount can NOT be empty...', 'Orig Date can NOT be empty...', 'Proc Date can NOT be empty...', 'Merchant Name can NOT be empty...', 'Merchant City can NOT be empty...' or 'Merchant Zip can NOT be empty...'.

**As built today:** If every field before it is filled and the description is blank, then the system shall show 'Description can NOT be empty...', put the cursor on the description and redisplay the screen without adding the transaction.

#### Acceptance criteria

1. If every field before it is filled and the description is blank, then the system shall show 'Description can NOT be empty...', put the cursor on the description and redisplay the screen without adding the transaction. (rules TIRC-BR-100)
2. GIVEN Source: POS TERM; Description: (blank) WHEN the Transaction Add screen processes these inputs THEN 'Description can NOT be empty...' (TIRC-C09-AC-06; TIRC-BR-100) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: TIRC-REQ-F-102 (business rule)

**Business need (TIRC-C09-N-02):** The system shall name the empty field with its message: 'Type CD can NOT be empty...', 'Category CD can NOT be empty...', 'Source can NOT be empty...', 'Description can NOT be empty...', 'Amount can NOT be empty...', 'Orig Date can NOT be empty...', 'Proc Date can NOT be empty...', 'Merchant Name can NOT be empty...', 'Merchant City can NOT be empty...' or 'Merchant Zip can NOT be empty...'.

**As built today:** If every field before it is filled and the amount is blank, then the system shall show 'Amount can NOT be empty...', put the cursor on the amount and redisplay the screen without adding the transaction.

#### Acceptance criteria

1. If every field before it is filled and the amount is blank, then the system shall show 'Amount can NOT be empty...', put the cursor on the amount and redisplay the screen without adding the transaction. (rules TIRC-BR-101)
2. GIVEN Description: Grocery purchase; Amount: (blank) WHEN the Transaction Add screen processes these inputs THEN 'Amount can NOT be empty...' (TIRC-C09-AC-07; TIRC-BR-101) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: TIRC-REQ-F-103 (business rule)

**Business need (TIRC-C09-N-02):** The system shall name the empty field with its message: 'Type CD can NOT be empty...', 'Category CD can NOT be empty...', 'Source can NOT be empty...', 'Description can NOT be empty...', 'Amount can NOT be empty...', 'Orig Date can NOT be empty...', 'Proc Date can NOT be empty...', 'Merchant Name can NOT be empty...', 'Merchant City can NOT be empty...' or 'Merchant Zip can NOT be empty...'.

**As built today:** If every field before it is filled and the origination date is blank, then the system shall show 'Orig Date can NOT be empty...', put the cursor on the origination date and redisplay the screen without adding the transaction.

#### Acceptance criteria

1. If every field before it is filled and the origination date is blank, then the system shall show 'Orig Date can NOT be empty...', put the cursor on the origination date and redisplay the screen without adding the transaction. (rules TIRC-BR-102)
2. GIVEN Amount: +00000050.00; Orig Date: (blank) WHEN the Transaction Add screen processes these inputs THEN 'Orig Date can NOT be empty...' (TIRC-C09-AC-08; TIRC-BR-102) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: TIRC-REQ-F-104 (business rule)

**Business need (TIRC-C09-N-02):** The system shall name the empty field with its message: 'Type CD can NOT be empty...', 'Category CD can NOT be empty...', 'Source can NOT be empty...', 'Description can NOT be empty...', 'Amount can NOT be empty...', 'Orig Date can NOT be empty...', 'Proc Date can NOT be empty...', 'Merchant Name can NOT be empty...', 'Merchant City can NOT be empty...' or 'Merchant Zip can NOT be empty...'.

**As built today:** If every field before it is filled and the processing date is blank, then the system shall show 'Proc Date can NOT be empty...', put the cursor on the processing date and redisplay the screen without adding the transaction.

#### Acceptance criteria

1. If every field before it is filled and the processing date is blank, then the system shall show 'Proc Date can NOT be empty...', put the cursor on the processing date and redisplay the screen without adding the transaction. (rules TIRC-BR-103)
2. GIVEN Orig Date: 2026-11-30; Proc Date: (blank) WHEN the Transaction Add screen processes these inputs THEN 'Proc Date can NOT be empty...' (TIRC-C09-AC-09; TIRC-BR-103) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 9: TIRC-REQ-F-105 (business rule)

**Business need (TIRC-C09-N-02):** The system shall name the empty field with its message: 'Type CD can NOT be empty...', 'Category CD can NOT be empty...', 'Source can NOT be empty...', 'Description can NOT be empty...', 'Amount can NOT be empty...', 'Orig Date can NOT be empty...', 'Proc Date can NOT be empty...', 'Merchant Name can NOT be empty...', 'Merchant City can NOT be empty...' or 'Merchant Zip can NOT be empty...'.

**As built today:** If every field before it is filled and the merchant name is blank, then the system shall show 'Merchant Name can NOT be empty...', put the cursor on the merchant name and redisplay the screen without adding the transaction.

#### Acceptance criteria

1. If every field before it is filled and the merchant name is blank, then the system shall show 'Merchant Name can NOT be empty...', put the cursor on the merchant name and redisplay the screen without adding the transaction. (rules TIRC-BR-104)
2. GIVEN Merchant ID: 123456789; Merchant Name: (blank) WHEN the Transaction Add screen processes these inputs THEN 'Merchant Name can NOT be empty...' (TIRC-C09-AC-10; TIRC-BR-104) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 10: TIRC-REQ-F-106 (business rule)

**Business need (TIRC-C09-N-02):** The system shall name the empty field with its message: 'Type CD can NOT be empty...', 'Category CD can NOT be empty...', 'Source can NOT be empty...', 'Description can NOT be empty...', 'Amount can NOT be empty...', 'Orig Date can NOT be empty...', 'Proc Date can NOT be empty...', 'Merchant Name can NOT be empty...', 'Merchant City can NOT be empty...' or 'Merchant Zip can NOT be empty...'.

**As built today:** If every field before it is filled and the merchant city is blank, then the system shall show 'Merchant City can NOT be empty...', put the cursor on the merchant city and redisplay the screen without adding the transaction.

#### Acceptance criteria

1. If every field before it is filled and the merchant city is blank, then the system shall show 'Merchant City can NOT be empty...', put the cursor on the merchant city and redisplay the screen without adding the transaction. (rules TIRC-BR-105)
2. GIVEN Merchant Name: Corner Store; Merchant City: (blank) WHEN the Transaction Add screen processes these inputs THEN 'Merchant City can NOT be empty...' (TIRC-C09-AC-11; TIRC-BR-105) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 11: TIRC-REQ-F-107 (business rule)

**Business need (TIRC-C09-N-02):** The system shall name the empty field with its message: 'Type CD can NOT be empty...', 'Category CD can NOT be empty...', 'Source can NOT be empty...', 'Description can NOT be empty...', 'Amount can NOT be empty...', 'Orig Date can NOT be empty...', 'Proc Date can NOT be empty...', 'Merchant Name can NOT be empty...', 'Merchant City can NOT be empty...' or 'Merchant Zip can NOT be empty...'.

**As built today:** If every field before it is filled and the merchant ZIP is blank, then the system shall show 'Merchant Zip can NOT be empty...', put the cursor on the ZIP field and redisplay the screen without adding the transaction.

#### Acceptance criteria

1. If every field before it is filled and the merchant ZIP is blank, then the system shall show 'Merchant Zip can NOT be empty...', put the cursor on the ZIP field and redisplay the screen without adding the transaction. (rules TIRC-BR-106)
2. GIVEN Merchant City: Springfield; Merchant Zip: (blank) WHEN the Transaction Add screen processes these inputs THEN 'Merchant Zip can NOT be empty...' (TIRC-C09-AC-12; TIRC-BR-106) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 12: TIRC-REQ-F-108 (business rule)

**Business need (TIRC-C09-N-01):** The system shall require every detail of a new transaction, checking type code, category code, source, description, amount, origination date, processing date, merchant ID, merchant name, merchant city and merchant ZIP in that order, and shall report only the first empty one.

**As built today:** When all eleven transaction fields are filled, the system shall pass the empty-field check and go on to the numeric and format checks (type and category codes, amount, dates, merchant ID).

#### Acceptance criteria

1. When all eleven transaction fields are filled, the system shall pass the empty-field check and go on to the numeric and format checks (type and category codes, amount, dates, merchant ID). (rules TIRC-BR-107)
2. GIVEN All eleven fields: filled; Type CD: AB WHEN the Transaction Add screen processes these inputs THEN No empty-field message; the numeric check then shows 'Type CD must be Numeric...' (TIRC-C09-AC-13; TIRC-BR-107)

### Requirement 13: TIRC-REQ-F-109 (business rule)

**Business need (TIRC-C09-N-03):** The system shall accept an amount only in the form of a sign, 8 digits, a point and 2 digits, replying 'Amount should be in format -99999999.99' otherwise.

**As built today:** If the entered amount does not start with '-' or '+', or positions 2-9 are not digits, or position 10 is not '.', or positions 11-12 are not digits, then the system shall reject the entry with 'Amount should be in format -99999999.99' and not add the transaction.

#### Acceptance criteria

1. If the entered amount does not start with '-' or '+', or positions 2-9 are not digits, or position 10 is not '.', or positions 11-12 are not digits, then the system shall reject the entry with 'Amount should be in format -99999999.99' and not add the transaction. (rules TIRC-BR-108)
2. GIVEN all fields are filled and the amount is entered as 125.50 WHEN the user presses Enter on the Transaction Add screen THEN 'Amount should be in format -99999999.99' is shown and the transaction is not added (TIRC-C09-AC-14; TIRC-BR-108)

### Requirement 14: TIRC-REQ-F-110 (design note)

**Business need (TIRC-C09-N-04):** The system shall record the amount exactly as entered, to 2 decimals with its sign, and show it back as +99999999.99.

**As built today:** When the amount passes the format check, the system shall convert it to a signed number with 2 decimals, show it back on the screen in the format +99999999.99, and store that value as the transaction amount when the transaction is added.

#### Acceptance criteria

1. When the amount passes the format check, the system shall convert it to a signed number with 2 decimals, show it back on the screen in the format +99999999.99, and store that value as the transaction amount when the transaction is added. (rules TIRC-BR-109)
2. GIVEN all fields are filled and the amount is entered as +00000125.50 WHEN the amount passes the format check and the transaction is added THEN the screen shows the amount as +00000125.50 and the stored transaction amount is 125.50 (TIRC-C09-AC-15; TIRC-BR-109)
