# Prepare card transactions for statements (ASG-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of ASG-C04 List card transactions and statement total.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

Account Statement Generation · Account Statement Generation · runs as scheduled job · risk high

## Introduction

Before statements are produced, this step sorts all card transactions by card number and then by transaction ID, and collects each card's transactions with a count per card. It serves the statement run, not a person, and is built as part of listing transactions on the statement. It must never lose a transaction, attach one to the wrong card, or let statements be built from a partial or failed preparation.

**User story:** As a statement operations team, I want the transaction master re-sequenced and loaded by card number before statements are produced, so that each card's statement can list that card's transactions in order.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ASG-C01-N-01**: The system shall make sure each card's statement lists only that card's transactions, in transaction ID order. (restates ASG-REQ-F-001, ASG-REQ-F-002, ASG-REQ-F-004)
- **ASG-C01-N-02**: The system shall gather every transaction, with a count of transactions per card, before any statement is produced, and treat the last transaction as the end of the set. (restates ASG-REQ-F-003, ASG-REQ-F-005, ASG-REQ-F-006)
- **ASG-C01-N-03**: The system shall prepare statements only from a complete, successfully prepared set of transactions, and shall discard a preparation that fails. (restates ASG-REQ-F-001, ASG-REQ-F-002)

## Requirements

### Requirement 1: ASG-REQ-F-001 (design note)

**Business need (ASG-C01-N-01, ASG-C01-N-03):** The system shall make sure each card's statement lists only that card's transactions, in transaction ID order. The system shall prepare statements only from a complete, successfully prepared set of transactions, and shall discard a preparation that fails.

**As built today:** The system shall sort the transaction master (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS) by card number and then transaction ID, both ascending, and write each transaction with its card number moved to the front into a new 350-byte work file (AWS.M2.CARDDEMO.TRXFL.SEQ), kept on success and deleted on failure.

#### Acceptance criteria

1. The system shall sort the transaction master (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS) by card number and then transaction ID, both ascending, and write each transaction with its card number moved to the front into a new 350-byte work file (AWS.M2.CARDDEMO.TRXFL.SEQ), kept on success and deleted on failure. (rules ASG-BR-001)
2. GIVEN transaction 0000000000000002 card: 4111111111111111; transaction 0000000000000001 card: 4222222222222222 WHEN the Card Statement Production processes these inputs THEN The work file lists transaction 0000000000000002 (card 4111111111111111) before transaction 0000000000000001 (card 4222222222222222), each record starting with its card number. (ASG-C01-AC-01; ASG-BR-001)
3. GIVEN two transactions on card: 4111111111111111; transaction IDs: 0000000000000009 and 0000000000000003 WHEN the Card Statement Production processes these inputs THEN Transaction 0000000000000003 is written before 0000000000000009. (ASG-C01-AC-02; ASG-BR-001)

### Requirement 2: ASG-REQ-F-002 (design note)

**Business need (ASG-C01-N-01, ASG-C01-N-03):** The system shall make sure each card's statement lists only that card's transactions, in transaction ID order. The system shall prepare statements only from a complete, successfully prepared set of transactions, and shall discard a preparation that fails.

**As built today:** When every earlier step of the statement job ended with return code 0, the system shall copy every record of the sorted by-card work file (AWS.M2.CARDDEMO.TRXFL.SEQ) into the keyed by-card transaction file (AWS.M2.CARDDEMO.TRXFL.VSAM.KSDS), keyed by card number followed by transaction ID.

#### Acceptance criteria

1. When every earlier step of the statement job ended with return code 0, the system shall copy every record of the sorted by-card work file (AWS.M2.CARDDEMO.TRXFL.SEQ) into the keyed by-card transaction file (AWS.M2.CARDDEMO.TRXFL.VSAM.KSDS), keyed by card number followed by transaction ID. (rules ASG-BR-002)
2. GIVEN return code of the define and sort steps: 0; records in AWS.M2.CARDDEMO.TRXFL.SEQ: 1,200 WHEN the Card Statement Production processes these inputs THEN All 1,200 records are loaded into the keyed by-card file. (ASG-C01-AC-03; ASG-BR-002)
3. GIVEN return code of the sort step (STEP010): 16 WHEN the Card Statement Production processes these inputs THEN The load is skipped. (ASG-C01-AC-04; ASG-BR-002)

