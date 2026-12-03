# Confirm and record a new transaction (TIRC-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Transaction Inquiry Reporting and Consolidation · runs as online · risk high

## Introduction

Once a new transaction has passed every check and the user has confirmed it, it is saved with the next transaction ID and the user is told that ID. The system must never reuse an existing transaction ID, and it must never report success when the save failed.

**User story:** As a signed-on user adding a transaction, I want to confirm the validated entry and have it saved with the next transaction ID, so that the transaction is recorded on the transaction file and I know its ID.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TIRC-C10-N-01**: The system shall reject a confirmation value other than Y, y, N, n or blank with 'Invalid value. Valid values are (Y/N)...'. (restates TIRC-REQ-F-111)
- **TIRC-C10-N-02**: The system shall give each new transaction an ID one higher than the highest existing ID, as a 16-digit zero-padded number, starting at 0000000000000001 when there are none. (restates TIRC-REQ-F-112, TIRC-REQ-F-113)
- **TIRC-C10-N-03**: The system shall record the new transaction with the entered type, category, source, description, amount, card, merchant ID, name, city and ZIP, and original and processing dates. (restates TIRC-REQ-F-114)
- **TIRC-C10-N-04**: The system shall confirm a successful save with 'Transaction added successfully. Your Tran ID is <new ID>.' and a cleared form. (restates TIRC-REQ-F-115)
- **TIRC-C10-N-05**: The system shall add nothing and reply 'Tran ID already exist...' when the ID is already taken, or 'Unable to Add Transaction...' (recording the failure) when the save fails for any other reason. (restates TIRC-REQ-F-116, TIRC-REQ-F-117)

## Requirements

### Requirement 1: TIRC-REQ-F-111 (business rule)

**Business need (TIRC-C10-N-01):** The system shall reject a confirmation value other than Y, y, N, n or blank with 'Invalid value. Valid values are (Y/N)...'.

**As built today:** If all key and detail fields of a new transaction have passed validation and the confirmation field holds any value other than 'Y', 'y', 'N', 'n' or blank, then the system shall reject the entry with 'Invalid value. Valid values are (Y/N)...', place the cursor on the confirmation field and add nothing.

#### Acceptance criteria

1. If all key and detail fields of a new transaction have passed validation and the confirmation field holds any value other than 'Y', 'y', 'N', 'n' or blank, then the system shall reject the entry with 'Invalid value. Valid values are (Y/N)...', place the cursor on the confirmation field and add nothing. (rules TIRC-BR-110)
2. GIVEN Confirm: X; All other fields: valid WHEN the Transaction Add screen processes these inputs THEN Message 'Invalid value. Valid values are (Y/N)...' shown, cursor on Confirm, no transaction written (TIRC-C10-AC-01; TIRC-BR-110) *Legacy interaction: (Y/N), cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Confirm: 1 WHEN the Transaction Add screen processes these inputs THEN Message 'Invalid value. Valid values are (Y/N)...' shown, no transaction written (TIRC-C10-AC-02; TIRC-BR-110) *Legacy interaction: (Y/N), cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: TIRC-REQ-F-112 (business rule)

**Business need (TIRC-C10-N-02):** The system shall give each new transaction an ID one higher than the highest existing ID, as a 16-digit zero-padded number, starting at 0000000000000001 when there are none.

**As built today:** When the operator confirms adding a validated transaction, the system shall give the new transaction an ID one higher than the highest transaction ID on the transaction file, stored as a 16-digit zero-padded number.

#### Acceptance criteria

1. When the operator confirms adding a validated transaction, the system shall give the new transaction an ID one higher than the highest transaction ID on the transaction file, stored as a 16-digit zero-padded number. (rules TIRC-BR-111)
2. GIVEN the highest transaction ID on file is 0000000000000041 and a validated transaction is confirmed WHEN the transaction is added THEN the new transaction gets ID 0000000000000042 (TIRC-C10-AC-06; TIRC-BR-111)

