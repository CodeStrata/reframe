# Implementation plan: Change a transaction type description (TTRDM-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Transaction type details (S-TRANTYPE-DETAIL)

Look up one transaction type by code to change its description or delete it, or add it when it is not on file. Buttons appear only when their action applies, replacing the state-dependent F4/F5/F12 keys and the two-step validate-then-save.

Prototype: `ui-reference/index.html#/S-TRANTYPE-DETAIL`. Replaces the legacy screens CTRTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Description | text | Up to 50 letters, digits and spaces; shows the stored value when found, the entered value while editing or adding | Required: 'Transaction Desc must be supplied.'; letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.'; must differ from the stored value ignoring case and surrounding spaces, else 'No change detected with respect to database values.'. Shown under the field; nothing is saved until fixed. |  | TTRDM-REQ-F-107, TTRDM-REQ-F-108, TTRDM-REQ-F-109 |
| Save | button | Validates and saves the description in one step (adds the type if it is new); available only when the description has changed or a new type is being entered | Offered only when there is a change to save, so 'Invalid key pressed' cannot arise. |  | TTRDM-REQ-F-110, TTRDM-REQ-F-111, TTRDM-REQ-F-112 |
| Cancel | button | Discards unsaved changes and shows the stored values ('Update was cancelled'); with no changes it clears the screen for a new code |  |  | TTRDM-REQ-F-115 |
| Result | message | Success ('Changes committed to database', 'Delete successful.') or error in a live region at the top of the form; after a result, the next Find starts over | Save: 'Could not lock record for update' - Changes unsuccessful, try again; 'Error updating: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'; 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'. Delete: 'Please delete associated child records first:SQLCODE' with the detail - remove the type's categories first; 'Delete failed with message:SQLCODE :' with the detail - Changes unsuccessful. |  | TTRDM-REQ-F-113, TTRDM-REQ-F-114 |


## Data model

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

## Design notes

- TTRDM-BR-134: Normalise the description field before validating it: trim leading and trailing spaces, and treat an empty result or a lone '*' (the legacy placeholder for an empty field) as 'not supplied'. Apply the same normalisation when comparing against the stored values.

## Decision tables

#### Submitting edits on a shown transaction type

| Screen state | Values differ from fetched (ignoring case and surrounding spaces) | Description passes checks | Screen response | Rule |
|---|---|---|---|---|
| S (details shown) | No | - | Show 'No change detected with respect to values fetched.', skip description checks, stay on details | TTRDM-BR-133 |
| S (details shown) | Yes | Yes | Move to state 'N', show 'Changes validated.Press F5 to save' | TTRDM-BR-136 |
| N (awaiting confirmation) | - | - | Skip description checks, keep changes waiting for F5, show 'Changes validated.Press F5 to save' | TTRDM-BR-138 |
| S (details shown) | Yes | No | **Gap:** No rule states the message, highlighting or state when a changed description is missing or longer than 50 characters. | |

#### Outcome of a confirmed save (F5 in state 'N')

| Update result | Insert result | Committed, state and message | Rule |
|---|---|---|---|
| Succeeds | - | Commit, state 'C', 'Changes committed to database' | TTRDM-BR-139 |
| No row for the type code | Succeeds | Insert new row, commit, state 'C', 'Changes committed to database' |  |
| No row for the type code | Fails | Error 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:...' showing code 100, yet state 'C' and 'Changes committed to database' (defect) |  |
| Lock failure (-911) | - | No commit, state 'L', 'Could not lock record for update', 'Changes unsuccessful' | TTRDM-BR-140 |
| Other negative code | - | No commit, error 'Error updating: TRANSACTION_TYPE Table. SQLCODE:...', yet state 'C' and 'Changes committed to database' (defect) | TTRDM-BR-141 |
| Positive database code other than not found | - | **Gap:** No rule states what happens when the update returns a warning code other than no row found. | |
| Update fails (any negative code) | - | **Gap:** State 'F' is listed as a failed save in R30, but no rule says when state 'F' is set; R22 sets 'C' instead — confirm the intended result. | |

