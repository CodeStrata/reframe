# Show transaction type values and guidance on the maintenance screen (TTRDM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Type Reference Maintenance · Transaction Type Reference Data Maintenance · runs as online · risk low

## Introduction

Decides what the maintenance screen shows: blank fields at the start, the administrator's own entries while they are editing or adding, the stored values when a record is shown, a delete is being confirmed or an edit was cancelled, and the guidance line that fits the step. It must never show unsaved entries as if they were the stored record.

**User story:** As an administrator, I want the maintenance screen to show the right values and guidance for where I am, so that I know what to enter next.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C10-N-01**: The system shall show an empty transaction type code (and description) when the administrator starts or has not yet fetched a type, ready for a new search. (restates TTRDM-REQ-F-085, TTRDM-REQ-F-086)
- **TTRDM-C10-N-02**: The system shall show the administrator's own entries while they are editing, confirming, saving or adding a type, or after a code was not found. (restates TTRDM-REQ-F-087)
- **TTRDM-C10-N-03**: The system shall show the stored code and description when a type is shown, a delete is pending, failed or done, or an edit was cancelled. (restates TTRDM-REQ-F-088)
- **TTRDM-C10-N-04**: The system shall guide the administrator with 'Enter new transaction type details.' when adding, 'Update transaction type details shown.' when correcting or after cancelling an edit of a fetched type, and 'Enter transaction type to be maintained' otherwise. (restates TTRDM-REQ-F-089, TTRDM-REQ-F-090, TTRDM-REQ-F-091, TTRDM-REQ-F-092)

## Requirements

### Requirement 1: TTRDM-REQ-F-085 (formatting)

**Business need (TTRDM-C10-N-01):** The system shall show an empty transaction type code (and description) when the administrator starts or has not yet fetched a type, ready for a new search.

**As built today:** When the screen is first entered or reset to start, the system shall show the transaction type code and description blank.

#### Acceptance criteria

1. When the screen is first entered or reset to start, the system shall show the transaction type code and description blank. (rules TTRDM-BR-108)
2. GIVEN arrived from: admin menu option 6 WHEN the transaction type maintenance screen processes these inputs THEN Code and description fields are blank; prompt 'Enter transaction type to be maintained' (TTRDM-C10-AC-01; TTRDM-BR-108)

### Requirement 2: TTRDM-REQ-F-086 (formatting)

**Business need (TTRDM-C10-N-01):** The system shall show an empty transaction type code (and description) when the administrator starts or has not yet fetched a type, ready for a new search.

**As built today:** When the screen is redisplayed during a session and no transaction type has been fetched, the system shall show an empty transaction type code so the user can enter a new search key.

#### Acceptance criteria

1. When the screen is redisplayed during a session and no transaction type has been fetched, the system shall show an empty transaction type code so the user can enter a new search key. (rules TTRDM-BR-109)
2. GIVEN key: Enter; type code entered: (blank) WHEN the Transaction Type Maintenance screen processes these inputs THEN The screen comes back with an empty type code field and the message 'No input received'. (TTRDM-C10-AC-02; TTRDM-BR-109) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: TTRDM-REQ-F-087 (formatting)

**Business need (TTRDM-C10-N-02):** The system shall show the administrator's own entries while they are editing, confirming, saving or adding a type, or after a code was not found.

**As built today:** When the screen is redisplayed in states 'E', 'N', 'L', 'F' (changes made), 'X' (not found), 'R' (creating a new record) or 'C' (changes saved), the system shall show the type code and description as the user last entered them.

#### Acceptance criteria

1. When the screen is redisplayed in states 'E', 'N', 'L', 'F' (changes made), 'X' (not found), 'R' (creating a new record) or 'C' (changes saved), the system shall show the type code and description as the user last entered them. (rules TTRDM-BR-110, TTRDM-BR-111)
2. GIVEN screen state: 'X'; entered type code: 09 WHEN the Transaction Type Maintenance screen processes these inputs THEN The screen keeps '09' in the type code field with 'Press F05 to add. F12 to cancel'. (TTRDM-C10-AC-03; TTRDM-BR-111)

### Requirement 4: TTRDM-REQ-F-088 (formatting)

**Business need (TTRDM-C10-N-03):** The system shall show the stored code and description when a type is shown, a delete is pending, failed or done, or an edit was cancelled.

**As built today:** When the screen is redisplayed in states 'S' (details shown), '9' (confirm delete), '6' (delete failed), '7' (delete done), 'B' (changes backed out) or any state not otherwise listed, the system shall discard entered values and show the type code and description as fetched from the table.