### Requirement 3: ASG-REQ-F-003 (design note)

**Business need (ASG-C01-N-02):** The system shall gather every transaction, with a count of transactions per card, before any statement is produced, and treat the last transaction as the end of the set.

**As built today:** The system shall, before producing any statement, open the transaction file, read its first record and load every transaction into memory grouped by card number, keeping a count of transactions per card, until the transaction file reaches end of file.

#### Acceptance criteria

1. The system shall, before producing any statement, open the transaction file, read its first record and load every transaction into memory grouped by card number, keeping a count of transactions per card, until the transaction file reaches end of file. (rules ASG-BR-003, ASG-BR-004)
2. GIVEN transaction file: 3 records for card 4000000000000001 followed by 2 for card 4000000000000002 WHEN the statement batch processes these inputs THEN Two card groups are held in memory, with counts 3 and 2 (ASG-C01-AC-05; ASG-BR-003)
3. GIVEN Transactions: 2 for card A, then 3 for card B WHEN the Statement Batch processes these inputs THEN The table holds card A with count 2 and card B with count 3 (ASG-C01-AC-06; ASG-BR-004)

### Requirement 4: ASG-REQ-F-004 (design note)

**Business need (ASG-C01-N-01):** The system shall make sure each card's statement lists only that card's transactions, in transaction ID order.

**As built today:** The system shall put consecutive transactions with the same card number into that card's group and start a new group when the card number changes, relying on the transactions being supplied sorted by card number, then transaction ID.

#### Acceptance criteria

1. The system shall put consecutive transactions with the same card number into that card's group and start a new group when the card number changes, relying on the transactions being supplied sorted by card number, then transaction ID. (rules ASG-BR-004)
2. GIVEN Transactions: 2 for card A, then 3 for card B WHEN the Statement Batch processes these inputs THEN The table holds card A with count 2 and card B with count 3 (ASG-C01-AC-06; ASG-BR-004)

### Requirement 5: ASG-REQ-F-005 (design note)

**Business need (ASG-C01-N-02):** The system shall gather every transaction, with a count of transactions per card, before any statement is produced, and treat the last transaction as the end of the set.

**As built today:** When the next transaction is asked for after the last transaction has been read, the system shall return result code '10' (end of file) and treat it as the end of the transaction stream.

#### Acceptance criteria

1. When the next transaction is asked for after the last transaction has been read, the system shall return result code '10' (end of file) and treat it as the end of the transaction stream. (rules ASG-BR-005)
2. GIVEN file: 'TRNXFILE'; operation: 'R'; transactions left: 0 WHEN the statement file routine processes these inputs THEN Result code '10'; the statement program stops loading transactions. (ASG-C01-AC-07; ASG-BR-005)
3. GIVEN file: 'TRNXFILE'; operation: 'R'; transactions left: 3 WHEN the statement file routine processes these inputs THEN The next transaction is returned with result code '00'. (ASG-C01-AC-08; ASG-BR-005)

### Requirement 6: ASG-REQ-F-006 (design note)

**Business need (ASG-C01-N-02):** The system shall gather every transaction, with a count of transactions per card, before any statement is produced, and treat the last transaction as the end of the set.

**As built today:** When the end of the transaction file is reached during loading, the system shall record the last card's transaction count and go on to open the card cross-reference file, then the customer file, then the account file.

#### Acceptance criteria

1. When the end of the transaction file is reached during loading, the system shall record the last card's transaction count and go on to open the card cross-reference file, then the customer file, then the account file. (rules ASG-BR-006)
2. GIVEN last transaction loaded: 4th transaction of card 4000000000000002; next read: end of file (return code '10') WHEN the statement batch processes these inputs THEN Card 4000000000000002 is recorded with 4 transactions and the cross-reference, customer and account files are opened in that order (ASG-C01-AC-09; ASG-BR-006)

