# Implementation plan: Run batch interest calculation and daily transaction posting (ABTP-C29)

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

- ABTP-BR-287: A monthly scheduled job that takes the processing date as a parameter, currently '2022071800', rather than as a hard-coded value. It reads category balances, card links and disclosure groups and updates accounts in transactions.
- ABTP-BR-290: A daily scheduled job that reads the day's transaction input and updates transactions, accounts and category balances. Online users keep access while it runs, so the job must use row-level transactional updates rather than exclusive table locks.

## Decision tables

None.
