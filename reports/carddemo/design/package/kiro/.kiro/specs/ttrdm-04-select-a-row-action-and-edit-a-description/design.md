# Design: Select a row action and edit a description (TTRDM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Lets an online operator mark exactly one transaction type on the list for update ('U') or delete ('D') and type a new description for an update. It must never prepare more than one change at a time, never accept an invalid action code, and never offer an update whose description is missing, unchanged or contains anything but letters, digits and spaces.

Runs as online. Journeys: J17.

## Screens and components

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


## Data models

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

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-039 | Count requested row actions | business rule | THE transaction type list SHALL count the actions requested as 7 minus the rows whose selection is blank, so any non-blank code counts, including an invalid one, and SHALL separately count the rows marked 'D' (delete) and 'U' (update). | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:982-1053, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:178-188, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:203-207, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:257-262 |
| TTRDM-BR-040 | Count requested row actions | business rule | WHEN the user has changed the type-code filter or the description filter, THE transaction type list SHALL discard every row selection on the screen and process no delete or update for that submission. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:982-1053, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:178-188, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:203-207, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:257-262 |
| TTRDM-BR-041 | Reject invalid row action code | business rule | WHEN a row's selection code is anything other than 'D', 'U' or blank, THE transaction type list SHALL reject the input, highlight that row's selection field in red and show 'Action code selected is invalid'. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:982-1053, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:178-188, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:203-207, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:257-262 |
| TTRDM-BR-042 | Reject multiple row actions | business rule | WHEN two or more rows have a non-blank selection, THE transaction type list SHALL reject the input, highlight in red the selection of each row marked 'D' or 'U' and show 'Please select only 1 action', which replaces any invalid-code message. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:982-1053, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:178-188, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:203-207, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:257-262 |
| TTRDM-BR-043 | Tally row actions and edit updates | business rule | WHEN a row is marked 'U' and no filter has changed, THE transaction type list SHALL check the description entered on that row against the description shown before (1211-EDIT-ARRAY-DESC); rows left blank need no action and pass. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:982-1053, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:178-188, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:203-207, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:257-262 |
| TTRDM-BR-044 | Detect unchanged update description | business rule | IF the updated row description equals the displayed description, ignoring case and surrounding spaces, THEN THE Row Update Validation SHALL set the message 'No change detected with respect to database values.' and skip further description edits | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1060,1064-1073,1076, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1060-1076 |
| TTRDM-BR-045 | Detect unchanged update description | business rule | WHEN a row is marked 'U' and its entered description matches the stored description apart from letter case and surrounding spaces, THE Transaction Type List SHALL show 'No change detected with respect to database values.' and skip the description checks. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1060-1090, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1181-1234, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:261-262, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:65-69 |
| TTRDM-BR-046 | Detect unchanged update description | business rule | WHEN a row marked 'U' has a changed description that is blank or '*', THE Transaction Type List SHALL reject it with 'Transaction Desc must be supplied.' | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1060-1090, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1181-1234, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:261-262, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:65-69 |
| TTRDM-BR-047 | Require updated row description | business rule | WHEN a row is marked 'U' and its description is changed to blank (or left as '*'), THE Transaction Type List SHALL reject the update with 'Transaction Desc must be supplied.' (unless another message is already pending), redisplay the description as '*' and show it in red. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1083-1089, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1181-1234, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:65-72, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:944-951 |
| TTRDM-BR-048 | Detect unchanged update description | business rule | WHEN a row marked 'U' has a changed description of up to 50 characters that contains anything other than letters, digits and spaces, THE Transaction Type List SHALL reject it with 'Transaction Desc can have numbers or alphabets only.' | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1060-1090, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1181-1234, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:261-262, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:65-69 |
| TTRDM-BR-049 | Restrict description to alphanumerics | business rule | WHEN a row is marked 'U' and its changed description contains any character other than letters, digits and spaces, THE Transaction Type List SHALL reject the update with 'Transaction Desc can have numbers or alphabets only.' (unless another message is already pending) and show the description in red. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1083-1089, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1181-1234, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:65-72, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:944-951 |
| TTRDM-BR-050 | Show operator's edited description | formatting | WHEN a single row is validly marked 'U' for update and the user has entered a changed description that is not blank, THE transaction type list SHALL show the user's entered description in that row instead of the stored one. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1404-1422, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1060-1076 |
| TTRDM-BR-051 | Show stored description otherwise | formatting | WHEN a listed row is not the single valid update ('U') selection, THE Transaction Type List SHALL show the stored transaction type description in that row. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1404-1425, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1062-1076 |
| TTRDM-BR-052 | Show stored description otherwise | formatting | WHEN a row is the single valid 'U' selection and its entered description matches the stored one apart from letter case and surrounding spaces, THE Transaction Type List SHALL show the stored description in that row. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1404-1425, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1062-1076 |