## Screens and components

No screens: it runs as scheduled job.

## Data models

- COSTM01 (working storage of CBSTM03A): see data-contracts.md.
- CUSTREC (working storage of CBSTM03A): see data-contracts.md.
- CVACT01Y (working storage of CBSTM03A): see data-contracts.md.
- CVACT03Y (working storage of CBSTM03A): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ASG-BR-001 | Re-sequence transactions by card number | design note | THE Card Statement Production SHALL sort the transaction master (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS) by card number and then transaction ID, both ascending, and write each transaction with its card number moved to the front into a new 350-byte work file (AWS.M2.CARDDEMO.TRXFL.SEQ), kept on success and deleted on failure. | medium | app/jcl/CREASTMT.JCL:44-55, app/cpy/CVTRA05Y.cpy:4-18, app/cpy/COSTM01.CPY:22-36 |
| ASG-BR-002 | Load the keyed by-card transaction file | design note | WHEN every earlier step of the statement job ended with return code 0, THE Card Statement Production SHALL copy every record of the sorted by-card work file (AWS.M2.CARDDEMO.TRXFL.SEQ) into the keyed by-card transaction file (AWS.M2.CARDDEMO.TRXFL.VSAM.KSDS), which is keyed by card number followed by transaction ID. | medium | app/jcl/CREASTMT.JCL:22-39, app/jcl/CREASTMT.JCL:56-61 |
| ASG-BR-003 | Statement batch processing phases | design note | THE statement batch SHALL first open the transaction file, read its first record and then load every transaction into memory grouped by card number, keeping a count of transactions per card, until the transaction file reaches end of file. | high | app/cbl/CBSTM03A.CBL:293-342, app/cbl/CBSTM03A.CBL:730-761, app/cbl/CBSTM03A.CBL:765-816, app/cbl/CBSTM03A.CBL:818-853 |
| ASG-BR-004 | Group loaded transactions by card | design note | THE Statement Batch SHALL, before producing any statement, load all transactions (supplied sorted by card number, then transaction ID) into an in-memory table grouped by card, keeping each card's transaction count; consecutive transactions with the same card number go to that card's group, and a change of card number starts a new group. | high | app/cbl/CBSTM03A.CBL:818-853, app/cbl/CBSTM03A.CBL:416-456, app/cbl/CBSTM03A.CBL:675-723, app/cbl/CBSTM03A.CBL:225-233 |
| ASG-BR-005 | Every file operation returns the two-character file status as its result code | design note | WHEN the statement program asks for the next transaction (operation 'R' on TRNXFILE) after the last transaction has been read, THE statement file routine SHALL return result code '10' (end of file), which the statement program takes as the end of the transaction stream. | medium | app/cbl/CBSTM03B.CBL:133-155, app/cbl/CBSTM03B.CBL:151-152, app/cbl/CBSTM03A.CBL:734-760 |
| ASG-BR-006 | Finalize transaction loading | design note | WHEN the end of the transaction file is reached during loading, THE statement batch SHALL record the last card's transaction count and go on to open the card cross-reference file, then the customer file, then the account file. | high | app/cbl/CBSTM03A.CBL:293-342, app/cbl/CBSTM03A.CBL:730-761, app/cbl/CBSTM03A.CBL:765-816, app/cbl/CBSTM03A.CBL:818-853 |

### Worked examples

