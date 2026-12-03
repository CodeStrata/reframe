# Design: Add a new transaction type (TTRDM-C14)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Lets an administrator add a transaction type that is not yet in the reference data, starting from a search that found nothing. The new type and its description are saved only on confirmation. A failed insert must never be reported as saved.

Runs as online. Journeys: J19.

## Screens and components

### Transaction type details (S-TRANTYPE-DETAIL)

Look up one transaction type by code to change its description or delete it, or add it when it is not on file. Buttons appear only when their action applies, replacing the state-dependent F4/F5/F12 keys and the two-step validate-then-save.

Prototype: `ui-reference/index.html#/S-TRANTYPE-DETAIL`. Replaces the legacy screens CTRTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Add this transaction type | button | Opens the description for entry for the code not on file, with the hint 'Enter new transaction type details.' |  |  | TTRDM-REQ-F-116 |
| Save | button | Validates and saves the description in one step (adds the type if it is new); available only when the description has changed or a new type is being entered | Offered only when there is a change to save, so 'Invalid key pressed' cannot arise. |  | TTRDM-REQ-F-117 |
| Result | message | Success ('Changes committed to database', 'Delete successful.') or error in a live region at the top of the form; after a result, the next Find starts over | Save: 'Could not lock record for update' - Changes unsuccessful, try again; 'Error updating: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'; 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'. Delete: 'Please delete associated child records first:SQLCODE' with the detail - remove the type's categories first; 'Delete failed with message:SQLCODE :' with the detail - Changes unsuccessful. |  | TTRDM-REQ-F-118 |

Also in its journeys, with nothing of this capability: Transaction types (S-TRANTYPE-LIST).

## Data models

#### CSMSG02Y

File record of COTRTUPC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters |  |  |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters |  |  |  |
| ABEND-REASON |  | X(50) | text, 50 characters |  |  |  |
| ABEND-MSG |  | X(72) | text, 72 characters |  |  |  |

#### TRANSACTION_TYPE

Table of COTRTUPC. Source: `app/app-transaction-type-db2/ddl/TRNTYPE.ddl`.

Table `TRANSACTION_TYPE`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TR_TYPE | primary | CHAR(2) NOT NULL | text, 2 characters |  |  |  |
| TR_DESCRIPTION |  | VARCHAR(50) NOT NULL | text, 50 characters |  |  |  |

Host variables: copybook DCLTRTYP, declared as the table is.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.

#### TRANSACTION_TYPE_CATEGORY

Table of COTRTUPC. Source: `app/app-transaction-type-db2/ddl/TRNTYCAT.ddl`.

Table `TRANSACTION_TYPE_CATEGORY`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRC_TYPE_CODE | primary | CHAR(2) NOT NULL | text, 2 characters |  |  |  |
| TRC_TYPE_CATEGORY | primary | CHAR(4) NOT NULL | text, 4 characters |  |  |  |
| TRC_CAT_DATA |  | VARCHAR(50) NOT NULL | text, 50 characters |  |  |  |
| FOREIGN | foreign: CARDDEMO.TRANSACTION_TYPE(TR_TYPE) | KEY TRC_TYPE_CODE (TRC_TYPE_CODE) REFERENCES CARDDEMO.TRANSACTION_TYPE (TR_TYPE) ON DELETE RESTRICT | a type Reframe does not know |  |  |  |

Host variables: copybook DCLTRCAT: its declaration differs from the table's: FOREIGN: in the table, not in DCLTRCAT.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.

- COCOM01Y (working storage of COTRTUPC): see data-contracts.md.
- COTTL01Y (working storage of COTRTUPC): see data-contracts.md.
- CSDAT01Y (working storage of COTRTUPC): see data-contracts.md.
- CSMSG01Y (working storage of COTRTUPC): see data-contracts.md.
- CSSETATY (working storage of COTRTUPC): see data-contracts.md.
- CSSTRPFY (working storage of COTRTUPC): see data-contracts.md.
- CSUSR01Y (working storage of COTRTUPC): see data-contracts.md.
- CSUTLDWY (working storage of COTRTUPC): see data-contracts.md.
- CVCRD01Y (working storage of COTRTUPC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-143 | Enter create mode for unknown type | business rule | WHEN the administrator presses F5 while the searched type was not found, THE transaction type maintenance SHALL switch to adding a new record (state 'R') and show the screen with the prompt 'Enter new transaction type details.'. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1447-1530, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:978-997, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:503-508, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533 |
| TTRDM-BR-144 | Function-key eligibility depends on the screen state | business rule | WHEN the entered transaction type code was not found and the user presses F5, THE transaction type maintenance screen SHALL switch to new-record entry and prompt 'Enter new transaction type details.' | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:398-401, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:577-608, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:503-508, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:539-542 |
| TTRDM-BR-145 | Insert new transaction type record | business rule | WHEN the confirmed update finds no row for the type code, THE Transaction Type Maintenance SHALL insert a new row with the type code and description, commit it, set state 'C' and show 'Changes committed to database'. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1023-1030, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1237-1244, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:514-520, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1531-1589 |
| TTRDM-BR-146 | Insert new transaction type record | error handling | WHEN inserting a new transaction type fails, THE Transaction Type Maintenance SHALL show the error 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>', where the code shown is the update's 100 rather than the insert's, and SHALL still set state 'C' and show 'Changes committed to database' (see defect). | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1023-1030, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1237-1244, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:514-520, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1531-1589 |

### Worked examples

- TTRDM-BR-143: Screen state = type 42 not found; Key pressed = F5 → Screen switches to add mode with 'Enter new transaction type details.'
- TTRDM-BR-144: screen state = record not found ('X'); key pressed = F5 → Screen asks 'Enter new transaction type details.'

## Decision tables

None.

## Design notes

None.

## Open questions

- SME-193: How critical is the rule that a transaction type is saved (added or updated) only after the operator explicitly confirms with F5? Is it central to the system's purpose, or costly if wrong? (Product owner) On TTRDM-BR-146.
- DEF-070: Is this intended? Before the re-read on F12 from a pending save or delete, the program sets the found flag to true (line 528), and the read never clears it. If the record has since been deleted or the read fails, the screen still goes to the show-details state. Also, a database error on a normal search leaves the screen in the not-found state, so it offers 'Press F05 to add' even though the record may exist. (Subject-matter expert) On TTRDM-BR-143.
- DEF-071: Is this intended? When the update fails with a database error other than -911, or the insert of a new type fails, the code writes the SQL error text over the return message, which clears the 'Update of record failed' condition. The outcome check then falls through to 'changes done' (state 'C'), so the screen shows 'Changes committed to database' next to the error text, and the 'Changes unsuccessful' branch for state 'F' can never run. The insert error message also shows the update's SQLCODE (100) instead of the insert's, because the code is captured only before the insert. The 'record changed by someone else' outcome (state 'S') is never set on this path. (Subject-matter expert) On TTRDM-BR-145, TTRDM-BR-146.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (4 in all).