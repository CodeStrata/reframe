# Implementation plan: Select a row action and edit a description (TTRDM-C04)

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
| Apply filters | button | Re-reads the table from the first page with the new filters; a row edit or delete in progress is cancelled, never saved | On a filter error the message says what to fix; the current page is re-read only when neither filter was rejected. |  | TTRDM-REQ-F-034 |
| Transaction types | table | Type code and description in ascending code order, 7 rows per page by default, Previous/Next page buttons with page number; Previous is disabled on the first page and Next on the last, announced as 'No previous pages to display' / 'No more pages to display'; each row has Edit and Delete actions |  |  |  |
| Description | display | Stored description; in the row being edited, the description entered |  |  | TTRDM-REQ-F-041, TTRDM-REQ-F-042 |
| Edit | button | Opens the row's description for editing in place and highlights the row; only one row can be edited or deleted at a time | Row actions replace typed U/D codes, so an invalid code ('Action code selected is invalid') or several actions ('Please select only 1 action') cannot be entered; starting an action on another row cancels the pending one. |  | TTRDM-REQ-F-033, TTRDM-REQ-F-035, TTRDM-REQ-F-036 |
| New description | text | Description of the row being edited, up to 50 characters; its accessible name includes the type code | Required: 'Transaction Desc must be supplied.'; letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.'; must differ from the stored description ignoring case and surrounding spaces: 'No change detected with respect to database values.' Shown under the field; first failing check only. |  | TTRDM-REQ-F-037, TTRDM-REQ-F-038, TTRDM-REQ-F-039, TTRDM-REQ-F-040 |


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

#### Row selection and update description checks

| Filter changed | Non-blank selections | Selection code | Entered description | Selection result and message | Rule |
|---|---|---|---|---|---|
| yes | - | - | - | Discard all selections; no delete or update | TTRDM-BR-040 |
| no | 1 | other than 'D', 'U' or blank | - | Reject; selection red; 'Action code selected is invalid' | TTRDM-BR-041 |
| no | 2 or more | - | - | Reject; 'D'/'U' selections red; 'Please select only 1 action' | TTRDM-BR-042 |
| no | 1 | 'U' | same as stored apart from case and spaces | 'No change detected with respect to database values.'; show stored description | TTRDM-BR-045 |
| no | 1 | 'U' | blank or '*' | Reject 'Transaction Desc must be supplied.'; show '*' in red | TTRDM-BR-047 |
| no | 1 | 'U' | contains characters other than letters, digits, spaces | Reject 'Transaction Desc can have numbers or alphabets only.'; red | TTRDM-BR-049 |
| no | 1 | 'U' | changed, not blank, letters/digits/spaces only | Show the entered description in the row | TTRDM-BR-050 |
| no | 1 | 'D' | - | **Gap:** No rule states what the list shows or prompts when a single valid delete selection is made before F10 is pressed. | |
| no | 0 | - | - | **Gap:** Only covered as 'Enter with no row action' redisplay (R17); no rule here states a message for submitting with no selection. | |

