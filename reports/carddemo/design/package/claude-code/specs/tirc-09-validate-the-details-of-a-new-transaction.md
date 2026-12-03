# Validate the details of a new transaction (TIRC-C09)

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

## Screens and components

### Add transaction (S-TRANSACTION-ADD)

Key in a new transaction for an account or card, have every field checked, confirm it and record it; can start from a copy of the last transaction.

Prototype: `ui-reference/index.html#/S-TRANSACTION-ADD`. Replaces the legacy screens COTRN2A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Type code | text | 2-digit transaction type code | Required: 'Type CD can NOT be empty...' Digits only: 'Type CD must be Numeric...' |  | TIRC-REQ-F-098 |
| Category code | text | 4-digit transaction category code | Required: 'Category CD can NOT be empty...' Digits only: 'Category CD must be Numeric...' |  | TIRC-REQ-F-099 |
| Source | text | Up to 10 characters | Required: 'Source can NOT be empty...' |  | TIRC-REQ-F-100 |
| Description | text | Up to 60 characters | Required: 'Description can NOT be empty...' |  | TIRC-REQ-F-101 |
| Amount | money | Signed amount, e.g. -00000012.50; shown back as +99999999.99 | Required: 'Amount can NOT be empty...' Format: 'Amount should be in format -99999999.99' |  | TIRC-REQ-F-102, TIRC-REQ-F-109, TIRC-REQ-F-110 |
| Original date | date | YYYY-MM-DD | Required: 'Orig Date can NOT be empty...' Format: 'Orig Date should be in format YYYY-MM-DD'. Real date: 'Orig Date - Not a valid date...' (dates outside the checker's supported range are accepted) |  | TIRC-REQ-F-103 |
| Processed date | date | YYYY-MM-DD | Required: 'Proc Date can NOT be empty...' Format: 'Proc Date should be in format YYYY-MM-DD'. Real date: 'Proc Date - Not a valid date...' |  | TIRC-REQ-F-104 |
| Merchant name | text | Up to 30 characters | Required: 'Merchant Name can NOT be empty...' |  | TIRC-REQ-F-105 |
| Merchant city | text | Up to 25 characters | Required: 'Merchant City can NOT be empty...' |  | TIRC-REQ-F-106 |
| Merchant ZIP | text | Up to 10 characters | Required: 'Merchant Zip can NOT be empty...' |  | TIRC-REQ-F-107 |
| Add transaction | button | Checks every field (errors listed in an error summary and beside each field) and, when all pass, opens the confirmation dialog |  |  | TIRC-REQ-F-097, TIRC-REQ-F-108 |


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
| TIRC-BR-096 | All transaction detail fields are mandatory | business rule | WHEN an operator presses Enter on the Transaction Add screen and the account or card number has passed its checks, THE Transaction Add screen SHALL check the fields in this order: type code, category code, source, description, amount, origination date, processing date, merchant ID, merchant name, merchant city, merchant ZIP. It SHALL report only the first empty field and SHALL NOT add the transaction. | high | app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-534, app/cbl/COTRN02C.cbl:163-166 |
| TIRC-BR-097 | Reject empty transaction type code | business rule | WHEN the transaction type code is blank, THE Transaction Add screen SHALL show 'Type CD can NOT be empty...', put the cursor on the type code and redisplay the screen without adding the transaction. | high | app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-534, app/cbl/COTRN02C.cbl:163-166 |
| TIRC-BR-098 | Reject empty transaction category code | business rule | WHEN the type code is filled and the category code is blank, THE Transaction Add screen SHALL show 'Category CD can NOT be empty...', put the cursor on the category code and redisplay the screen without adding the transaction. | high | app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-534, app/cbl/COTRN02C.cbl:163-166 |
| TIRC-BR-099 | Reject empty transaction source | business rule | WHEN every field before it is filled and the transaction source is blank, THE Transaction Add screen SHALL show 'Source can NOT be empty...', put the cursor on the source and redisplay the screen without adding the transaction. | high | app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-534, app/cbl/COTRN02C.cbl:163-166 |
| TIRC-BR-100 | Reject empty transaction description | business rule | WHEN every field before it is filled and the description is blank, THE Transaction Add screen SHALL show 'Description can NOT be empty...', put the cursor on the description and redisplay the screen without adding the transaction. | high | app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-534, app/cbl/COTRN02C.cbl:163-166 |
| TIRC-BR-101 | Reject empty transaction amount | business rule | WHEN every field before it is filled and the amount is blank, THE Transaction Add screen SHALL show 'Amount can NOT be empty...', put the cursor on the amount and redisplay the screen without adding the transaction. | high | app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-534, app/cbl/COTRN02C.cbl:163-166 |
| TIRC-BR-102 | Reject empty origination date | business rule | WHEN every field before it is filled and the origination date is blank, THE Transaction Add screen SHALL show 'Orig Date can NOT be empty...', put the cursor on the origination date and redisplay the screen without adding the transaction. | high | app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-534, app/cbl/COTRN02C.cbl:163-166 |
| TIRC-BR-103 | Reject empty processing date | business rule | WHEN every field before it is filled and the processing date is blank, THE Transaction Add screen SHALL show 'Proc Date can NOT be empty...', put the cursor on the processing date and redisplay the screen without adding the transaction. | high | app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-534, app/cbl/COTRN02C.cbl:163-166 |
| TIRC-BR-104 | Reject empty merchant name | business rule | WHEN every field before it is filled and the merchant name is blank, THE Transaction Add screen SHALL show 'Merchant Name can NOT be empty...', put the cursor on the merchant name and redisplay the screen without adding the transaction. | high | app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-534, app/cbl/COTRN02C.cbl:163-166 |
| TIRC-BR-105 | Reject empty merchant city | business rule | WHEN every field before it is filled and the merchant city is blank, THE Transaction Add screen SHALL show 'Merchant City can NOT be empty...', put the cursor on the merchant city and redisplay the screen without adding the transaction. | high | app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-534, app/cbl/COTRN02C.cbl:163-166 |
| TIRC-BR-106 | Reject empty merchant ZIP code | business rule | WHEN every field before it is filled and the merchant ZIP is blank, THE Transaction Add screen SHALL show 'Merchant Zip can NOT be empty...', put the cursor on the ZIP field and redisplay the screen without adding the transaction. | high | app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-534, app/cbl/COTRN02C.cbl:163-166 |
| TIRC-BR-107 | Accept fully populated transaction entry | business rule | WHEN all eleven transaction fields are filled, THE Transaction Add screen SHALL pass the empty-field check and go on to the numeric and format checks (type and category codes, amount, dates, merchant ID). | high | app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-534, app/cbl/COTRN02C.cbl:163-166 |
| TIRC-BR-108 | Enforce signed amount format | business rule | WHEN the entered amount does not start with '-' or '+', or positions 2-9 are not digits, or position 10 is not '.', or positions 11-12 are not digits, THE Transaction Add screen SHALL reject the entry with 'Amount should be in format -99999999.99' and not add the transaction. | high | app/cbl/COTRN02C.cbl:339-351, app/cbl/COTRN02C.cbl:383-386, app/cbl/COTRN02C.cbl:456-458, app/cbl/COTRN02C.cbl:52-58 |
| TIRC-BR-109 | Normalize entered amount | design note | WHEN the amount passes the format check, THE Transaction Add function SHALL convert it to a signed number with 2 decimals, show it back on the screen in the format +99999999.99, and store that value as the transaction amount when the transaction is added. | high | app/cbl/COTRN02C.cbl:339-351, app/cbl/COTRN02C.cbl:383-386, app/cbl/COTRN02C.cbl:456-458, app/cbl/COTRN02C.cbl:52-58 |

### Worked examples

- TIRC-BR-096: Type CD = (blank); Merchant City = (blank) → Only 'Type CD can NOT be empty...' is shown; no transaction is written
- TIRC-BR-096: Merchant City = (blank); All other fields = filled → 'Merchant City can NOT be empty...' is shown, the cursor is on Merchant City, and no transaction is written
- TIRC-BR-097: Type CD = (blank) → 'Type CD can NOT be empty...' with the cursor on Type CD
- TIRC-BR-098: Type CD = 01; Category CD = (blank) → 'Category CD can NOT be empty...'
- TIRC-BR-099: Type CD = 01; Category CD = 0001; Source = (blank) → 'Source can NOT be empty...'
- TIRC-BR-100: Source = POS TERM; Description = (blank) → 'Description can NOT be empty...'
- TIRC-BR-101: Description = Grocery purchase; Amount = (blank) → 'Amount can NOT be empty...'
- TIRC-BR-102: Amount = +00000050.00; Orig Date = (blank) → 'Orig Date can NOT be empty...'
- TIRC-BR-103: Orig Date = 2026-11-30; Proc Date = (blank) → 'Proc Date can NOT be empty...'
- TIRC-BR-104: Merchant ID = 123456789; Merchant Name = (blank) → 'Merchant Name can NOT be empty...'
- TIRC-BR-105: Merchant Name = Corner Store; Merchant City = (blank) → 'Merchant City can NOT be empty...'
- TIRC-BR-106: Merchant City = Springfield; Merchant Zip = (blank) → 'Merchant Zip can NOT be empty...'
- TIRC-BR-107: All eleven fields = filled; Type CD = AB → No empty-field message; the numeric check then shows 'Type CD must be Numeric...'

## Decision tables

#### First empty transaction detail field

| First blank field in check order | Transaction Add result (transaction not added unless no field is blank) | Rule |
|---|---|---|
| type code | 'Type CD can NOT be empty...', cursor on type code | TIRC-BR-097 |
| category code | 'Category CD can NOT be empty...', cursor on category code | TIRC-BR-098 |
| source | 'Source can NOT be empty...', cursor on source | TIRC-BR-099 |
| description | 'Description can NOT be empty...', cursor on description | TIRC-BR-100 |
| amount | 'Amount can NOT be empty...', cursor on amount | TIRC-BR-101 |
| origination date | 'Orig Date can NOT be empty...', cursor on origination date | TIRC-BR-102 |
| processing date | 'Proc Date can NOT be empty...', cursor on processing date | TIRC-BR-103 |
| merchant ID | Report merchant ID as the first empty field; not added | TIRC-BR-096 |
| merchant name | 'Merchant Name can NOT be empty...', cursor on merchant name | TIRC-BR-104 |
| merchant city | 'Merchant City can NOT be empty...', cursor on merchant city | TIRC-BR-105 |
| merchant ZIP | 'Merchant Zip can NOT be empty...', cursor on ZIP | TIRC-BR-106 |
| none (all eleven filled) | Pass the empty-field check; go on to numeric and format checks | TIRC-BR-107 |


## Design notes

- TIRC-BR-109: Parse the validated amount into a fixed-point decimal with 2 places (never a float), store that value, and format it back as +99999999.99 for display.

## Open questions

- SME-170: When adding a transaction, the date check deliberately accepts dates that the date routine flags with message 2513, for both the original date and the processing date. What date condition does 2513 stand for, and should the new system still accept those dates? Should the processing date also have to be on or after the original date? (Card operations SME) On TIRC-BR-108, TIRC-BR-109.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (15 in all).
