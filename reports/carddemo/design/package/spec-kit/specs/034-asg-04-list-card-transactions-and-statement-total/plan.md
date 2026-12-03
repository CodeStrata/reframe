# Implementation plan: List card transactions and statement total (ASG-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds ASG-C01 Prepare card transactions for statements**, which only move or prepare data for this capability: their business needs are built here.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as scheduled job.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

No screens: it runs as scheduled job.

## Data model

- COSTM01 (working storage of CBSTM03A): see data-contracts.md.
- CUSTREC (working storage of CBSTM03A): see data-contracts.md.
- CVACT01Y (working storage of CBSTM03A): see data-contracts.md.
- CVACT03Y (working storage of CBSTM03A): see data-contracts.md.

## Design notes

- ASG-BR-024: Look up each card's transactions by card number, for example with a keyed or indexed lookup, or by merging the ordered card list with the ordered transactions. A card with no transactions must give an empty list, not an error. No sequential search with an early stop is needed.

## Decision tables

None.
