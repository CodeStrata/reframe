# Requirements: Confirm and record a new transaction (TIRC-C10)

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