### Requirement 3: TIRC-REQ-F-113 (business rule)

**Business need (TIRC-C10-N-02):** The system shall give each new transaction an ID one higher than the highest existing ID, as a 16-digit zero-padded number, starting at 0000000000000001 when there are none.

**As built today:** When the backward read finds no earlier record on the transaction file (end of file), the system shall treat the last ID as zero, so the new transaction gets ID 0000000000000001.

#### Acceptance criteria

1. When the backward read finds no earlier record on the transaction file (end of file), the system shall treat the last ID as zero, so the new transaction gets ID 0000000000000001. (rules TIRC-BR-112)
2. GIVEN Backward read result: end of file WHEN the Transaction Add function processes these inputs THEN The new transaction ID is 0000000000000001 (TIRC-C10-AC-03; TIRC-BR-112)

### Requirement 4: TIRC-REQ-F-114 (design note)

**Business need (TIRC-C10-N-03):** The system shall record the new transaction with the entered type, category, source, description, amount, card, merchant ID, name, city and ZIP, and original and processing dates.

**As built today:** When the new transaction ID is assigned, the system shall build the transaction record from the screen's type code, category code, source, description, amount, card number, merchant ID, name, city and zip, and the original and processing dates, then write it to the transaction file.

#### Acceptance criteria

1. When the new transaction ID is assigned, the system shall build the transaction record from the screen's type code, category code, source, description, amount, card number, merchant ID, name, city and zip, and the original and processing dates, then write it to the transaction file. (rules TIRC-BR-113)
2. GIVEN a confirmed entry with type 01, category 0001, source POS TERM, description, amount +00000125.50, card 4111111111111111, merchant ID, name, city and zip, and original and processing dates, and assigned ID 0000000000000042 WHEN the record is built THEN transaction 0000000000000042 is written to the transaction file with exactly those values (TIRC-C10-AC-07; TIRC-BR-113)

### Requirement 5: TIRC-REQ-F-115 (formatting)

**Business need (TIRC-C10-N-04):** The system shall confirm a successful save with 'Transaction added successfully. Your Tran ID is <new ID>.' and a cleared form.

**As built today:** When the write succeeds, the system shall clear all input fields and show in green 'Transaction added successfully. Your Tran ID is <new ID>.'

#### Acceptance criteria

1. When the write succeeds, the system shall clear all input fields and show in green 'Transaction added successfully. Your Tran ID is <new ID>.' (rules TIRC-BR-114)
2. GIVEN transaction 0000000000000042 has been written successfully WHEN the screen is redisplayed THEN all input fields are cleared and 'Transaction added successfully. Your Tran ID is 0000000000000042.' is shown in green (TIRC-C10-AC-08; TIRC-BR-114)

### Requirement 6: TIRC-REQ-F-116 (error handling)

**Business need (TIRC-C10-N-05):** The system shall add nothing and reply 'Tran ID already exist...' when the ID is already taken, or 'Unable to Add Transaction...' (recording the failure) when the save fails for any other reason.

**As built today:** If writing the new transaction fails because its ID already exists, then the system shall show 'Tran ID already exist...' with the cursor on the account ID and add nothing.

#### Acceptance criteria

1. If writing the new transaction fails because its ID already exists, then the system shall show 'Tran ID already exist...' with the cursor on the account ID and add nothing. (rules TIRC-BR-115)
2. GIVEN Write result: duplicate key WHEN the Transaction Add screen processes these inputs THEN 'Tran ID already exist...' is shown (TIRC-C10-AC-04; TIRC-BR-115) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: TIRC-REQ-F-117 (error handling)

**Business need (TIRC-C10-N-05):** The system shall add nothing and reply 'Tran ID already exist...' when the ID is already taken, or 'Unable to Add Transaction...' (recording the failure) when the save fails for any other reason.

