# Implementation plan: Load card master and its account index (SSOU-C02)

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

- SSOU-BR-003: A maintenance job that puts card access in the online services into a maintenance state, or uses a swap-in table, then replaces the cards table with every 150-byte source record keyed on the 16-character card number, and restores access at the end, including when the load fails. One transaction, or a shadow table that is renamed into place, keeps readers from ever seeing a partial load.
- SSOU-BR-004: A non-unique secondary index on the account number column of the cards table, which the database maintains on every insert and update. It is created with the table, or rebuilt after the bulk load, so no separate index-build step is needed.

## Decision tables

None.
