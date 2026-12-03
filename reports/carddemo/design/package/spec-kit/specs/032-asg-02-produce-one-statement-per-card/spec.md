# Feature specification: Produce one statement per card

**Feature:** ASG-C02 · Account Statement Generation · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ASG-C02)

As a cardholder, I want a monthly statement produced for my card in plain-text and HTML form, so that I can see my account details and transactions.

A scheduled run produces one monthly statement for every card on file, in plain-text and HTML form, for cardholders. Each statement uses the card's own customer, account and transactions. It must never skip a card or mix up whose details appear on a statement, and must never leave a partial set of statements behind when the run fails.

**Acceptance scenarios:**

1. **Given** return code of the sort, load and clean-up steps: 0, **when** the Card Statement Production processes these inputs, **then** Statements are produced from the transaction, cross-reference, account and customer files. (ASG-C02-AC-01)
2. **Given** return code of the load step (STEP020): 12, **when** the Card Statement Production processes these inputs, **then** The statement step is skipped and no statements are produced. (ASG-C02-AC-02)
3. **Given** statement step outcome: ends normally, **when** the Card Statement Production processes these inputs, **then** Both AWS.M2.CARDDEMO.STATEMNT.PS and AWS.M2.CARDDEMO.STATEMNT.HTML are cataloged. (ASG-C02-AC-03)
4. **Given** statement step outcome: abends, **when** the Card Statement Production processes these inputs, **then** Both new statement files are deleted. (ASG-C02-AC-04)
5. **Given** Cross-reference records: 3 cards, **when** the Statement Batch processes these inputs, **then** Three statements are written, then the batch closes its files and ends (ASG-C02-AC-05)
6. **Given** Cross-reference read status: '10', **when** the Statement Batch processes these inputs, **then** No further statement is produced and the batch ends normally (ASG-C02-AC-06)
7. **Given** cross-reference records: 5, **when** the statement batch processes these inputs, **then** 5 statements are written to both the plain-text and HTML statement files, then all files are closed (ASG-C02-AC-07)
8. **Given** Card: 4111111111111111; Customer number: 000000123; Account number: 00000000456, **when** the Statement Batch processes these inputs, **then** Customer 000000123 and account 00000000456 are read and their details appear on the statement for that card (ASG-C02-AC-08)
9. **Given** Previous card's total: 500.00; Current card's transactions: none, **when** the Statement Batch processes these inputs, **then** The current card's statement shows a total of .00, not 500.00 (ASG-C02-AC-09)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ASG-C02-N-01**: The system shall produce one statement for every card on file in each statement run, using that card's transactions, account and customer details, and only after transaction preparation has succeeded. (restates ASG-REQ-F-007, ASG-REQ-F-009)
- **ASG-C02-N-02**: The system shall issue each run's statements both as a plain-text document with 80-character lines and as an HTML document, keeping both when the run completes and discarding both when it fails. (restates ASG-REQ-F-008)
- **ASG-C02-N-03**: The system shall end the statement run normally once the last card has had its statement, and complete both statement documents. (restates ASG-REQ-F-010)
- **ASG-C02-N-04**: The system shall show on each statement the customer and the account that belong to the card the statement is for. (restates ASG-REQ-F-011)
- **ASG-C02-N-05**: The system shall start each card's statement total at zero, so that the total covers only that card's transactions. (restates ASG-REQ-F-012)

## Requirements

### Functional requirements