**As built today:** If writing the new transaction fails for any other reason, then the system shall show 'Unable to Add Transaction...', log the response codes, and add nothing.

#### Acceptance criteria

1. If writing the new transaction fails for any other reason, then the system shall show 'Unable to Add Transaction...', log the response codes, and add nothing. (rules TIRC-BR-116)
2. GIVEN Write result: file not available WHEN the Transaction Add screen processes these inputs THEN 'Unable to Add Transaction...' is shown (TIRC-C10-AC-05; TIRC-BR-116)

## Screens and components

### Add transaction (S-TRANSACTION-ADD)

Key in a new transaction for an account or card, have every field checked, confirm it and record it; can start from a copy of the last transaction.

Prototype: `ui-reference/index.html#/S-TRANSACTION-ADD`. Replaces the legacy screens COTRN2A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Result | message | Success (green, icon and text): 'Transaction added successfully. Your Tran ID is <id>.' Failure: 'Unable to lookup Acct in XREF AIX file...', 'Tran ID already exist...' or 'Unable to Add Transaction...'. Other keys do nothing (no 'Invalid key pressed' message) |  |  | TIRC-REQ-F-115, TIRC-REQ-F-116, TIRC-REQ-F-117 |
| Add this transaction? | dialog | Summary of the transaction. 'Add transaction' (Enter) or 'Back to editing' (Esc). Replaces typing Y/N, so 'Invalid value. Valid values are (Y/N)...' cannot occur and 'Confirm to add this transaction...' becomes the dialog itself |  |  | TIRC-REQ-F-111 |
| Add transaction | button | Records the transaction with the next transaction ID |  |  | TIRC-REQ-F-112, TIRC-REQ-F-113, TIRC-REQ-F-114 |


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
| TIRC-BR-110 | Reject invalid confirmation value | business rule | WHEN all key and detail fields of a new transaction have passed validation and the confirmation field holds any value other than 'Y', 'y', 'N', 'n' or blank, THE Transaction Add screen SHALL reject the entry with 'Invalid value. Valid values are (Y/N)...', place the cursor on the confirmation field and add nothing. | medium | app/cbl/COTRN02C.cbl:164-188, app/cbl/COTRN02C.cbl:516-534 |
| TIRC-BR-111 | Assign next ID and build transaction | business rule | WHEN the operator confirms adding a validated transaction, THE Transaction Add function SHALL give the new transaction an ID one higher than the highest transaction ID on the transaction file, stored as a 16-digit zero-padded number. | high | app/cbl/COTRN02C.cbl:442-466, app/cbl/COTRN02C.cbl:641-708, app/cbl/COTRN02C.cbl:723-734, app/cpy/CVTRA05Y.cpy:5 |
| TIRC-BR-112 | Default transaction ID when store empty | business rule | WHEN the backward read finds no earlier record on the transaction file (end of file), THE Transaction Add function SHALL treat the last ID as zero, so the new transaction gets ID 0000000000000001. | high | app/cbl/COTRN02C.cbl:442-466, app/cbl/COTRN02C.cbl:641-708, app/cbl/COTRN02C.cbl:723-734, app/cpy/CVTRA05Y.cpy:5 |
| TIRC-BR-113 | Assign next ID and build transaction | design note | WHEN the new transaction ID is assigned, THE Transaction Add function SHALL build the transaction record from the screen's type code, category code, source, description, amount, card number, merchant ID, name, city and zip, and the original and processing dates, then write it to the transaction file. | high | app/cbl/COTRN02C.cbl:442-466, app/cbl/COTRN02C.cbl:641-708, app/cbl/COTRN02C.cbl:723-734, app/cpy/CVTRA05Y.cpy:5 |
| TIRC-BR-114 | Assign next ID and build transaction | formatting | WHEN the write succeeds, THE Transaction Add screen SHALL clear all input fields and show in green 'Transaction added successfully. Your Tran ID is <new ID>.' | high | app/cbl/COTRN02C.cbl:442-466, app/cbl/COTRN02C.cbl:641-708, app/cbl/COTRN02C.cbl:723-734, app/cpy/CVTRA05Y.cpy:5 |
| TIRC-BR-115 | Report transaction add failure | error handling | WHEN writing the new transaction fails because its ID already exists, THE Transaction Add screen SHALL show 'Tran ID already exist...' with the cursor on the account ID and add nothing. | medium | app/cbl/COTRN02C.cbl:723-749 |
| TIRC-BR-116 | Report transaction add failure | error handling | WHEN writing the new transaction fails for any other reason, THE Transaction Add screen SHALL show 'Unable to Add Transaction...', log the response codes, and add nothing. | medium | app/cbl/COTRN02C.cbl:723-749 |

