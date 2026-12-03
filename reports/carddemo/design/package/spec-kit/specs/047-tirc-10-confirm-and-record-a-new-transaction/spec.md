# Feature specification: Confirm and record a new transaction

**Feature:** TIRC-C10 · Transaction Inquiry Reporting and Consolidation · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TIRC-C10)

As a signed-on user adding a transaction, I want to confirm the validated entry and have it saved with the next transaction ID, so that the transaction is recorded on the transaction file and I know its ID.

Once a new transaction has passed every check and the user has confirmed it, it is saved with the next transaction ID and the user is told that ID. The system must never reuse an existing transaction ID, and it must never report success when the save failed.

**Acceptance scenarios:**

1. **Given** Confirm: X; All other fields: valid, **when** the Transaction Add screen processes these inputs, **then** Message 'Invalid value. Valid values are (Y/N)...' shown, cursor on Confirm, no transaction written (TIRC-C10-AC-01)
2. **Given** Confirm: 1, **when** the Transaction Add screen processes these inputs, **then** Message 'Invalid value. Valid values are (Y/N)...' shown, no transaction written (TIRC-C10-AC-02)
3. **Given** Backward read result: end of file, **when** the Transaction Add function processes these inputs, **then** The new transaction ID is 0000000000000001 (TIRC-C10-AC-03)
4. **Given** Write result: duplicate key, **when** the Transaction Add screen processes these inputs, **then** 'Tran ID already exist...' is shown (TIRC-C10-AC-04)
5. **Given** Write result: file not available, **when** the Transaction Add screen processes these inputs, **then** 'Unable to Add Transaction...' is shown (TIRC-C10-AC-05)
6. **Given** the highest transaction ID on file is 0000000000000041 and a validated transaction is confirmed, **when** the transaction is added, **then** the new transaction gets ID 0000000000000042 (TIRC-C10-AC-06)
7. **Given** a confirmed entry with type 01, category 0001, source POS TERM, description, amount +00000125.50, card 4111111111111111, merchant ID, name, city and zip, and original and processing dates, and assigned ID 0000000000000042, **when** the record is built, **then** transaction 0000000000000042 is written to the transaction file with exactly those values (TIRC-C10-AC-07)
8. **Given** transaction 0000000000000042 has been written successfully, **when** the screen is redisplayed, **then** all input fields are cleared and 'Transaction added successfully. Your Tran ID is 0000000000000042.' is shown in green (TIRC-C10-AC-08)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TIRC-C10-N-01**: The system shall reject a confirmation value other than Y, y, N, n or blank with 'Invalid value. Valid values are (Y/N)...'. (restates TIRC-REQ-F-111)
- **TIRC-C10-N-02**: The system shall give each new transaction an ID one higher than the highest existing ID, as a 16-digit zero-padded number, starting at 0000000000000001 when there are none. (restates TIRC-REQ-F-112, TIRC-REQ-F-113)
- **TIRC-C10-N-03**: The system shall record the new transaction with the entered type, category, source, description, amount, card, merchant ID, name, city and ZIP, and original and processing dates. (restates TIRC-REQ-F-114)
- **TIRC-C10-N-04**: The system shall confirm a successful save with 'Transaction added successfully. Your Tran ID is <new ID>.' and a cleared form. (restates TIRC-REQ-F-115)
- **TIRC-C10-N-05**: The system shall add nothing and reply 'Tran ID already exist...' when the ID is already taken, or 'Unable to Add Transaction...' (recording the failure) when the save fails for any other reason. (restates TIRC-REQ-F-116, TIRC-REQ-F-117)

## Requirements

### Functional requirements