#### Acceptance criteria

1. When the screen is redisplayed in states 'S' (details shown), '9' (confirm delete), '6' (delete failed), '7' (delete done), 'B' (changes backed out) or any state not otherwise listed, the system shall discard entered values and show the type code and description as fetched from the table. (rules TTRDM-BR-112, TTRDM-BR-113)
2. GIVEN Type '01' is stored with description 'Purchase', a delete awaits confirmation (state '9'), and the administrator has typed 'Refund' in the description WHEN The screen is redisplayed THEN The screen shows code '01' and description 'Purchase' (TTRDM-C10-AC-11; TTRDM-BR-112, TTRDM-BR-113)
3. GIVEN Type '01' is stored with description 'Purchase' and an update has just been cancelled (state 'B') WHEN The screen is redisplayed THEN The screen shows code '01' and description 'Purchase', discarding the entered values (TTRDM-C10-AC-12; TTRDM-BR-113)

### Requirement 5: TTRDM-REQ-F-089 (formatting)

**Business need (TTRDM-C10-N-04):** The system shall guide the administrator with 'Enter new transaction type details.' when adding, 'Update transaction type details shown.' when correcting or after cancelling an edit of a fetched type, and 'Enter transaction type to be maintained' otherwise.

**As built today:** While a new transaction type is being created (state 'R'), the system shall show the guidance message 'Enter new transaction type details.'

#### Acceptance criteria

1. While a new transaction type is being created (state 'R'), the system shall show the guidance message 'Enter new transaction type details.' (rules TTRDM-BR-114)
2. GIVEN screen state: record not found ('X'); key pressed: F5 WHEN the transaction type maintenance screen processes these inputs THEN Guidance line reads 'Enter new transaction type details.' (TTRDM-C10-AC-04; TTRDM-BR-114) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: TTRDM-REQ-F-090 (formatting)

**Business need (TTRDM-C10-N-04):** The system shall guide the administrator with 'Enter new transaction type details.' when adding, 'Update transaction type details shown.' when correcting or after cancelling an edit of a fetched type, and 'Enter transaction type to be maintained' otherwise.

**As built today:** When entered changes have errors (state 'E'), or an update was cancelled for a record that had been fetched (state 'B' with a stored code), the system shall show the guidance 'Update transaction type details shown.'

#### Acceptance criteria

1. When entered changes have errors (state 'E'), or an update was cancelled for a record that had been fetched (state 'B' with a stored code), the system shall show the guidance 'Update transaction type details shown.' (rules TTRDM-BR-115)
2. GIVEN screen state: input errors ('E') WHEN the transaction type maintenance screen processes these inputs THEN Guidance 'Update transaction type details shown.' (TTRDM-C10-AC-05; TTRDM-BR-115)
3. GIVEN screen state: update cancelled ('B'); stored code: 01 WHEN the transaction type maintenance screen processes these inputs THEN Guidance 'Update transaction type details shown.' (TTRDM-C10-AC-06; TTRDM-BR-115)

### Requirement 7: TTRDM-REQ-F-091 (formatting)

**Business need (TTRDM-C10-N-04):** The system shall guide the administrator with 'Enter new transaction type details.' when adding, 'Update transaction type details shown.' when correcting or after cancelling an edit of a fetched type, and 'Enter transaction type to be maintained' otherwise.

**As built today:** When the screen is redisplayed while a transaction type's details are shown (state 'S'), or an update has just been cancelled (state 'B') with no stored transaction type fetched, the system shall show the information message 'Enter transaction type to be maintained'.

#### Acceptance criteria

1. When the screen is redisplayed while a transaction type's details are shown (state 'S'), or an update has just been cancelled (state 'B') with no stored transaction type fetched, the system shall show the information message 'Enter transaction type to be maintained'. (rules TTRDM-BR-116, TTRDM-BR-117)
2. GIVEN screen state: 'S' (details shown); transaction type code: 01 WHEN the Transaction Type Maintenance screen processes these inputs THEN The information line reads 'Enter transaction type to be maintained'. (TTRDM-C10-AC-07; TTRDM-BR-116) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN screen state: 'B' (changes backed out); stored type code: blank WHEN the Transaction Type Maintenance screen processes these inputs THEN The information line reads 'Enter transaction type to be maintained'. (TTRDM-C10-AC-08; TTRDM-BR-117) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN screen state: 'B' (changes backed out); stored type code: 05 WHEN the Transaction Type Maintenance screen processes these inputs THEN This rule does not apply; the information line reads 'Update transaction type details shown.' (TTRDM-C10-AC-09; TTRDM-BR-117) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: TTRDM-REQ-F-092 (formatting)