### Worked examples

- TIRC-BR-110: Confirm = X; All other fields = valid → Message 'Invalid value. Valid values are (Y/N)...' shown, cursor on Confirm, no transaction written
- TIRC-BR-110: Confirm = 1 → Message 'Invalid value. Valid values are (Y/N)...' shown, no transaction written
- TIRC-BR-112: Backward read result = end of file → The new transaction ID is 0000000000000001
- TIRC-BR-115: Write result = duplicate key → 'Tran ID already exist...' is shown
- TIRC-BR-116: Write result = file not available → 'Unable to Add Transaction...' is shown

## Decision tables

#### Confirmation and write outcome

| Confirmation value | Transaction file write result | Transaction Add result | Rule |
|---|---|---|---|
| 'Y' or 'y' | success | Clear input fields; show in green 'Transaction added successfully. Your Tran ID is <new ID>.' | TIRC-BR-114 |
| 'Y' or 'y' | ID already exists | Show 'Tran ID already exist...', cursor on account ID, add nothing | TIRC-BR-115 |
| 'Y' or 'y' | other failure | Show 'Unable to Add Transaction...', log response codes, add nothing | TIRC-BR-116 |
| any value other than 'Y', 'y', 'N', 'n' or blank | not written | Reject with 'Invalid value. Valid values are (Y/N)...', cursor on confirmation, add nothing | TIRC-BR-110 |
| 'N' or 'n' | not written | **Gap:** No rule says what the screen does when the operator declines with 'N'/'n'. | |
| blank | not written | **Gap:** No rule says what the screen does when the confirmation is left blank after validation passes. | |


## Design notes

- TIRC-BR-113: Insert the new transaction as one record keyed by the assigned ID, so a duplicate key is detected by the store. Assign the next ID with a sequence or a max-plus-one inside the same transaction.

## Open questions

- SME-168: On the add-transaction screen, what should the exit key (PF3) do? (Business analyst) On TIRC-BR-111.
- SME-169: On the add-transaction screen, what should happen when someone opens it directly, with no information passed in from a previous screen? (Business analyst) On TIRC-BR-111.
- SME-171: What are the data type and length of the transaction ID that is generated for a new transaction? (Data architect) On TIRC-BR-116, TIRC-BR-110, TIRC-BR-111, TIRC-BR-112, TIRC-BR-114.
- SME-172: A new transaction ID is made by reading the last stored ID and adding one. If several operators add transactions at the same time, must the new system guarantee that each gets a unique ID, rather than relying on a duplicate being rejected? (Solution architect) On TIRC-BR-116, TIRC-BR-110, TIRC-BR-111, TIRC-BR-112, TIRC-BR-114.
- DEF-009: Is this intended? The next ID is read and then written with no lock held between the two steps. Two operators adding at the same time can get the same ID; the second write then fails with 'Tran ID already exist...'. Also, on an empty file the browse start may return NOTFND, which ends the add with 'Transaction ID NOT found...' before the start-from-zero path is reached. (Subject-matter expert) On TIRC-BR-111, TIRC-BR-112, TIRC-BR-114.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (8 in all).
