# Requirements: Produce one statement per card (ASG-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Statement Generation · runs as scheduled job · risk high

## Introduction

A scheduled run produces one monthly statement for every card on file, in plain-text and HTML form, for cardholders. Each statement uses the card's own customer, account and transactions. It must never skip a card or mix up whose details appear on a statement, and must never leave a partial set of statements behind when the run fails.

**User story:** As a cardholder, I want a monthly statement produced for my card in plain-text and HTML form, so that I can see my account details and transactions.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ASG-C02-N-01**: The system shall produce one statement for every card on file in each statement run, using that card's transactions, account and customer details, and only after transaction preparation has succeeded. (restates ASG-REQ-F-007, ASG-REQ-F-009)
- **ASG-C02-N-02**: The system shall issue each run's statements both as a plain-text document with 80-character lines and as an HTML document, keeping both when the run completes and discarding both when it fails. (restates ASG-REQ-F-008)
- **ASG-C02-N-03**: The system shall end the statement run normally once the last card has had its statement, and complete both statement documents. (restates ASG-REQ-F-010)
- **ASG-C02-N-04**: The system shall show on each statement the customer and the account that belong to the card the statement is for. (restates ASG-REQ-F-011)
- **ASG-C02-N-05**: The system shall start each card's statement total at zero, so that the total covers only that card's transactions. (restates ASG-REQ-F-012)

## Requirements

### Requirement 1: ASG-REQ-F-007 (business rule)

**Business need (ASG-C02-N-01):** The system shall produce one statement for every card on file in each statement run, using that card's transactions, account and customer details, and only after transaction preparation has succeeded.

**As built today:** When every earlier step of the statement job ended with return code 0, the system shall run the statement program (CBSTM03A) against the by-card transaction file, card cross-reference, account master and customer master to produce the account statements.

#### Acceptance criteria

1. When every earlier step of the statement job ended with return code 0, the system shall run the statement program (CBSTM03A) against the by-card transaction file, card cross-reference, account master and customer master to produce the account statements. (rules ASG-BR-007)
2. GIVEN return code of the sort, load and clean-up steps: 0 WHEN the Card Statement Production processes these inputs THEN Statements are produced from the transaction, cross-reference, account and customer files. (ASG-C02-AC-01; ASG-BR-007)
3. GIVEN return code of the load step (STEP020): 12 WHEN the Card Statement Production processes these inputs THEN The statement step is skipped and no statements are produced. (ASG-C02-AC-02; ASG-BR-007)

### Requirement 2: ASG-REQ-F-008 (design note)

**Business need (ASG-C02-N-02):** The system shall issue each run's statements both as a plain-text document with 80-character lines and as an HTML document, keeping both when the run completes and discarding both when it fails.

**As built today:** The system shall write the statements twice, as a new plain-text statement file (AWS.M2.CARDDEMO.STATEMNT.PS, 80-character lines) and a new HTML statement file (AWS.M2.CARDDEMO.STATEMNT.HTML, 100-character lines), keeping both when the step ends normally and deleting both when it fails.

#### Acceptance criteria

1. The system shall write the statements twice, as a new plain-text statement file (AWS.M2.CARDDEMO.STATEMNT.PS, 80-character lines) and a new HTML statement file (AWS.M2.CARDDEMO.STATEMNT.HTML, 100-character lines), keeping both when the step ends normally and deleting both when it fails. (rules ASG-BR-008)
2. GIVEN statement step outcome: ends normally WHEN the Card Statement Production processes these inputs THEN Both AWS.M2.CARDDEMO.STATEMNT.PS and AWS.M2.CARDDEMO.STATEMNT.HTML are cataloged. (ASG-C02-AC-03; ASG-BR-008)
3. GIVEN statement step outcome: abends WHEN the Card Statement Production processes these inputs THEN Both new statement files are deleted. (ASG-C02-AC-04; ASG-BR-008)

### Requirement 3: ASG-REQ-F-009 (business rule)

**Business need (ASG-C02-N-01):** The system shall produce one statement for every card on file in each statement run, using that card's transactions, account and customer details, and only after transaction preparation has succeeded.

**As built today:** The system shall produce one statement for every card cross-reference record, reading the records one after another until the cross-reference file reports end of file (status '10').

#### Acceptance criteria

1. The system shall produce one statement for every card cross-reference record, reading the records one after another until the cross-reference file reports end of file (status '10'). (rules ASG-BR-009, ASG-BR-010)
2. GIVEN Cross-reference records: 3 cards WHEN the Statement Batch processes these inputs THEN Three statements are written, then the batch closes its files and ends (ASG-C02-AC-05; ASG-BR-009)
3. GIVEN Cross-reference read status: '10' WHEN the Statement Batch processes these inputs THEN No further statement is produced and the batch ends normally (ASG-C02-AC-06; ASG-BR-009)
4. GIVEN cross-reference records: 5 WHEN the statement batch processes these inputs THEN 5 statements are written to both the plain-text and HTML statement files, then all files are closed (ASG-C02-AC-07; ASG-BR-010)

### Requirement 4: ASG-REQ-F-010 (business rule)

**Business need (ASG-C02-N-03):** The system shall end the statement run normally once the last card has had its statement, and complete both statement documents.

**As built today:** When the cross-reference file ends, the system shall close the transaction, cross-reference, customer and account files and the plain-text and HTML statement files.

#### Acceptance criteria

1. When the cross-reference file ends, the system shall close the transaction, cross-reference, customer and account files and the plain-text and HTML statement files. (rules ASG-BR-009, ASG-BR-010)
2. GIVEN Cross-reference records: 3 cards WHEN the Statement Batch processes these inputs THEN Three statements are written, then the batch closes its files and ends (ASG-C02-AC-05; ASG-BR-009)
3. GIVEN cross-reference records: 5 WHEN the statement batch processes these inputs THEN 5 statements are written to both the plain-text and HTML statement files, then all files are closed (ASG-C02-AC-07; ASG-BR-010)

### Requirement 5: ASG-REQ-F-011 (business rule)

**Business need (ASG-C02-N-04):** The system shall show on each statement the customer and the account that belong to the card the statement is for.

**As built today:** When a cross-reference record has been read, the system shall look up the customer by the customer number on that record and then the account by the account number on that record, before writing the statement header.

#### Acceptance criteria

1. When a cross-reference record has been read, the system shall look up the customer by the customer number on that record and then the account by the account number on that record, before writing the statement header. (rules ASG-BR-011)
2. GIVEN Card: 4111111111111111; Customer number: 000000123; Account number: 00000000456 WHEN the Statement Batch processes these inputs THEN Customer 000000123 and account 00000000456 are read and their details appear on the statement for that card (ASG-C02-AC-08; ASG-BR-011)

### Requirement 6: ASG-REQ-F-012 (business rule)

**Business need (ASG-C02-N-05):** The system shall start each card's statement total at zero, so that the total covers only that card's transactions.

**As built today:** When the statement header for a card has been written, the system shall start the card's transaction total at zero and then list that card's transactions and the total.

#### Acceptance criteria

1. When the statement header for a card has been written, the system shall start the card's transaction total at zero and then list that card's transactions and the total. (rules ASG-BR-012)
2. GIVEN Previous card's total: 500.00; Current card's transactions: none WHEN the Statement Batch processes these inputs THEN The current card's statement shows a total of .00, not 500.00 (ASG-C02-AC-09; ASG-BR-012)
