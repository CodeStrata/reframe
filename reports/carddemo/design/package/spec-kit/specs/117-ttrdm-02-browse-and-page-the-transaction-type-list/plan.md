# Implementation plan: Browse and page the transaction type list (TTRDM-C02)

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
| Apply filters | button | Re-reads the table from the first page with the new filters; a row edit or delete in progress is cancelled, never saved | On a filter error the message says what to fix; the current page is re-read only when neither filter was rejected. |  | TTRDM-REQ-F-022 |
| Clear filters | button | Empties both filters and shows the first page of all types |  |  | TTRDM-REQ-F-011 |
| No matching transaction types | message | Error under the filters, linked to the filter fields, with no other information message | When the filters match nothing: 'No Records found for these filter conditions' (filter fields marked, focus on the first) - change or clear the filters; when nothing matches on the first page: 'No records found for this search condition.'; when the count cannot be read: 'Error reading TRANSACTION_TYPE table' with the database code. |  | TTRDM-REQ-F-016 |
| Transaction types | table | Type code and description in ascending code order, 7 rows per page by default, Previous/Next page buttons with page number; Previous is disabled on the first page and Next on the last, announced as 'No previous pages to display' / 'No more pages to display'; each row has Edit and Delete actions |  |  | TTRDM-REQ-F-010, TTRDM-REQ-F-014, TTRDM-REQ-F-015, TTRDM-REQ-F-017, TTRDM-REQ-F-018, TTRDM-REQ-F-019, TTRDM-REQ-F-020, TTRDM-REQ-F-021 |
| Edit | button | Opens the row's description for editing in place and highlights the row; only one row can be edited or deleted at a time | Row actions replace typed U/D codes, so an invalid code ('Action code selected is invalid') or several actions ('Please select only 1 action') cannot be entered; starting an action on another row cancels the pending one. |  | TTRDM-REQ-F-012 |
| New description | text | Description of the row being edited, up to 50 characters; its accessible name includes the type code | Required: 'Transaction Desc must be supplied.'; letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.'; must differ from the stored description ignoring case and surrounding spaces: 'No change detected with respect to database values.' Shown under the field; first failing check only. |  | TTRDM-REQ-F-013 |

### Application header and navigation (S-APP-SHELL)

New shared frame shown once around every screen: the application title, today's date and time, the signed-on user and the main navigation. Replaces the transaction, program, title, date and time fields every legacy screen repeated and the F3 return to the main menu.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Transaction types | link | Opens the list fresh: first page, no filters |  | S-TRANTYPE-LIST | TTRDM-REQ-F-011 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TTRDM-BR-018 Flag no further page after full page: a paging key.
- TTRDM-BR-019 Handle end of transaction types: a paging key.
- TTRDM-BR-021 Page down to next page: a paging key.
- TTRDM-BR-022 Page up to previous page: a paging key.
- TTRDM-BR-023 Page up to previous page: a paging key.
- TTRDM-BR-024 Show list for other requests: a paging key.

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

- TTRDM-BR-014: The list endpoint receives the whole submitted page (seven rows of action, code and description plus both filters) together with the saved list state, and runs its validations in a fixed order: row actions, description filter, type-code filter, then a match count for the filters.
- TTRDM-BR-015: Input mapping for each of the seven rows: capture action, type code and description; trim the description and normalise '*' or blank to 'not entered' before any validation.
- TTRDM-BR-016: Same normalisation as the row mapping: a shared helper that returns 'not supplied' for '*' or all spaces and the trimmed text otherwise, so list and maintenance screens agree.
- TTRDM-BR-025: Keep a 'last page already shown' flag in the operator's list session state; clear it on every request that is not a page-forward (unrecognised keys count as Enter) and set it only when page-forward hits the end.

## Decision tables

#### Paging key handling

| Key pressed | Current page | Next page exists | Page shown | Rule |
|---|---|---|---|---|
| PF8 | - | yes | Page number + 1; show 7 types from remembered next-page code; clear selections | TTRDM-BR-021 |
| PF8 | - | no | Show page from first type code currently shown | TTRDM-BR-024 |
| PF7 | not page 1 | - | Page number - 1; show 7 types just before current first code; clear selections | TTRDM-BR-022 |
| PF7 | page 1 | - | Show page 1 again from its current first code | TTRDM-BR-023 |
| Enter (no row action) | - | - | Show page from first type code currently shown | TTRDM-BR-024 |

