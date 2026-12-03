# Consolidate transactions into the transaction master (TIRC-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Transaction Inquiry Reporting and Consolidation · runs as scheduled job · risk medium

## Introduction

A scheduled job merges the latest backup of transactions with the newly system-generated transactions and loads the result into the transaction master, in transaction-ID order. Operations rely on it so that the master holds all current transactions. A failed merge must never leave a partial combined set behind, and it must never be loaded.

**User story:** As an operations user, I want the latest transaction backup and system-generated transactions merged in transaction-ID order and loaded into the transaction master, so that the master transaction file holds all current transactions.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TIRC-C02-N-01**: The system shall combine the latest backed-up transactions and the latest system-generated transactions into one set ordered by the 16-character transaction ID. (restates TIRC-REQ-F-015)
- **TIRC-C02-N-02**: The system shall keep the combined set only when the merge completes successfully and shall discard it when the merge fails. (restates TIRC-REQ-F-016, TIRC-REQ-F-017)
- **TIRC-C02-N-03**: The system shall load every combined transaction into the transaction master once the merge has completed, so the master holds all current transactions. (restates TIRC-REQ-F-018)

## Requirements

### Requirement 1: TIRC-REQ-F-015 (business rule)

**Business need (TIRC-C02-N-01):** The system shall combine the latest backed-up transactions and the latest system-generated transactions into one set ordered by the 16-character transaction ID.

**As built today:** The system shall merge the latest transaction backup ('AWS.M2.CARDDEMO.TRANSACT.BKUP') and the latest system-generated transactions ('AWS.M2.CARDDEMO.SYSTRAN') into a new generation of 'AWS.M2.CARDDEMO.TRANSACT.COMBINED', sorted in ascending order of the 16-character transaction ID.

#### Acceptance criteria

1. The system shall merge the latest transaction backup ('AWS.M2.CARDDEMO.TRANSACT.BKUP') and the latest system-generated transactions ('AWS.M2.CARDDEMO.SYSTRAN') into a new generation of 'AWS.M2.CARDDEMO.TRANSACT.COMBINED', sorted in ascending order of the 16-character transaction ID. (rules TIRC-BR-014)
2. GIVEN transaction backup: IDs 0000000000000005, 0000000000000001; system transactions: ID 0000000000000003 WHEN the transaction consolidation job (COMBTRAN, STEP05R) processes these inputs THEN The new combined generation holds 0000000000000001, 0000000000000003, 0000000000000005 in that order. (TIRC-C02-AC-01; TIRC-BR-014)

### Requirement 2: TIRC-REQ-F-016 (design note)

**Business need (TIRC-C02-N-02):** The system shall keep the combined set only when the merge completes successfully and shall discard it when the merge fails.

**As built today:** When the sort step ends normally, the system shall catalog the new combined transaction generation.

#### Acceptance criteria

1. When the sort step ends normally, the system shall catalog the new combined transaction generation. (rules TIRC-BR-015)
2. GIVEN the latest transaction backup and the latest system-generated transactions are available WHEN the merge step ends normally THEN the new generation of the combined transactions is cataloged and kept (TIRC-C02-AC-04; TIRC-BR-015)

### Requirement 3: TIRC-REQ-F-017 (design note)

**Business need (TIRC-C02-N-02):** The system shall keep the combined set only when the merge completes successfully and shall discard it when the merge fails.

**As built today:** If the sort step fails, then the system shall delete the new combined transaction generation.

#### Acceptance criteria

1. If the sort step fails, then the system shall delete the new combined transaction generation. (rules TIRC-BR-015)
2. GIVEN sort step outcome: abends WHEN the transaction consolidation job processes these inputs THEN The new generation of AWS.M2.CARDDEMO.TRANSACT.COMBINED is deleted, not cataloged. (TIRC-C02-AC-02; TIRC-BR-015)

### Requirement 4: TIRC-REQ-F-018 (design note)

**Business need (TIRC-C02-N-03):** The system shall load every combined transaction into the transaction master once the merge has completed, so the master holds all current transactions.

**As built today:** When the sort step has completed, the system shall copy every record of the new combined transaction generation ('AWS.M2.CARDDEMO.TRANSACT.COMBINED') into the keyed transaction master ('AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS').

#### Acceptance criteria

1. When the sort step has completed, the system shall copy every record of the new combined transaction generation ('AWS.M2.CARDDEMO.TRANSACT.COMBINED') into the keyed transaction master ('AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS'). (rules TIRC-BR-016)
2. GIVEN combined generation: 3 transactions WHEN the transaction consolidation job (COMBTRAN, STEP10) processes these inputs THEN The 3 transactions are written to AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS. (TIRC-C02-AC-03; TIRC-BR-016)

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TIRC-BR-014 | Combine and order transactions by transaction ID | business rule | THE transaction consolidation job (COMBTRAN, STEP05R) SHALL merge the latest transaction backup ('AWS.M2.CARDDEMO.TRANSACT.BKUP') and the latest system-generated transactions ('AWS.M2.CARDDEMO.SYSTRAN') into a new generation of 'AWS.M2.CARDDEMO.TRANSACT.COMBINED', sorted in ascending order of the 16-character transaction ID. | medium | app/jcl/COMBTRAN.jcl:20-37 |
| TIRC-BR-015 | Combine and order transactions by transaction ID | design note | WHEN the sort step ends normally, THE transaction consolidation job SHALL catalog the new combined generation, and WHEN the step fails it SHALL delete it. | medium | app/jcl/COMBTRAN.jcl:20-37 |
| TIRC-BR-016 | Load combined transactions into transaction master | design note | AFTER the sort step, THE transaction consolidation job (COMBTRAN, STEP10) SHALL copy every record of the new combined transaction generation ('AWS.M2.CARDDEMO.TRANSACT.COMBINED') into the keyed transaction master ('AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS'). | medium | app/jcl/COMBTRAN.jcl:38-49 |

### Worked examples

- TIRC-BR-014: transaction backup = IDs 0000000000000005, 0000000000000001; system transactions = ID 0000000000000003 → The new combined generation holds 0000000000000001, 0000000000000003, 0000000000000005 in that order.
- TIRC-BR-015: sort step outcome = abends → The new generation of AWS.M2.CARDDEMO.TRANSACT.COMBINED is deleted, not cataloged.
- TIRC-BR-016: combined generation = 3 transactions → The 3 transactions are written to AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS.

## Decision tables

None.

## Design notes

- TIRC-BR-015: Make the merge atomic. Write the combined set to a staging area, publish it as the new version only when the merge succeeds, and discard the staging output when it fails.
- TIRC-BR-016: After a successful merge, load (upsert) every combined record into the transaction master store, keyed by transaction ID.

## Open questions

- SME-121: When the combined transactions file is loaded, should it replace the existing contents of the transaction master or be added to them? (Transaction data owner) On TIRC-BR-015, TIRC-BR-016.
- SME-122: How should transactions with the same transaction ID be handled, whether they occur in both input files or match records already in the transaction master? (Transaction data owner) On TIRC-BR-015, TIRC-BR-016.
- SME-123: If loading the combined transactions into the transaction master fails partway, should the load be rolled back? How should it be restarted? (Batch operations) On TIRC-BR-015, TIRC-BR-016.
- DEF-132: Is this intended? The load step has no condition code test, so it is attempted even when the sort step failed. (Subject-matter expert) On TIRC-BR-016.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (4 in all).
