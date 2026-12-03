# Implementation plan: Back up the transaction master (TIRC-C15)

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

- TIRC-BR-149: A scheduled full export of the transaction store. It reads every transaction while other readers and writers keep working, and writes them in the full transaction record layout to a new, versioned backup that sits beside the earlier versions.

## Decision tables

None.
