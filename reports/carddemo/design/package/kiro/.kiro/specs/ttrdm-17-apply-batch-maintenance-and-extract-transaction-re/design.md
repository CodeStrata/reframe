# Design: Apply batch maintenance and extract transaction reference data (TTRDM-C17)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

A scheduled job for the operations team that applies batches of add, update and delete requests to the transaction types each week. It then publishes the full transaction type and category reference data as extracts for other processes. An extract must never be published partly written or after an earlier step failed.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-159 | Apply transaction type maintenance requests | design note | WHEN the weekly transaction type maintenance job runs, THE transaction type maintenance SHALL run the maintenance program (COBTUPDT) under plan CARDDEMO on database subsystem DAZ1, reading the add, update and delete requests from the maintenance input (INPFILE) with shared access and writing its processing messages to the job output. | medium | app/app-transaction-type-db2/jcl/MNTTRDB2.jcl:21-30, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:31, app/scheduler/CardDemo.controlm:26-30 |
| TTRDM-BR-160 | Unload transaction types into the type extract | design note | WHEN every earlier step of the extract job ended with return code 0, THE Transaction Type Reference Extract SHALL unload every row of the transaction type table, ordered by type code, into a new transaction type extract file (AWS.M2.CARDDEMO.TRANTYPE.PS). | medium | app/app-transaction-type-db2/jcl/TRANEXTR.jcl:65-91, app/app-transaction-type-db2/ddl/TRNTYPE.ddl:1-4 |
| TTRDM-BR-161 | Unload transaction types into the type extract | design note | THE Transaction Type Reference Extract SHALL write each transaction type as a 60-character record: the 2-character type code, then the description padded to 50 characters, then eight '0' characters. | medium | app/app-transaction-type-db2/jcl/TRANEXTR.jcl:65-91, app/app-transaction-type-db2/ddl/TRNTYPE.ddl:1-4 |
| TTRDM-BR-162 | Unload transaction categories into the category extract | design note | WHEN no earlier step of the extract job ended with a return code above 4, THE Transaction Category Reference Extract SHALL unload every row of the transaction category table, ordered by type code and then category, into a new transaction category extract file (AWS.M2.CARDDEMO.TRANCATG.PS). | medium | app/app-transaction-type-db2/jcl/TRANEXTR.jcl:95-122, app/app-transaction-type-db2/ddl/TRNTYCAT.ddl:1-4 |
| TTRDM-BR-163 | Unload transaction categories into the category extract | design note | THE Transaction Category Reference Extract SHALL write each category as a 60-character record: the 2-character type code, the 4-character category code, the category description padded to 50 characters, then four '0' characters. | medium | app/app-transaction-type-db2/jcl/TRANEXTR.jcl:95-122, app/app-transaction-type-db2/ddl/TRNTYCAT.ddl:1-4 |
| TTRDM-BR-164 | Unload transaction types into the type extract | error handling | THE Transaction Type Reference Extract SHALL keep the new extract file when the unload ends normally and delete it when the step fails abnormally. | medium | app/app-transaction-type-db2/jcl/TRANEXTR.jcl:65-91, app/app-transaction-type-db2/ddl/TRNTYPE.ddl:1-4 |
| TTRDM-BR-165 | Unload transaction categories into the category extract | error handling | THE Transaction Category Reference Extract SHALL keep the new extract file when the unload ends normally and delete it when the step fails abnormally. | medium | app/app-transaction-type-db2/jcl/TRANEXTR.jcl:95-122, app/app-transaction-type-db2/ddl/TRNTYCAT.ddl:1-4 |

### Worked examples

- TTRDM-BR-159: INPFILE record = A01PURCHASE → COBTUPDT runs under plan CARDDEMO on DAZ1, processes the request, and messages such as 'ADDING RECORD' appear in the job output.
- TTRDM-BR-160: Earlier step return codes = 0, 0, 0 → Transaction types are unloaded to AWS.M2.CARDDEMO.TRANTYPE.PS in type-code order.
- TTRDM-BR-160: Backup step return code = 4 → The transaction type unload is skipped.
- TTRDM-BR-162: Earlier step return codes = 0, 4, 0 → Transaction categories are still unloaded.
- TTRDM-BR-162: Earlier step return code = 8 → The category unload is skipped.
- TTRDM-BR-164: Unload step = abends → AWS.M2.CARDDEMO.TRANTYPE.PS is deleted.
- TTRDM-BR-165: Unload step = abends → AWS.M2.CARDDEMO.TRANCATG.PS is deleted.

## Decision tables

None.

## Design notes

- TTRDM-BR-159: A weekly scheduled job reads a file of add, update and delete requests, applies them to the transaction type table without locking other readers out of the request file, and writes a per-request processing log the operations team can read.
- TTRDM-BR-160: A full extract of the transaction type table, sorted by type code, written to a new output that replaces the previous one. It runs only if every earlier step of the job succeeded.
- TTRDM-BR-161: A fixed-width output formatter for transaction types: a 2-character code, the description padded to 50 characters, and an 8-character '0' filler, 60 characters in all. This keeps the extract compatible with its existing consumers.
- TTRDM-BR-162: A full extract of the transaction category table, sorted by type code then category code, written to a new output. It runs unless an earlier step ended worse than a warning (return code above 4).
- TTRDM-BR-163: A fixed-width output formatter for transaction categories: a 2-character type code, a 4-character category code, the description padded to 50 characters, and a 4-character '0' filler, 60 characters in all.

## Open questions

- SME-090: In the transaction type maintenance batch, the input can contain comment records (record type '*'). Should they be skipped, logged, or processed in some other way? (Business analyst) On TTRDM-BR-159.
- SME-091: After a transaction type is added, updated or deleted, what confirmation should be produced, and when should the change be committed (after each record or at the end of the run)? (Business analyst) On TTRDM-BR-159.
- SME-092: If the transaction type maintenance run ends abnormally, should the changes it already applied in that run be rolled back or kept? How should the run be restarted? (Batch operations) On TTRDM-BR-159.
- SME-093: If the transaction type maintenance run ends abnormally, what completion status should it report to the batch scheduler? (Batch operations) On TTRDM-BR-159.
- SME-283: The transaction type extract runs only if every earlier step ended with return code 0, but the category extract also accepts return codes up to 4. Is this difference intentional, or should the new job use one consistent success condition? (Batch operations / reference data owner) On TTRDM-BR-164, TTRDM-BR-165.
- SME-284: The type and category extracts end with trailing zeros (eight on the type extract, four on the category extract). What business purpose do they serve, and must downstream consumers still receive them? (Reference data owner) On TTRDM-BR-164, TTRDM-BR-165.
- SME-285: Should the new job keep the previous transaction type and category extracts as backup versions before rebuilding them? (Batch operations) On TTRDM-BR-164, TTRDM-BR-165.
- DEF-157: Is this intended? The category unload uses a looser condition (return codes up to 4) than the earlier steps (return code 0). If an earlier step ends with 4, the step that deletes the previous extracts is skipped, but the category unload still runs and tries to create AWS.M2.CARDDEMO.TRANCATG.PS as a new file while the old one still exists. The step comment also says 'TRANSACTION TYPE TABLE'. (Subject-matter expert) On TTRDM-BR-165.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (9 in all).