### Worked examples

- TTRDM-BR-039: Row 2 selection = 'D'; Row 5 selection = 'U'; Other 5 rows = blank → Actions requested = 2; deletes = 1; updates = 1.
- TTRDM-BR-039: Row 3 selection = 'X'; Other 6 rows = blank → Actions requested = 1; deletes = 0; updates = 0.
- TTRDM-BR-040: Type-code filter = changed from blank to '01'; Row 2 selection = 'D' → The 'D' on row 2 is ignored and the list is shown again for the new filter; nothing is deleted.
- TTRDM-BR-041: Row 3 selection = 'X'; Other rows = blank → Message 'Action code selected is invalid'; row 3's selection field is shown in red.
- TTRDM-BR-042: Row 2 selection = 'D'; Row 5 selection = 'U' → Message 'Please select only 1 action'; the selection fields of rows 2 and 5 are shown in red.
- TTRDM-BR-042: Row 1 selection = 'D'; Row 4 selection = 'X' → Message 'Please select only 1 action' (not 'Action code selected is invalid'); rows 1 and 4 are shown in red.
- TTRDM-BR-043: Row 5 selection = 'U'; Row 5 description = same as shown, different case → Message 'No change detected with respect to database values.'
- TTRDM-BR-044: Row select = U; Displayed description = Purchase; Entered description = PURCHASE → Message 'No change detected with respect to database values.' and the description is not edited further
- TTRDM-BR-044: Row select = U; Displayed description = Purchase; Entered description = Purchase Return → A change is recorded and the new description goes on to the 'Transaction Desc' checks
- TTRDM-BR-045: Row action = U; Stored description = Purchase; Entered description = PURCHASE → 'No change detected with respect to database values.' is shown
- TTRDM-BR-048: Row action = U; Entered description = Cash back 2 → The description is accepted
- TTRDM-BR-049: Row action = U; New description = Cash Advance 2 → Description accepted as valid.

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


## Design notes

None.

## Open questions

- SME-175: On the transaction type list screen, what should PF3 do? One rule says it returns to the screen the user came from. Other rules say that in some cases it clears the list and shows the first page again, or treats the key press as Enter (for example, when the user came from the add/update transaction). Which behaviour takes precedence, and when? (Business analyst) On TTRDM-BR-044, TTRDM-BR-047, TTRDM-BR-049, TTRDM-BR-041, TTRDM-BR-042, TTRDM-BR-043.
- SME-179: On the transaction type list, what counts as the type-code filter or the description filter having 'changed', and what check runs when the type-code filter is blank? (Business analyst) On TTRDM-BR-044, TTRDM-BR-047, TTRDM-BR-049, TTRDM-BR-041, TTRDM-BR-042, TTRDM-BR-043.
- SME-180: The type-code filter's error message says it must be a 2-digit number, but only numeric entry is checked. Should exactly 2 digits be required? (Business analyst) On TTRDM-BR-044, TTRDM-BR-047, TTRDM-BR-049, TTRDM-BR-041, TTRDM-BR-042, TTRDM-BR-043.
- SME-181: On the transaction type list, what should PF3 do when there is no recorded screen to return to? (Business analyst) On TTRDM-BR-044, TTRDM-BR-047, TTRDM-BR-049, TTRDM-BR-041, TTRDM-BR-042, TTRDM-BR-043.
- SME-183: When updating a transaction type, should a description that differs only in upper/lower case be saved as a change? And should the F10 confirmation be blocked when no change was detected? (Business owner of transaction type reference data) On TTRDM-BR-044.
- DEF-036: Is this intended? An invalid code counts toward the actions requested. So a valid 'D' or 'U' plus an invalid code on another row shows 'Please select only 1 action', and the 'Action code selected is invalid' message set earlier is overwritten and never shown. (Subject-matter expert) On TTRDM-BR-040, TTRDM-BR-041, TTRDM-BR-042, TTRDM-BR-043.
- DEF-158: Confirm this is deliberate: A change that only alters letter case (for example 'purchase' to 'Purchase') is reported as no change, so this screen cannot correct capitalisation. (Subject-matter expert) On TTRDM-BR-048.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (17 in all).