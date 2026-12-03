# Implementation plan: Read transactions by processed timestamp (UP-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as service.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

No screens: it runs as service.

## Data model

None found in the source.

## Design notes

- UP-BR-054: A secondary index on the transaction table over the processed timestamp, built over all existing rows when it is created.
- UP-BR-055: The index key is the 26-character processed timestamp (a timestamp column). It is non-unique and maintained automatically by the database on every insert, update and delete, so no separate rebuild job is needed.
- UP-BR-056: Programs read transactions through the timestamp index with an ordered query (ORDER BY processed timestamp) or a repository method. No separate access-path object is needed.

## Decision tables

None.
