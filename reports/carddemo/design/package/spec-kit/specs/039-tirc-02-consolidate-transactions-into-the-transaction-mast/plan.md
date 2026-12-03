# Implementation plan: Consolidate transactions into the transaction master (TIRC-C02)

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

- TIRC-BR-015: Make the merge atomic. Write the combined set to a staging area, publish it as the new version only when the merge succeeds, and discard the staging output when it fails.
- TIRC-BR-016: After a successful merge, load (upsert) every combined record into the transaction master store, keyed by transaction ID.

## Decision tables

None.
