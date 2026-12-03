# Implementation plan: Category balance report (TIRC-C14)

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

- TIRC-BR-146: Before reporting, the job removes the previous category balance report. It then takes a point-in-time snapshot of all category balance records and keeps it as a new version beside the earlier snapshots. The report is built from that snapshot, not from the live balances.

## Decision tables

None.
