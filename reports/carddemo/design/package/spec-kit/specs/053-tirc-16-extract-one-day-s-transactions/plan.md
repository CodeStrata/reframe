# Implementation plan: Extract one day's transactions (TIRC-C16)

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

- TIRC-BR-152: The extract writes a new version of the daily transaction file in the same record structure as the transaction backup, so downstream steps can read it without conversion. That version is published all at once when the step succeeds and discarded when it fails.

## Decision tables

None.