**Business need (TTRDM-C10-N-04):** The system shall guide the administrator with 'Enter new transaction type details.' when adding, 'Update transaction type details shown.' when correcting or after cancelling an edit of a fetched type, and 'Enter transaction type to be maintained' otherwise.

**As built today:** When the screen state has no guidance message of its own (for example a delete blocked because child records exist), the system shall show the guidance 'Enter transaction type to be maintained'.

#### Acceptance criteria

1. When the screen state has no guidance message of its own (for example a delete blocked because child records exist), the system shall show the guidance 'Enter transaction type to be maintained'. (rules TTRDM-BR-118)
2. GIVEN key pressed: F4 to confirm delete; delete result: child records exist (SQLCODE -532) WHEN the transaction type maintenance screen processes these inputs THEN Error 'Please delete associated child records first:...' with guidance 'Enter transaction type to be maintained' (TTRDM-C10-AC-10; TTRDM-BR-118) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

## Screens and components

### Transaction type details (S-TRANTYPE-DETAIL)

Look up one transaction type by code to change its description or delete it, or add it when it is not on file. Buttons appear only when their action applies, replacing the state-dependent F4/F5/F12 keys and the two-step validate-then-save.

Prototype: `ui-reference/index.html#/S-TRANTYPE-DETAIL`. Replaces the legacy screens CTRTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Find a transaction type | form | Code lookup; the screen opens empty with focus on the code |  |  | TTRDM-REQ-F-085, TTRDM-REQ-F-086 |
| Add this transaction type | button | Opens the description for entry for the code not on file, with the hint 'Enter new transaction type details.' |  |  | TTRDM-REQ-F-089 |
| Description | text | Up to 50 letters, digits and spaces; shows the stored value when found, the entered value while editing or adding | Required: 'Transaction Desc must be supplied.'; letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.'; must differ from the stored value ignoring case and surrounding spaces, else 'No change detected with respect to database values.'. Shown under the field; nothing is saved until fixed. |  | TTRDM-REQ-F-087, TTRDM-REQ-F-088, TTRDM-REQ-F-090 |
| Cancel | button | Discards unsaved changes and shows the stored values ('Update was cancelled'); with no changes it clears the screen for a new code |  |  | TTRDM-REQ-F-091 |
| Result | message | Success ('Changes committed to database', 'Delete successful.') or error in a live region at the top of the form; after a result, the next Find starts over | Save: 'Could not lock record for update' - Changes unsuccessful, try again; 'Error updating: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'; 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'. Delete: 'Please delete associated child records first:SQLCODE' with the detail - remove the type's categories first; 'Delete failed with message:SQLCODE :' with the detail - Changes unsuccessful. |  | TTRDM-REQ-F-092 |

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
| TTRDM-BR-108 | Show no values on first entry | formatting | WHEN the screen is first entered or reset to start, THE transaction type maintenance screen SHALL show the transaction type code and description blank. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1110-1111, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1140-1170, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1176-1200 |
| TTRDM-BR-109 | Blank search key when details not fetched | formatting | WHEN the screen is redisplayed during a session and no transaction type has been fetched, THE Transaction Type Maintenance screen SHALL show an empty transaction type code so the user can enter a new search key. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1140-1148, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1176-1179, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1110-1111 |
| TTRDM-BR-110 | Show no values on first entry | formatting | WHEN changes are being edited, validated or saved, the code was not found, or a new record is being entered, THE transaction type maintenance screen SHALL show the values the user entered. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1110-1111, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1140-1170, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1176-1200 |
| TTRDM-BR-111 | Show user-entered transaction values | formatting | WHEN the screen is redisplayed during a session in states 'E', 'N', 'L', 'F' (changes made), 'X' (not found), 'R' (creating a new record) or 'C' (changes saved), THE Transaction Type Maintenance screen SHALL show the type code and description as the user last entered them. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1157-1164, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1197-1201, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:315-326 |
| TTRDM-BR-112 | Show no values on first entry | formatting | WHEN a record is shown, a delete awaits confirmation or has finished, or an update was cancelled, THE transaction type maintenance screen SHALL show the code and description as fetched from the table. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1110-1111, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1140-1170, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1176-1200 |
| TTRDM-BR-113 | Show originally fetched transaction values | formatting | WHEN the screen is redisplayed during a session in states 'S' (details shown), '9' (confirm delete), '6' (delete failed), '7' (delete done), 'B' (changes backed out) or any state not otherwise listed, THE Transaction Type Maintenance screen SHALL discard entered values and show the type code and description as fetched from the table. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1149-1156, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1165-1168, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1185-1192 |
| TTRDM-BR-114 | Prompt for new transaction type details | formatting | WHEN a new transaction type is being created (state 'R'), THE transaction type maintenance screen SHALL show the guidance message 'Enter new transaction type details.' | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1235-1236, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:157-158, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:503-508 |
| TTRDM-BR-115 | Prompt operator to edit details | formatting | WHEN entered changes have errors (state 'E'), or an update was cancelled for a record that had been fetched (state 'B' with a stored code), THE transaction type maintenance screen SHALL show the guidance 'Update transaction type details shown.' | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1221-1228, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:155-156 |
| TTRDM-BR-116 | Prompt for key after show or empty backout | formatting | WHEN the maintenance screen is redisplayed during a session and a transaction type's details are being shown (state 'S'), THE Transaction Type Maintenance screen SHALL show the information message 'Enter transaction type to be maintained'. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1210-1228, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:147-148, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1089-1095 |
| TTRDM-BR-117 | Prompt for key after show or empty backout | formatting | WHEN an update has just been cancelled (state 'B') and no stored transaction type had been fetched (stored type code blank, as when adding a new type), THE Transaction Type Maintenance screen SHALL show the information message 'Enter transaction type to be maintained'. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1210-1228, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:147-148, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1089-1095 |
| TTRDM-BR-118 | Default key prompt when no message | formatting | WHEN the screen state has no guidance message of its own (for example a delete blocked because child records exist), THE transaction type maintenance screen SHALL show the guidance 'Enter transaction type to be maintained'. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1213-1247, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:142-148, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1634-1649 |

