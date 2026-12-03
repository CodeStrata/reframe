# Implementation plan: Prepare card transactions for statements (ASG-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of ASG-C04 List card transactions and statement total.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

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

- ASG-BR-001: Read the transactions ordered by card number and then transaction ID, both ascending. A database query with ORDER BY card_number, transaction_id is enough; no separate work file is needed. If the run fails, no partial result may be kept.
- ASG-BR-002: Transactions must be reachable by card number plus transaction ID, for example through an index on (card_number, transaction_id). This step runs only when the earlier preparation steps succeeded, so the scheduled job should stop if any step fails.
- ASG-BR-003: Collect all transactions for the run before producing statements, grouped by card with a count per card. A query that groups by card, or a single ordered pass, does the job. Loading everything into memory up front is not required as long as the statement output is the same.
- ASG-BR-004: Grouping depends on the input being ordered by card number and then transaction ID. If the new design groups by key rather than by consecutive runs, it must still keep the transactions within each card in transaction ID order.
- ASG-BR-005: Running out of transactions is the normal end of the stream, not an error. Use an ordinary end-of-results condition, such as an exhausted cursor or iterator, rather than a status code.
- ASG-BR-006: When the transactions run out, finish the last card's count before starting statement production. Card, customer and account data then become available for the per-card statements.

## Decision tables

None.
