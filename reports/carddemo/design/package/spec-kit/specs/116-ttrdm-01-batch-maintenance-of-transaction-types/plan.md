# Implementation plan: Batch maintenance of transaction types (TTRDM-C01)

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

#### TRANSACTION_TYPE

Table of COBTUPDT. Source: `app/app-transaction-type-db2/ddl/TRNTYPE.ddl`.

Table `TRANSACTION_TYPE`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TR_TYPE | primary | CHAR(2) NOT NULL | text, 2 characters |  |  |  |
| TR_DESCRIPTION |  | VARCHAR(50) NOT NULL | text, 50 characters |  |  |  |

Host variables: copybook DCLTRTYP, declared as the table is.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.


## Design notes

None.

## Decision tables

#### Batch record outcome by action code

| Action code | Transaction type exists | Database result | Change made, message shown and job return code | Rule |
|---|---|---|---|---|
| 'A' | - | accepted | Insert type; 'RECORD INSERTED SUCCESSFULLY' | TTRDM-BR-004 |
| 'A' | - | rejected (e.g. type number already exists) | 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' + code; return code 4; continue | TTRDM-BR-005 |
| 'U' | yes | accepted | Replace description; 'RECORD UPDATED SUCCESSFULLY' | TTRDM-BR-006 |
| 'D' | yes | accepted | Remove type; 'RECORD DELETED SUCCESSFULLY' | TTRDM-BR-007 |
| 'U' or 'D' | no | - | No change; 'No records found.'; return code 4; continue | TTRDM-BR-008 |
| 'U' or 'D' | - | error | 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' + code; return code 4; continue | TTRDM-BR-009 |
| '*' | - | - | Comment; 'IGNORING COMMENTED LINE'; no change | TTRDM-BR-002 |
| any other | - | - | No change; 'ERROR: TYPE NOT VALID'; return code 4; continue | TTRDM-BR-003 |