- **ASG-REQ-F-007** (business rule): The system shall produce one statement for every card on file in each statement run, using that card's transactions, account and customer details, and only after transaction preparation has succeeded. *As built today:* When every earlier step of the statement job ended with return code 0, the system shall run the statement program (CBSTM03A) against the by-card transaction file, card cross-reference, account master and customer master to produce the account statements. Rules: ASG-BR-007.
- **ASG-REQ-F-008** (design note): The system shall issue each run's statements both as a plain-text document with 80-character lines and as an HTML document, keeping both when the run completes and discarding both when it fails. *As built today:* The system shall write the statements twice, as a new plain-text statement file (AWS.M2.CARDDEMO.STATEMNT.PS, 80-character lines) and a new HTML statement file (AWS.M2.CARDDEMO.STATEMNT.HTML, 100-character lines), keeping both when the step ends normally and deleting both when it fails. Rules: ASG-BR-008.
- **ASG-REQ-F-009** (business rule): The system shall produce one statement for every card on file in each statement run, using that card's transactions, account and customer details, and only after transaction preparation has succeeded. *As built today:* The system shall produce one statement for every card cross-reference record, reading the records one after another until the cross-reference file reports end of file (status '10'). Rules: ASG-BR-009, ASG-BR-010.
- **ASG-REQ-F-010** (business rule): The system shall end the statement run normally once the last card has had its statement, and complete both statement documents. *As built today:* When the cross-reference file ends, the system shall close the transaction, cross-reference, customer and account files and the plain-text and HTML statement files. Rules: ASG-BR-009, ASG-BR-010.
- **ASG-REQ-F-011** (business rule): The system shall show on each statement the customer and the account that belong to the card the statement is for. *As built today:* When a cross-reference record has been read, the system shall look up the customer by the customer number on that record and then the account by the account number on that record, before writing the statement header. Rules: ASG-BR-011.
- **ASG-REQ-F-012** (business rule): The system shall start each card's statement total at zero, so that the total covers only that card's transactions. *As built today:* When the statement header for a card has been written, the system shall start the card's transaction total at zero and then list that card's transactions and the total. Rules: ASG-BR-012.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ASG-BR-007 | Produce text and HTML card statements | business rule | WHEN every earlier step of the statement job ended with return code 0, THE Card Statement Production SHALL run the statement program (CBSTM03A) against the by-card transaction file, card cross-reference, account master and customer master to produce the account statements. | medium | app/jcl/CREASTMT.JCL:79-96, app/cbl/CBSTM03A.CBL:39-47, app/cbl/CBSTM03B.CBL:31-78 |
| ASG-BR-008 | Produce text and HTML card statements | design note | THE Card Statement Production SHALL write the statements twice, as a new plain-text statement file (AWS.M2.CARDDEMO.STATEMNT.PS, 80-character lines) and a new HTML statement file (AWS.M2.CARDDEMO.STATEMNT.HTML, 100-character lines), keeping both when the step ends normally and deleting both when it fails. | medium | app/jcl/CREASTMT.JCL:79-96, app/cbl/CBSTM03A.CBL:39-47, app/cbl/CBSTM03B.CBL:31-78 |
| ASG-BR-009 | Produce one statement per card cross-reference | business rule | THE Statement Batch SHALL produce one statement for every card cross-reference record, reading the records one after another until the cross-reference file reports end of file (status '10'), and then close all files. | high | app/cbl/CBSTM03A.CBL:316-342, app/cbl/CBSTM03A.CBL:345-366, app/cbl/CBSTM03A.CBL:368-414, app/cbl/CBSTM03A.CBL:921-923 |
| ASG-BR-010 | Statement batch processing phases | business rule | WHEN all files are open, THE statement batch SHALL produce one statement for each card cross-reference record until the cross-reference file ends, then close the transaction, cross-reference, customer and account files and the plain-text and HTML statement files. | high | app/cbl/CBSTM03A.CBL:293-342, app/cbl/CBSTM03A.CBL:730-761, app/cbl/CBSTM03A.CBL:765-816, app/cbl/CBSTM03A.CBL:818-853 |
| ASG-BR-011 | Retrieve customer for the card | business rule | WHEN a cross-reference record has been read, THE Statement Batch SHALL look up the customer by the customer number on that record and then the account by the account number on that record, before writing the statement header. | high | app/cbl/CBSTM03A.CBL:316-342, app/cbl/CBSTM03A.CBL:345-366, app/cbl/CBSTM03A.CBL:368-414, app/cbl/CBSTM03A.CBL:921-923 |
| ASG-BR-012 | Produce one statement per card cross-reference | business rule | WHEN the statement header for a card has been written, THE Statement Batch SHALL start the card's transaction total at zero and then list that card's transactions and the total. | high | app/cbl/CBSTM03A.CBL:316-342, app/cbl/CBSTM03A.CBL:345-366, app/cbl/CBSTM03A.CBL:368-414, app/cbl/CBSTM03A.CBL:921-923 |

### Key entities

- COSTM01 (working storage)
- CUSTREC (working storage)
- CVACT01Y (working storage)
- CVACT03Y (working storage)

### Needs clarification

- SME-032: The text statement ends with a 'Total EXP:' line, a dash separator and an end-of-statement banner. Should the HTML statement have the same total and closing section? (Card statements business owner) On ASG-BR-008, ASG-BR-011, ASG-BR-012.
- SME-033: The text statement and the HTML statement show transaction amounts in different formats: a '$' and a leading sign in the text file, and two decimals with a trailing sign in the HTML file. Should the new statements keep this difference? (Card statements business owner) On ASG-BR-008, ASG-BR-011, ASG-BR-012.
- SME-034: How many cards, and how many transactions per card, must statement generation handle? Today the limits are 51 cards and 10 transactions per card. What should happen when the limits are exceeded? Are the transaction and cross-reference files always sorted by card number before this step? (Batch operations lead) On ASG-BR-008, ASG-BR-011, ASG-BR-012.
- SME-035: What should the statement show for a card in the cross-reference file that has no transactions? (Card statements business owner) On ASG-BR-008, ASG-BR-011, ASG-BR-012.
- DEF-074: Is this intended? Transactions are held in a fixed in-memory table of 51 cards with 10 transactions each, and loading never checks those limits, so a larger transaction file overruns the table and corrupts or loses statement data. (Subject-matter expert) On ASG-BR-010.

### Decision table gaps

None.