- ASG-BR-001: transaction 0000000000000002 card = 4111111111111111; transaction 0000000000000001 card = 4222222222222222 → The work file lists transaction 0000000000000002 (card 4111111111111111) before transaction 0000000000000001 (card 4222222222222222), each record starting with its card number.
- ASG-BR-001: two transactions on card = 4111111111111111; transaction IDs = 0000000000000009 and 0000000000000003 → Transaction 0000000000000003 is written before 0000000000000009.
- ASG-BR-002: return code of the define and sort steps = 0; records in AWS.M2.CARDDEMO.TRXFL.SEQ = 1,200 → All 1,200 records are loaded into the keyed by-card file.
- ASG-BR-002: return code of the sort step (STEP010) = 16 → The load is skipped.
- ASG-BR-003: transaction file = 3 records for card 4000000000000001 followed by 2 for card 4000000000000002 → Two card groups are held in memory, with counts 3 and 2
- ASG-BR-004: Transactions = 2 for card A, then 3 for card B → The table holds card A with count 2 and card B with count 3
- ASG-BR-005: file = 'TRNXFILE'; operation = 'R'; transactions left = 0 → Result code '10'; the statement program stops loading transactions.
- ASG-BR-005: file = 'TRNXFILE'; operation = 'R'; transactions left = 3 → The next transaction is returned with result code '00'.
- ASG-BR-006: last transaction loaded = 4th transaction of card 4000000000000002; next read = end of file (return code '10') → Card 4000000000000002 is recorded with 4 transactions and the cross-reference, customer and account files are opened in that order

## Decision tables

None.

## Design notes

- ASG-BR-001: Read the transactions ordered by card number and then transaction ID, both ascending. A database query with ORDER BY card_number, transaction_id is enough; no separate work file is needed. If the run fails, no partial result may be kept.
- ASG-BR-002: Transactions must be reachable by card number plus transaction ID, for example through an index on (card_number, transaction_id). This step runs only when the earlier preparation steps succeeded, so the scheduled job should stop if any step fails.
- ASG-BR-003: Collect all transactions for the run before producing statements, grouped by card with a count per card. A query that groups by card, or a single ordered pass, does the job. Loading everything into memory up front is not required as long as the statement output is the same.
- ASG-BR-004: Grouping depends on the input being ordered by card number and then transaction ID. If the new design groups by key rather than by consecutive runs, it must still keep the transactions within each card in transaction ID order.
- ASG-BR-005: Running out of transactions is the normal end of the stream, not an error. Use an ordinary end-of-results condition, such as an exhausted cursor or iterator, rather than a status code.
- ASG-BR-006: When the transactions run out, finish the last card's count before starting statement production. Card, customer and account data then become available for the per-card statements.

## Open questions

- SME-032: The text statement ends with a 'Total EXP:' line, a dash separator and an end-of-statement banner. Should the HTML statement have the same total and closing section? (Card statements business owner) On ASG-BR-002, ASG-BR-001, ASG-BR-004, ASG-BR-006.
- SME-033: The text statement and the HTML statement show transaction amounts in different formats: a '$' and a leading sign in the text file, and two decimals with a trailing sign in the HTML file. Should the new statements keep this difference? (Card statements business owner) On ASG-BR-002, ASG-BR-001, ASG-BR-004, ASG-BR-006.
- SME-034: How many cards, and how many transactions per card, must statement generation handle? Today the limits are 51 cards and 10 transactions per card. What should happen when the limits are exceeded? Are the transaction and cross-reference files always sorted by card number before this step? (Batch operations lead) On ASG-BR-002, ASG-BR-001, ASG-BR-004, ASG-BR-006.
- SME-035: What should the statement show for a card in the cross-reference file that has no transactions? (Card statements business owner) On ASG-BR-002, ASG-BR-001, ASG-BR-004, ASG-BR-006.
- DEF-004: Is this intended? The transaction table has room for only 51 cards and 10 transactions per card, and neither limit is checked while loading. More cards, or more than 10 transactions for one card, write past the table and corrupt or lose statement data. (Subject-matter expert) On ASG-BR-004.
- DEF-074: Is this intended? Transactions are held in a fixed in-memory table of 51 cards with 10 transactions each, and loading never checks those limits, so a larger transaction file overruns the table and corrupts or loses statement data. (Subject-matter expert) On ASG-BR-006.
- DEF-124: Is this intended? The reformatting copies only 50 bytes from position 279, but the original and processed timestamps together take 52 bytes, so the last 2 characters of the processed timestamp are dropped in the by-card file. (Subject-matter expert) On ASG-BR-001.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (9 in all).
