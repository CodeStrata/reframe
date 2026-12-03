# Implementation plan: Transaction report for a period (TIRC-C17)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as scheduled job.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

No screens: it runs as scheduled job. Also in its journeys, with nothing of this capability: Transaction reports (S-REPORT-REQUEST).

## Data model

None found in the source.

## Design notes

- TIRC-BR-153: The first step of the report run takes a full point-in-time export of the transaction store into a new, versioned transaction backup in the full transaction record layout. This is the same snapshot the standalone backup job takes, and it can share that job's implementation.
- TIRC-BR-158: The report step reads the card-ordered transactions for the period. For each one it looks up the card cross-reference by card number and the transaction type and category descriptions by their codes, and it takes the report period from the stored report dates. It writes a new version of the report as printable lines 133 characters wide.

## Decision tables

#### Transaction report job step outcomes

| Job step | Step outcome | What happens to the step's new generation | Rule |
|---|---|---|---|
| Backup copy | Ends normally | Catalog the new backup generation | TIRC-BR-159 |
| Backup copy | Fails | Delete the new backup generation | TIRC-BR-159 |
| Filter-and-sort | Ends normally | Catalog the new daily transactions generation | TIRC-BR-155 |
| Filter-and-sort | Fails | Delete the new daily transactions generation | TIRC-BR-155 |
| Report | Ends normally | Catalog the new report generation | TIRC-BR-160 |
| Report | Fails | Delete the new report generation | TIRC-BR-160 |

