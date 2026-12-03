# Implementation plan: Delete or update a transaction type from the list with F10 confirmation (TTRDM-C06)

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
| Edit | button | Opens the row's description for editing in place and highlights the row; only one row can be edited or deleted at a time | Row actions replace typed U/D codes, so an invalid code ('Action code selected is invalid') or several actions ('Please select only 1 action') cannot be entered; starting an action on another row cancels the pending one. |  | TTRDM-REQ-F-053, TTRDM-REQ-F-057, TTRDM-REQ-F-058, TTRDM-REQ-F-060 |
| New description | text | Description of the row being edited, up to 50 characters; its accessible name includes the type code | Required: 'Transaction Desc must be supplied.'; letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.'; must differ from the stored description ignoring case and surrounding spaces: 'No change detected with respect to database values.' Shown under the field; first failing check only. |  | TTRDM-REQ-F-059 |
| Save | button | Validates and saves the trimmed description in one step, re-reads the page and confirms the row |  |  | TTRDM-REQ-F-055, TTRDM-REQ-F-062 |
| Delete | button | Highlights the row and opens the delete confirmation |  |  | TTRDM-REQ-F-052 |
| Delete transaction type? | dialog | Code and description of the type to delete and a warning that it cannot be undone; focus starts on Keep |  |  | TTRDM-REQ-F-054 |
| Delete | button | Deletes the type, commits, and returns to the first page with no filters |  |  | TTRDM-REQ-F-061 |
| Result | message | Success naming the type ('Transaction type 05 was updated', 'Transaction type 05 deleted') or the error, in a live region above the table; these replace the page-boundary hints | Update: 'Record not found. Deleted by others ?' - reload the list; 'Deadlock. Someone else updating ?' - try again; 'Update failed with' the database code. Delete: 'Please delete associated child records first:' with the database detail - remove the type's categories first; 'Delete failed with message:' with the database detail. The edit or delete stays open so it can be retried. |  | TTRDM-REQ-F-056 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TTRDM-BR-070 Navigation keys: exit, add, and invalid keys treated as Enter: an unsupported key, a paging key.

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

- TTRDM-BR-068: Keep the selected row's position (the topmost marked row) in the operator's list session state and compare it with the previous request's selection; a difference clears any pending delete or update confirmation.

## Decision tables

#### F10 on the transaction type list

| Confirmation pending | Type and description filters | Selected row | Result of F10 | Rule |
|---|---|---|---|---|
| Delete | Unchanged | Same row still marked 'D' | Delete the transaction type from the transaction type table | TTRDM-BR-064 |
| None | Any | Any | Treat F10 as Enter; neither delete nor update | TTRDM-BR-065 |
| Delete or update | Changed | Any | Treat F10 as Enter; neither delete nor update | TTRDM-BR-065 |
| Delete or update | Unchanged | Different row | Treat F10 as Enter; neither delete nor update | TTRDM-BR-065 |
| Update | Unchanged | Same row still marked 'U' | **Gap:** No rule states that F10 saves the updated description to the transaction type table; only the success message 'HIGHLIGHTED row was updated' (R13) is given. | |

