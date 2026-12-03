# Implementation plan: Load card cross-reference and its account index (SSOU-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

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

None found in the source.

## Design notes

- SSOU-BR-005: A bulk-load job that empties the card cross-reference table and inserts every 50-character source record, with the 16-character card number as the primary key and the account ID and customer ID as columns. It runs as one unit of work and reports how many records it read and loaded.
- SSOU-BR-006: A non-unique secondary index on the account ID column of the cross-reference table, which the database maintains automatically, so that finding cards by account is a plain indexed query. The fixed source position of the account ID (position 26) matters only to the parser that reads the source file.

## Decision tables

None.
