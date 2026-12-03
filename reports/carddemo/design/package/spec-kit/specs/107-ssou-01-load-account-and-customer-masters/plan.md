# Implementation plan: Load account and customer masters (SSOU-C01)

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

- SSOU-BR-001: An operator-run or scheduled bulk-load job that empties the accounts table, or truncates and recreates it, and then inserts every 300-character source record with the 11-character account ID as the primary key. It should run as one unit of work, so that a failed load leaves no half-filled table, and it should report how many records it read and how many it loaded.
- SSOU-BR-002: A bulk-load job that inserts every customer record from the source extract into the existing customers table, keyed on customer ID. The table stays readable by other processes while the job runs. The job should report how many records it read and loaded, and list any key collisions.

## Decision tables

None.
