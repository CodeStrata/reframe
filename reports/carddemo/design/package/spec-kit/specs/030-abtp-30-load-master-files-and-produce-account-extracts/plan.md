# Implementation plan: Load master files and produce account extracts (ABTP-C30)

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

- ABTP-BR-292: A bulk-load job that recreates the disclosure group table and inserts every source record in one transaction. Writers to the table are locked out until the load finishes.
- ABTP-BR-293: A bulk-load job that inserts every transaction category balance record into its keyed table in one transaction. The source is read-only, and the table is held exclusively during the load.
- ABTP-BR-294: A reset-and-load job that empties the transaction table and bulk-inserts the initial daily transaction file. The 16-character transaction ID is the primary key.
- ABTP-BR-295: During the reload, put online access to transactions and to the account-to-card lookup into maintenance mode, for example a feature flag or a maintenance message. Restore access only after the load and the index rebuild are complete.
- ABTP-BR-296: A non-unique secondary index on the transaction's processed timestamp, built after the bulk load.
- ABTP-BR-297: The database maintains the timestamp index on every insert, update and delete, with no separate rebuild step.
- ABTP-BR-298: The extract job removes or overwrites any extract files left by an earlier run before writing, so that each run's output is complete and new.
- ABTP-BR-299: A scheduled read-only export of the account table to three files in the formats their consumers agree. Two have fixed-length records (107 and 110 bytes) and one has variable-length records of up to 84 bytes.

## Decision tables

None.