### Worked examples

- TTRDM-BR-108: arrived from = admin menu option 6 → Code and description fields are blank; prompt 'Enter transaction type to be maintained'
- TTRDM-BR-109: key = Enter; type code entered = (blank) → The screen comes back with an empty type code field and the message 'No input received'.
- TTRDM-BR-111: screen state = 'X'; entered type code = 09 → The screen keeps '09' in the type code field with 'Press F05 to add. F12 to cancel'.
- TTRDM-BR-114: screen state = record not found ('X'); key pressed = F5 → Guidance line reads 'Enter new transaction type details.'
- TTRDM-BR-115: screen state = input errors ('E') → Guidance 'Update transaction type details shown.'
- TTRDM-BR-115: screen state = update cancelled ('B'); stored code = 01 → Guidance 'Update transaction type details shown.'
- TTRDM-BR-116: screen state = 'S' (details shown); transaction type code = 01 → The information line reads 'Enter transaction type to be maintained'.
- TTRDM-BR-117: screen state = 'B' (changes backed out); stored type code = blank → The information line reads 'Enter transaction type to be maintained'.
- TTRDM-BR-117: screen state = 'B' (changes backed out); stored type code = 05 → This rule does not apply; the information line reads 'Update transaction type details shown.'
- TTRDM-BR-118: key pressed = F4 to confirm delete; delete result = child records exist (SQLCODE -532) → Error 'Please delete associated child records first:...' with guidance 'Enter transaction type to be maintained'

## Decision tables

#### Values shown on the maintenance screen by state

| Screen state | Code and description shown | Rule |
|---|---|---|
| First entry or reset to start | Blank | TTRDM-BR-108 |
| No transaction type fetched | Empty transaction type code | TTRDM-BR-109 |
| 'E', 'N', 'L', 'F', 'X', 'R' or 'C' | As the user last entered them | TTRDM-BR-111 |
| 'S', '9', '6', '7', 'B' or any state not otherwise listed | As fetched from the table | TTRDM-BR-113 |


## Design notes

None.

## Open questions

- DEF-154: Is this intended? When a found record is displayed for editing (state 'S') the screen prompts the user to enter a transaction type instead of inviting changes; the message 'Selected transaction type shown above' is defined but never used, and the sibling account update program shows its 'update details' prompt in the same state. (Subject-matter expert) On TTRDM-BR-117.
- DEF-156: Is this intended? The blanking paragraph clears the type code output field twice and never names the description field; it is harmless only because the whole screen was already cleared, and was probably meant to clear the description too. (Subject-matter expert) On TTRDM-BR-109.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (12 in all).