- **TIRC-REQ-F-111** (business rule): The system shall reject a confirmation value other than Y, y, N, n or blank with 'Invalid value. Valid values are (Y/N)...'. *As built today:* If all key and detail fields of a new transaction have passed validation and the confirmation field holds any value other than 'Y', 'y', 'N', 'n' or blank, then the system shall reject the entry with 'Invalid value. Valid values are (Y/N)...', place the cursor on the confirmation field and add nothing. Rules: TIRC-BR-110.
- **TIRC-REQ-F-112** (business rule): The system shall give each new transaction an ID one higher than the highest existing ID, as a 16-digit zero-padded number, starting at 0000000000000001 when there are none. *As built today:* When the operator confirms adding a validated transaction, the system shall give the new transaction an ID one higher than the highest transaction ID on the transaction file, stored as a 16-digit zero-padded number. Rules: TIRC-BR-111.
- **TIRC-REQ-F-113** (business rule): The system shall give each new transaction an ID one higher than the highest existing ID, as a 16-digit zero-padded number, starting at 0000000000000001 when there are none. *As built today:* When the backward read finds no earlier record on the transaction file (end of file), the system shall treat the last ID as zero, so the new transaction gets ID 0000000000000001. Rules: TIRC-BR-112.
- **TIRC-REQ-F-114** (design note): The system shall record the new transaction with the entered type, category, source, description, amount, card, merchant ID, name, city and ZIP, and original and processing dates. *As built today:* When the new transaction ID is assigned, the system shall build the transaction record from the screen's type code, category code, source, description, amount, card number, merchant ID, name, city and zip, and the original and processing dates, then write it to the transaction file. Rules: TIRC-BR-113.
- **TIRC-REQ-F-115** (formatting): The system shall confirm a successful save with 'Transaction added successfully. Your Tran ID is <new ID>.' and a cleared form. *As built today:* When the write succeeds, the system shall clear all input fields and show in green 'Transaction added successfully. Your Tran ID is <new ID>.' Rules: TIRC-BR-114.
- **TIRC-REQ-F-116** (error handling): The system shall add nothing and reply 'Tran ID already exist...' when the ID is already taken, or 'Unable to Add Transaction...' (recording the failure) when the save fails for any other reason. *As built today:* If writing the new transaction fails because its ID already exists, then the system shall show 'Tran ID already exist...' with the cursor on the account ID and add nothing. Rules: TIRC-BR-115.
- **TIRC-REQ-F-117** (error handling): The system shall add nothing and reply 'Tran ID already exist...' when the ID is already taken, or 'Unable to Add Transaction...' (recording the failure) when the save fails for any other reason. *As built today:* If writing the new transaction fails for any other reason, then the system shall show 'Unable to Add Transaction...', log the response codes, and add nothing. Rules: TIRC-BR-116.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TIRC-BR-110 | Reject invalid confirmation value | business rule | WHEN all key and detail fields of a new transaction have passed validation and the confirmation field holds any value other than 'Y', 'y', 'N', 'n' or blank, THE Transaction Add screen SHALL reject the entry with 'Invalid value. Valid values are (Y/N)...', place the cursor on the confirmation field and add nothing. | medium | app/cbl/COTRN02C.cbl:164-188, app/cbl/COTRN02C.cbl:516-534 |
| TIRC-BR-111 | Assign next ID and build transaction | business rule | WHEN the operator confirms adding a validated transaction, THE Transaction Add function SHALL give the new transaction an ID one higher than the highest transaction ID on the transaction file, stored as a 16-digit zero-padded number. | high | app/cbl/COTRN02C.cbl:442-466, app/cbl/COTRN02C.cbl:641-708, app/cbl/COTRN02C.cbl:723-734, app/cpy/CVTRA05Y.cpy:5 |
| TIRC-BR-112 | Default transaction ID when store empty | business rule | WHEN the backward read finds no earlier record on the transaction file (end of file), THE Transaction Add function SHALL treat the last ID as zero, so the new transaction gets ID 0000000000000001. | high | app/cbl/COTRN02C.cbl:442-466, app/cbl/COTRN02C.cbl:641-708, app/cbl/COTRN02C.cbl:723-734, app/cpy/CVTRA05Y.cpy:5 |
| TIRC-BR-113 | Assign next ID and build transaction | design note | WHEN the new transaction ID is assigned, THE Transaction Add function SHALL build the transaction record from the screen's type code, category code, source, description, amount, card number, merchant ID, name, city and zip, and the original and processing dates, then write it to the transaction file. | high | app/cbl/COTRN02C.cbl:442-466, app/cbl/COTRN02C.cbl:641-708, app/cbl/COTRN02C.cbl:723-734, app/cpy/CVTRA05Y.cpy:5 |
| TIRC-BR-114 | Assign next ID and build transaction | formatting | WHEN the write succeeds, THE Transaction Add screen SHALL clear all input fields and show in green 'Transaction added successfully. Your Tran ID is <new ID>.' | high | app/cbl/COTRN02C.cbl:442-466, app/cbl/COTRN02C.cbl:641-708, app/cbl/COTRN02C.cbl:723-734, app/cpy/CVTRA05Y.cpy:5 |
| TIRC-BR-115 | Report transaction add failure | error handling | WHEN writing the new transaction fails because its ID already exists, THE Transaction Add screen SHALL show 'Tran ID already exist...' with the cursor on the account ID and add nothing. | medium | app/cbl/COTRN02C.cbl:723-749 |
| TIRC-BR-116 | Report transaction add failure | error handling | WHEN writing the new transaction fails for any other reason, THE Transaction Add screen SHALL show 'Unable to Add Transaction...', log the response codes, and add nothing. | medium | app/cbl/COTRN02C.cbl:723-749 |

### Key entities

- CVACT03Y (file record)
- CVTRA05Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CVACT01Y (working storage)

### Needs clarification

- SME-168: On the add-transaction screen, what should the exit key (PF3) do? (Business analyst) On TIRC-BR-111.
- SME-169: On the add-transaction screen, what should happen when someone opens it directly, with no information passed in from a previous screen? (Business analyst) On TIRC-BR-111.
- SME-171: What are the data type and length of the transaction ID that is generated for a new transaction? (Data architect) On TIRC-BR-116, TIRC-BR-110, TIRC-BR-111, TIRC-BR-112, TIRC-BR-114.
- SME-172: A new transaction ID is made by reading the last stored ID and adding one. If several operators add transactions at the same time, must the new system guarantee that each gets a unique ID, rather than relying on a duplicate being rejected? (Solution architect) On TIRC-BR-116, TIRC-BR-110, TIRC-BR-111, TIRC-BR-112, TIRC-BR-114.
- DEF-009: Is this intended? The next ID is read and then written with no lock held between the two steps. Two operators adding at the same time can get the same ID; the second write then fails with 'Tran ID already exist...'. Also, on an empty file the browse start may return NOTFND, which ends the add with 'Transaction ID NOT found...' before the start-from-zero path is reached. (Subject-matter expert) On TIRC-BR-111, TIRC-BR-112, TIRC-BR-114.

### Decision table gaps

- Confirmation and write outcome: No rule says what the screen does when the operator declines with 'N'/'n'.
- Confirmation and write outcome: No rule says what the screen does when the confirmation is left blank after validation passes.
