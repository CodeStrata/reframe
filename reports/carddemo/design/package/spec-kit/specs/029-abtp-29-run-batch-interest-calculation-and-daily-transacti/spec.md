# Feature specification: Run batch interest calculation and daily transaction posting

**Feature:** ABTP-C29 · Account Balance and Transaction Processing · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ABTP-C29)

As an operations team, I want the monthly interest run and the daily posting run to process the account, balance and transaction files and keep rejected transactions, so that balances and interest are brought up to date and failures can be investigated.

Two scheduled runs for operations. The monthly interest run works from each account's transaction category balances and disclosure groups, updates the accounts and produces system transactions. The daily posting run posts the day's transactions to accounts and category balances and keeps every rejected transaction for investigation. A failed run must never leave partial output behind.

**Acceptance scenarios:**

1. **Given** Processing date (PARM): '2022071800', **when** the monthly Interest Calculation run processes these inputs, **then** Interest transactions written by the run carry IDs that start with 2022071800. (ABTP-C29-AC-01)
2. **Given** Step outcome: normal end, **when** the Interest Calculation run processes these inputs, **then** A new SYSTRAN generation (+1) is catalogued holding the interest transactions. (ABTP-C29-AC-02)
3. **Given** Step outcome: abend, **when** the Interest Calculation run processes these inputs, **then** The new SYSTRAN generation is deleted. (ABTP-C29-AC-03)
4. **Given** Alternate path XREFFIL1: AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX.PATH, **when** the Interest Calculation run processes these inputs, **then** The path is allocated in shared mode but no record is read from it. (ABTP-C29-AC-04)
5. **Given** daily transaction file: AWS.M2.CARDDEMO.DALYTRAN.PS, **when** the Daily Transaction Posting Run processes these inputs, **then** CBTRN02C posts the day's transactions using AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS, CARDXREF, ACCTDATA and TCATBALF, all opened shared. (ABTP-C29-AC-05)
6. **Given** posting step outcome: ends normally, **when** the Daily Transaction Posting Run processes these inputs, **then** A new DALYREJS generation (+1) of 430-byte records is catalogued. (ABTP-C29-AC-06)
7. **Given** posting step outcome: abends, **when** the Daily Transaction Posting Run processes these inputs, **then** The new DALYREJS generation is deleted. (ABTP-C29-AC-07)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C29-N-01**: The system shall run a monthly interest calculation for a processing date (currently '2022071800'). It works from the transaction category balances, the card-to-account links and the disclosure groups, updates the accounts and produces the resulting system transactions. (restates ABTP-REQ-F-247, ABTP-REQ-F-249)
- **ABTP-C29-N-02**: The system shall post each day's transactions against the transaction history, card-to-account links, accounts and transaction category balances while those stay available to other users. (restates ABTP-REQ-F-250)
- **ABTP-C29-N-03**: The system shall keep the interest run's system transactions and the daily run's rejected transactions only when the run completes, and discard them when it fails. Rejected transactions are kept so that they can be investigated. (restates ABTP-REQ-F-248, ABTP-REQ-F-251)

## Requirements

### Functional requirements

