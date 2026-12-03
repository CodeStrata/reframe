# Requirements: Run batch interest calculation and daily transaction posting (ABTP-C29)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as scheduled job · risk high

## Introduction

Two scheduled runs for operations. The monthly interest run works from each account's transaction category balances and disclosure groups, updates the accounts and produces system transactions. The daily posting run posts the day's transactions to accounts and category balances and keeps every rejected transaction for investigation. A failed run must never leave partial output behind.

**User story:** As an operations team, I want the monthly interest run and the daily posting run to process the account, balance and transaction files and keep rejected transactions, so that balances and interest are brought up to date and failures can be investigated.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C29-N-01**: The system shall run a monthly interest calculation for a processing date (currently '2022071800'). It works from the transaction category balances, the card-to-account links and the disclosure groups, updates the accounts and produces the resulting system transactions. (restates ABTP-REQ-F-247, ABTP-REQ-F-249)
- **ABTP-C29-N-02**: The system shall post each day's transactions against the transaction history, card-to-account links, accounts and transaction category balances while those stay available to other users. (restates ABTP-REQ-F-250)
- **ABTP-C29-N-03**: The system shall keep the interest run's system transactions and the daily run's rejected transactions only when the run completes, and discard them when it fails. Rejected transactions are kept so that they can be investigated. (restates ABTP-REQ-F-248, ABTP-REQ-F-251)

## Requirements

### Requirement 1: ABTP-REQ-F-247 (design note)

**Business need (ABTP-C29-N-01):** The system shall run a monthly interest calculation for a processing date (currently '2022071800'). It works from the transaction category balances, the card-to-account links and the disclosure groups, updates the accounts and produces the resulting system transactions.

**As built today:** The system shall run the monthly interest calculation with processing date '2022071800', reading the transaction category balances, card cross-reference and disclosure groups, and opening the account master for update.

#### Acceptance criteria

1. The system shall run the monthly interest calculation with processing date '2022071800', reading the transaction category balances, card cross-reference and disclosure groups, and opening the account master for update. (rules ABTP-BR-287)
2. GIVEN Processing date (PARM): '2022071800' WHEN the monthly Interest Calculation run processes these inputs THEN Interest transactions written by the run carry IDs that start with 2022071800. (ABTP-C29-AC-01; ABTP-BR-287)

### Requirement 2: ABTP-REQ-F-248 (side effect)

**Business need (ABTP-C29-N-03):** The system shall keep the interest run's system transactions and the daily run's rejected transactions only when the run completes, and discard them when it fails. Rejected transactions are kept so that they can be investigated.

**As built today:** The system shall have the interest calculation run write a new generation of the system transaction file of fixed 350-byte records, kept and catalogued when the step ends normally and deleted when it fails.

#### Acceptance criteria

1. The system shall have the interest calculation run write a new generation of the system transaction file of fixed 350-byte records, kept and catalogued when the step ends normally and deleted when it fails. (rules ABTP-BR-288)
2. GIVEN Step outcome: normal end WHEN the Interest Calculation run processes these inputs THEN A new SYSTRAN generation (+1) is catalogued holding the interest transactions. (ABTP-C29-AC-02; ABTP-BR-288)
3. GIVEN Step outcome: abend WHEN the Interest Calculation run processes these inputs THEN The new SYSTRAN generation is deleted. (ABTP-C29-AC-03; ABTP-BR-288)

### Requirement 3: ABTP-REQ-F-249 (historical artifact)

**Business need (ABTP-C29-N-01):** The system shall run a monthly interest calculation for a processing date (currently '2022071800'). It works from the transaction category balances, the card-to-account links and the disclosure groups, updates the accounts and produces the resulting system transactions.

**As built today:** The system shall allocate the card cross-reference alternate path to the interest calculation run although the interest program never opens it.

#### Acceptance criteria

1. The system shall allocate the card cross-reference alternate path to the interest calculation run although the interest program never opens it. (rules ABTP-BR-289)
2. GIVEN Alternate path XREFFIL1: AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX.PATH WHEN the Interest Calculation run processes these inputs THEN The path is allocated in shared mode but no record is read from it. (ABTP-C29-AC-04; ABTP-BR-289)

### Requirement 4: ABTP-REQ-F-250 (design note)

**Business need (ABTP-C29-N-02):** The system shall post each day's transactions against the transaction history, card-to-account links, accounts and transaction category balances while those stay available to other users.

**As built today:** The system shall run the daily transaction posting against the daily transaction file, with shared access to the transaction master, the card cross-reference, the account master and the transaction category balance file.

#### Acceptance criteria

1. The system shall run the daily transaction posting against the daily transaction file, with shared access to the transaction master, the card cross-reference, the account master and the transaction category balance file. (rules ABTP-BR-290)
2. GIVEN daily transaction file: AWS.M2.CARDDEMO.DALYTRAN.PS WHEN the Daily Transaction Posting Run processes these inputs THEN CBTRN02C posts the day's transactions using AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS, CARDXREF, ACCTDATA and TCATBALF, all opened shared. (ABTP-C29-AC-05; ABTP-BR-290)

### Requirement 5: ABTP-REQ-F-251 (side effect)

**Business need (ABTP-C29-N-03):** The system shall keep the interest run's system transactions and the daily run's rejected transactions only when the run completes, and discard them when it fails. Rejected transactions are kept so that they can be investigated.

**As built today:** The system shall write rejected daily transactions to a new generation of the daily reject file of fixed 430-byte records, kept and catalogued when the step ends normally and deleted if the step fails.

#### Acceptance criteria

1. The system shall write rejected daily transactions to a new generation of the daily reject file of fixed 430-byte records, kept and catalogued when the step ends normally and deleted if the step fails. (rules ABTP-BR-291)
2. GIVEN posting step outcome: ends normally WHEN the Daily Transaction Posting Run processes these inputs THEN A new DALYREJS generation (+1) of 430-byte records is catalogued. (ABTP-C29-AC-06; ABTP-BR-291)
3. GIVEN posting step outcome: abends WHEN the Daily Transaction Posting Run processes these inputs THEN The new DALYREJS generation is deleted. (ABTP-C29-AC-07; ABTP-BR-291)
