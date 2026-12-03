# Design: Consolidate transactions into the transaction master (TIRC-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

A scheduled job merges the latest backup of transactions with the newly system-generated transactions and loads the result into the transaction master, in transaction-ID order. Operations rely on it so that the master holds all current transactions. A failed merge must never leave a partial combined set behind, and it must never be loaded.

Runs as scheduled job.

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