- **ABTP-REQ-F-247** (design note): The system shall run a monthly interest calculation for a processing date (currently '2022071800'). It works from the transaction category balances, the card-to-account links and the disclosure groups, updates the accounts and produces the resulting system transactions. *As built today:* The system shall run the monthly interest calculation with processing date '2022071800', reading the transaction category balances, card cross-reference and disclosure groups, and opening the account master for update. Rules: ABTP-BR-287.
- **ABTP-REQ-F-248** (side effect): The system shall keep the interest run's system transactions and the daily run's rejected transactions only when the run completes, and discard them when it fails. Rejected transactions are kept so that they can be investigated. *As built today:* The system shall have the interest calculation run write a new generation of the system transaction file of fixed 350-byte records, kept and catalogued when the step ends normally and deleted when it fails. Rules: ABTP-BR-288.
- **ABTP-REQ-F-249** (historical artifact): The system shall run a monthly interest calculation for a processing date (currently '2022071800'). It works from the transaction category balances, the card-to-account links and the disclosure groups, updates the accounts and produces the resulting system transactions. *As built today:* The system shall allocate the card cross-reference alternate path to the interest calculation run although the interest program never opens it. Rules: ABTP-BR-289.
- **ABTP-REQ-F-250** (design note): The system shall post each day's transactions against the transaction history, card-to-account links, accounts and transaction category balances while those stay available to other users. *As built today:* The system shall run the daily transaction posting against the daily transaction file, with shared access to the transaction master, the card cross-reference, the account master and the transaction category balance file. Rules: ABTP-BR-290.
- **ABTP-REQ-F-251** (side effect): The system shall keep the interest run's system transactions and the daily run's rejected transactions only when the run completes, and discard them when it fails. Rejected transactions are kept so that they can be investigated. *As built today:* The system shall write rejected daily transactions to a new generation of the daily reject file of fixed 430-byte records, kept and catalogued when the step ends normally and deleted if the step fails. Rules: ABTP-BR-291.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-287 | Generate system transactions from category balances | design note | THE monthly Interest Calculation run SHALL run the interest program (CBACT04C) with processing date '2022071800', reading the transaction category balances, card cross-reference and disclosure groups, and opening the account master for update. | medium | app/jcl/INTCALC.jcl:22-41, app/cbl/CBACT04C.cbl:28-53, app/cbl/CBACT04C.cbl:236-309, app/cbl/CBACT04C.cbl:350-356 |
| ABTP-BR-288 | Generate system transactions from category balances | side effect | THE Interest Calculation run SHALL write a new generation of the system transaction file (AWS.M2.CARDDEMO.SYSTRAN) of fixed 350-byte records, kept and catalogued when the step ends normally and deleted when it fails. | medium | app/jcl/INTCALC.jcl:22-41, app/cbl/CBACT04C.cbl:28-53, app/cbl/CBACT04C.cbl:236-309, app/cbl/CBACT04C.cbl:350-356 |
| ABTP-BR-289 | Generate system transactions from category balances | historical artifact | THE Interest Calculation run SHALL allocate the card cross-reference alternate path (XREFFIL1) although the interest program never opens it. | medium | app/jcl/INTCALC.jcl:22-41, app/cbl/CBACT04C.cbl:28-53, app/cbl/CBACT04C.cbl:236-309, app/cbl/CBACT04C.cbl:350-356 |
| ABTP-BR-290 | Run daily transaction posting with reject capture | design note | THE Daily Transaction Posting Run SHALL run the posting program (CBTRN02C) against the daily transaction file, with shared access to the transaction master, the card cross-reference, the account master and the transaction category balance file. | medium | app/jcl/POSTTRAN.jcl:19-42 |
| ABTP-BR-291 | Run daily transaction posting with reject capture | side effect | THE Daily Transaction Posting Run SHALL write rejected transactions to a new generation of the daily reject file (AWS.M2.CARDDEMO.DALYREJS) of fixed 430-byte records, kept and catalogued when the step ends normally and deleted if the step fails. | medium | app/jcl/POSTTRAN.jcl:19-42 |

### Key entities

None found in the source.

### Needs clarification

- SME-010: The interest calculation run has its processing date fixed at '2022071800'. In the new system, should the processing date come from the business calendar or be supplied by the operator for each run? (Batch operations) On ABTP-BR-289.
- SME-011: What format and length rules apply to the generated interest transaction ID, including its run-date part and its running sequence suffix? (Data architecture team) On ABTP-BR-289.
- SME-012: If the interest run fails partway, accounts already updated keep their posted interest, but the interest transactions written for them are discarded. Should the account updates and the interest transactions be committed together, and how should a failed run be restarted without posting interest twice? (Batch operations) On ABTP-BR-289.
- SME-013: The run is documented as computing interest and fees, but only interest is calculated. Should this monthly run charge fees (late, over-limit, annual and so on)? If so, what are the fee rules and amounts? Or are fees deliberately out of scope for the new system? (Product owner / credit policy owner) On ABTP-BR-289.
- SME-042: During daily posting, if the account cannot be found when its balance is being updated (reject reason 109), what should happen to the transaction? Should it be rejected, counted, or still written to the transaction master? Note that the category balance has already been updated by then. (Business analyst, account posting) On ABTP-BR-291.
- SME-043: For each transaction, daily posting updates the category balance and the account and writes the posted transaction. Should these three updates succeed or fail together, and how should a restart after a failure avoid posting a transaction twice? (Batch architecture team) On ABTP-BR-291.
- SME-044: Reject reasons 101 and 109 each appear with two different descriptions, for example 'ACCOUNT RECORD (ACCOUNT-FILE) NOT FOUND' and 'ACCOUNT RECORD NOT FOUND'. Which exact text must appear on the reject record? (Business analyst, transaction rejection) On ABTP-BR-291.
- SME-045: The job documentation says daily posting loads the daily transaction file, creates category balances and updates the transaction master. Does that fully match the posting behaviour described in the rules? (Application SME) On ABTP-BR-291.
- DEF-113: Is this intended? The processing date is fixed at '2022071800' in the job, so every monthly run stamps its interest transactions with the same date prefix in their IDs unless the job is edited. (Subject-matter expert) On ABTP-BR-289.

### Decision table gaps

None.
