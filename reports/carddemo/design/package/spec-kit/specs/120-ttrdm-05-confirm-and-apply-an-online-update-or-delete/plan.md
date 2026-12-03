# Implementation plan: Confirm and apply an online update or delete (TTRDM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Transaction types (S-TRANTYPE-LIST)

Browse, filter and maintain the transaction type reference table in one place: filter by code or description, page through the table, edit a description in its row or delete a type after a confirmation, and start adding a new type.

Prototype: `ui-reference/index.html#/S-TRANTYPE-LIST`. Replaces the legacy screens CTRTLIA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Apply filters | button | Re-reads the table from the first page with the new filters; a row edit or delete in progress is cancelled, never saved | On a filter error the message says what to fix; the current page is re-read only when neither filter was rejected. |  | TTRDM-REQ-F-043 |
| Save | button | Validates and saves the trimmed description in one step, re-reads the page and confirms the row |  |  | TTRDM-REQ-F-044, TTRDM-REQ-F-045 |
| Delete transaction type? | dialog | Code and description of the type to delete and a warning that it cannot be undone; focus starts on Keep |  |  | TTRDM-REQ-F-049 |
| Delete | button | Deletes the type, commits, and returns to the first page with no filters |  |  | TTRDM-REQ-F-050 |
| Result | message | Success naming the type ('Transaction type 05 was updated', 'Transaction type 05 deleted') or the error, in a live region above the table; these replace the page-boundary hints | Update: 'Record not found. Deleted by others ?' - reload the list; 'Deadlock. Someone else updating ?' - try again; 'Update failed with' the database code. Delete: 'Please delete associated child records first:' with the database detail - remove the type's categories first; 'Delete failed with message:' with the database detail. The edit or delete stays open so it can be retried. |  | TTRDM-REQ-F-046, TTRDM-REQ-F-047, TTRDM-REQ-F-048, TTRDM-REQ-F-051 |


## Data model

#### TRANSACTION_TYPE

Table of COTRTLIC. Source: `app/app-transaction-type-db2/ddl/TRNTYPE.ddl`.

Table `TRANSACTION_TYPE`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TR_TYPE | primary | CHAR(2) NOT NULL | text, 2 characters |  |  |  |
| TR_DESCRIPTION |  | VARCHAR(50) NOT NULL | text, 50 characters |  |  |  |

Host variables: copybook DCLTRTYP, declared as the table is.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.

- COCOM01Y (working storage of COTRTLIC): see data-contracts.md.
- COTTL01Y (working storage of COTRTLIC): see data-contracts.md.
- CSDAT01Y (working storage of COTRTLIC): see data-contracts.md.
- CSDB2RPY (working storage of COTRTLIC): see data-contracts.md.
- CSDB2RWY (working storage of COTRTLIC): see data-contracts.md.
- CSMSG01Y (working storage of COTRTLIC): see data-contracts.md.
- CSSTRPFY (working storage of COTRTLIC): see data-contracts.md.
- CSUSR01Y (working storage of COTRTLIC): see data-contracts.md.
- CVACT02Y (working storage of COTRTLIC): see data-contracts.md.
- CVCRD01Y (working storage of COTRTLIC): see data-contracts.md.

## Design notes

None.

## Decision tables

#### F10 confirmation outcome

| Pending action | Filters or selection changed | Database result | Change applied and message shown | Rule |
|---|---|---|---|---|
| update or delete | yes | - | F10 treated as Enter; nothing updated or deleted | TTRDM-BR-053 |
| update | no | success | Replace description, commit; re-read page; 'HIGHLIGHTED row was updated' | TTRDM-BR-055 |
| update | no | type no longer exists | Keep pending; 'Record not found. Deleted by others ? ' + code | TTRDM-BR-057 |
| update | no | deadlock | Keep pending; input error; 'Deadlock. Someone else updating ?' + code | TTRDM-BR-058 |
| update | no | other failure | Keep pending; 'Update failed with' + code | TTRDM-BR-058 |
| delete | no | success | Delete, commit; 'HIGHLIGHTED row deleted.Hit Enter to continue'; reset to page 1, no filters | TTRDM-BR-059 |
| delete | no | child records refer to type (SQLCODE -532) | Keep pending; 'Please delete associated child records first:' + details | TTRDM-BR-060 |
| delete | no | type no longer exists | **Gap:** No rule states the outcome or message when the type to delete has already been removed. | |
| delete | no | deadlock or other database failure | **Gap:** No rule states the outcome or message for a delete failing for reasons other than SQLCODE -532. | |

