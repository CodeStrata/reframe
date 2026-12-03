# Find a transaction type to maintain (TTRDM-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Type Reference Maintenance · Transaction Type Reference Data Maintenance · runs as online · risk low

## Introduction

Lets an administrator enter a transaction type code and see that type's stored details, ready for maintenance, or be offered to add it when it does not exist. It must reject a missing, non-numeric or zero code with a clear message, and must remember the stored values so later changes and deletes act on what was actually found.

**User story:** As an administrator, I want to enter a transaction type code and see its stored details, so that I can choose the transaction type I need to maintain.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C12-N-01**: The system shall open transaction type maintenance on an empty search screen asking 'Enter transaction type to be maintained', with only the code open for entry, until a type has been fetched. (restates TTRDM-REQ-F-095, TTRDM-REQ-F-096)
- **TTRDM-C12-N-02**: The system shall accept a transaction type code only when it is supplied, numeric and not zero, rejecting it with 'Tran Type code must be supplied.', 'Tran Type code must be numeric.' or 'Tran Type code must not be zero.' (only the first message when several apply), and treat '*' or blank as not supplied. (restates TTRDM-REQ-F-097, TTRDM-REQ-F-098, TTRDM-REQ-F-099, TTRDM-REQ-F-100, TTRDM-REQ-F-102)
- **TTRDM-C12-N-03**: The system shall look up a valid code as a two-digit code with a leading zero and show the stored type and description for maintenance, keeping them as the originals for detecting changes and deleting. (restates TTRDM-REQ-F-101, TTRDM-REQ-F-103, TTRDM-REQ-F-104)
- **TTRDM-C12-N-04**: The system shall tell the administrator 'No record found for this key in database' and 'Press F05 to add. F12 to cancel' when the code does not exist, and report a failed lookup as 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with the error code and text. (restates TTRDM-REQ-F-105, TTRDM-REQ-F-106)

## Requirements

### Requirement 1: TTRDM-REQ-F-095 (formatting)

**Business need (TTRDM-C12-N-01):** The system shall open transaction type maintenance on an empty search screen asking 'Enter transaction type to be maintained', with only the code open for entry, until a type has been fetched.

**As built today:** When the program is started with no saved context, or is entered fresh from the admin menu (COADM01C) or the transaction type list (COTRTLIC), the system shall clear any saved context, show an empty search screen with only the transaction type code open for entry, and prompt 'Enter transaction type to be maintained'.

#### Acceptance criteria

1. When the program is started with no saved context, or is entered fresh from the admin menu (COADM01C) or the transaction type list (COTRTLIC), the system shall clear any saved context, show an empty search screen with only the transaction type code open for entry, and prompt 'Enter transaction type to be maintained'. (rules TTRDM-BR-121)
2. GIVEN Coming from: COADM01C (admin menu option 6) WHEN the Transaction Type Maintenance screen processes these inputs THEN Empty search screen, only the code field editable, message 'Enter transaction type to be maintained'. (TTRDM-C12-AC-01; TTRDM-BR-121) *Legacy interaction: clear, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Coming from: COTRTLIC; First time in: yes WHEN the Transaction Type Maintenance screen processes these inputs THEN Saved context cleared; search screen with 'Enter transaction type to be maintained'. (TTRDM-C12-AC-02; TTRDM-BR-121) *Legacy interaction: clear, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: TTRDM-REQ-F-096 (formatting)

**Business need (TTRDM-C12-N-01):** The system shall open transaction type maintenance on an empty search screen asking 'Enter transaction type to be maintained', with only the code open for entry, until a type has been fetched.

**As built today:** While no transaction type has been fetched yet (state blank) or the code entered was invalid (state 'K'), the system shall show the prompt 'Enter transaction type to be maintained' and keep only the code field open for entry.

#### Acceptance criteria

1. While no transaction type has been fetched yet (state blank) or the code entered was invalid (state 'K'), the system shall show the prompt 'Enter transaction type to be maintained' and keep only the code field open for entry. (rules TTRDM-BR-122)
2. GIVEN No transaction type has been fetched yet (state blank) WHEN The maintenance screen is shown THEN The prompt 'Enter transaction type to be maintained' is shown and only the transaction type code field is open for entry (TTRDM-C12-AC-09; TTRDM-BR-122)
3. GIVEN The code entered was invalid (state 'K') WHEN The maintenance screen is shown THEN The prompt 'Enter transaction type to be maintained' is shown and only the code field is open for entry (TTRDM-C12-AC-10; TTRDM-BR-122)

### Requirement 3: TTRDM-REQ-F-097 (design note)

**Business need (TTRDM-C12-N-02):** The system shall accept a transaction type code only when it is supplied, numeric and not zero, rejecting it with 'Tran Type code must be supplied.', 'Tran Type code must be numeric.' or 'Tran Type code must not be zero.' (only the first message when several apply), and treat '*' or blank as not supplied.

**As built today:** When the administrator enters '*' or leaves the transaction type code blank, the system shall treat the code as not supplied, and shall take any other entry with leading and trailing spaces removed.

#### Acceptance criteria

1. When the administrator enters '*' or leaves the transaction type code blank, the system shall treat the code as not supplied, and shall take any other entry with leading and trailing spaces removed. (rules TTRDM-BR-123)
2. GIVEN Transaction type code entered: '*' WHEN the transaction type maintenance screen processes these inputs THEN The code is treated as not supplied. (TTRDM-C12-AC-03; TTRDM-BR-123)
3. GIVEN Transaction type code entered: ' 5' WHEN the transaction type maintenance screen processes these inputs THEN The code is taken as '5'. (TTRDM-C12-AC-04; TTRDM-BR-123)

### Requirement 4: TTRDM-REQ-F-098 (business rule)

**Business need (TTRDM-C12-N-02):** The system shall accept a transaction type code only when it is supplied, numeric and not zero, rejecting it with 'Tran Type code must be supplied.', 'Tran Type code must be numeric.' or 'Tran Type code must not be zero.' (only the first message when several apply), and treat '*' or blank as not supplied.

**As built today:** While the screen is waiting for a search key (not creating a new record or awaiting confirmation of a save), when the transaction type code is not supplied, the system shall show 'Tran Type code must be supplied.', show '*' in red in the code field and ask again for a search key.

#### Acceptance criteria

1. While the screen is waiting for a search key (not creating a new record or awaiting confirmation of a save), when the transaction type code is not supplied, the system shall show 'Tran Type code must be supplied.', show '*' in red in the code field and ask again for a search key. (rules TTRDM-BR-124)
2. GIVEN The screen is waiting for a search key and the administrator leaves the code blank WHEN The screen is submitted THEN 'Tran Type code must be supplied.' is shown, the code field shows '*' in red, and the screen asks again for a search key (TTRDM-C12-AC-11; TTRDM-BR-124)

### Requirement 5: TTRDM-REQ-F-099 (business rule)

**Business need (TTRDM-C12-N-02):** The system shall accept a transaction type code only when it is supplied, numeric and not zero, rejecting it with 'Tran Type code must be supplied.', 'Tran Type code must be numeric.' or 'Tran Type code must not be zero.' (only the first message when several apply), and treat '*' or blank as not supplied.

**As built today:** While the screen is waiting for a search key, if the transaction type code supplied is not a number, then the system shall show 'Tran Type code must be numeric.', show the code in red and ask again for a search key without looking up a record.

#### Acceptance criteria

1. While the screen is waiting for a search key, if the transaction type code supplied is not a number, then the system shall show 'Tran Type code must be numeric.', show the code in red and ask again for a search key without looking up a record. (rules TTRDM-BR-125)
2. GIVEN The screen is waiting for a search key and the administrator enters 'AB' WHEN The screen is submitted THEN 'Tran Type code must be numeric.' is shown, the code is shown in red, no record is looked up, and the screen asks again for a search key (TTRDM-C12-AC-12; TTRDM-BR-125)

### Requirement 6: TTRDM-REQ-F-100 (business rule)

**Business need (TTRDM-C12-N-02):** The system shall accept a transaction type code only when it is supplied, numeric and not zero, rejecting it with 'Tran Type code must be supplied.', 'Tran Type code must be numeric.' or 'Tran Type code must not be zero.' (only the first message when several apply), and treat '*' or blank as not supplied.

**As built today:** While the screen is waiting for a search key, if the transaction type code supplied is a number equal to zero, then the system shall show 'Tran Type code must not be zero.', show the code in red and ask again for a search key without looking up a record.

#### Acceptance criteria

1. While the screen is waiting for a search key, if the transaction type code supplied is a number equal to zero, then the system shall show 'Tran Type code must not be zero.', show the code in red and ask again for a search key without looking up a record. (rules TTRDM-BR-126)
2. GIVEN The screen is waiting for a search key and the administrator enters '00' WHEN The screen is submitted THEN 'Tran Type code must not be zero.' is shown, the code is shown in red, no record is looked up, and the screen asks again for a search key (TTRDM-C12-AC-13; TTRDM-BR-126)

### Requirement 7: TTRDM-REQ-F-101 (business rule)

**Business need (TTRDM-C12-N-03):** The system shall look up a valid code as a two-digit code with a leading zero and show the stored type and description for maintenance, keeping them as the originals for detecting changes and deleting.

**As built today:** When the transaction type code supplied is a non-zero number, the system shall accept it, convert it to two digits padded with a leading zero, and use that value to look up the transaction type.

#### Acceptance criteria

1. When the transaction type code supplied is a non-zero number, the system shall accept it, convert it to two digits padded with a leading zero, and use that value to look up the transaction type. (rules TTRDM-BR-127)
2. GIVEN Transaction type code entered: '5' WHEN the transaction type maintenance screen processes these inputs THEN The code becomes '05' and transaction type '05' is looked up. (TTRDM-C12-AC-05; TTRDM-BR-127)
3. GIVEN Transaction type code entered: '12' WHEN the transaction type maintenance screen processes these inputs THEN The code stays '12' and transaction type '12' is looked up. (TTRDM-C12-AC-06; TTRDM-BR-127)

### Requirement 8: TTRDM-REQ-F-102 (formatting)

**Business need (TTRDM-C12-N-02):** The system shall accept a transaction type code only when it is supplied, numeric and not zero, rejecting it with 'Tran Type code must be supplied.', 'Tran Type code must be numeric.' or 'Tran Type code must not be zero.' (only the first message when several apply), and treat '*' or blank as not supplied.

**As built today:** When more than one check fails in the same entry, the system shall show only the first message produced and shall not replace it with a later one.

#### Acceptance criteria

1. When more than one check fails in the same entry, the system shall show only the first message produced and shall not replace it with a later one. (rules TTRDM-BR-128)
2. GIVEN An entry fails the code check with 'Tran Type code must be numeric.' and a later check in the same entry also fails WHEN The screen is submitted THEN Only 'Tran Type code must be numeric.' is shown; the later message does not replace it (TTRDM-C12-AC-14; TTRDM-BR-128)

### Requirement 9: TTRDM-REQ-F-103 (business rule)

**Business need (TTRDM-C12-N-03):** The system shall look up a valid code as a two-digit code with a leading zero and show the stored type and description for maintenance, keeping them as the originals for detecting changes and deleting.

**As built today:** When the administrator submits a valid transaction type code, the system shall look the code up in the transaction type table (CARDDEMO.TRANSACTION_TYPE) and, when found, show its type and description for editing (state 'S').

#### Acceptance criteria

1. When the administrator submits a valid transaction type code, the system shall look the code up in the transaction type table (CARDDEMO.TRANSACTION_TYPE) and, when found, show its type and description for editing (state 'S'). (rules TTRDM-BR-129)
2. GIVEN Type '01' exists with description 'Purchase' WHEN The administrator submits the code '1' THEN Type '01' is looked up and its code and description 'Purchase' are shown for editing (state 'S') (TTRDM-C12-AC-15; TTRDM-BR-129)

### Requirement 10: TTRDM-REQ-F-104 (design note)

**Business need (TTRDM-C12-N-03):** The system shall look up a valid code as a two-digit code with a leading zero and show the stored type and description for maintenance, keeping them as the originals for detecting changes and deleting.

**As built today:** When a transaction type is found, the system shall keep the stored code and description as the original values used later to detect changes and to delete, and when it is not found the system shall leave the original values blank.

#### Acceptance criteria

1. When a transaction type is found, the system shall keep the stored code and description as the original values used later to detect changes and to delete, and when it is not found the system shall leave the original values blank. (rules TTRDM-BR-130)
2. GIVEN Transaction type entered: 42; Table holds type 42: no WHEN the transaction type maintenance processes these inputs THEN Original values stay blank. (TTRDM-C12-AC-07; TTRDM-BR-130)

### Requirement 11: TTRDM-REQ-F-105 (business rule)

**Business need (TTRDM-C12-N-04):** The system shall tell the administrator 'No record found for this key in database' and 'Press F05 to add. F12 to cancel' when the code does not exist, and report a failed lookup as 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with the error code and text.

**As built today:** When the searched transaction type code is not in the table, the system shall show 'No record found for this key in database' and the prompt 'Press F05 to add. F12 to cancel' (state 'X').

#### Acceptance criteria

1. When the searched transaction type code is not in the table, the system shall show 'No record found for this key in database' and the prompt 'Press F05 to add. F12 to cancel' (state 'X'). (rules TTRDM-BR-131)
2. GIVEN Transaction type entered: 42; Table holds type 42: no WHEN the transaction type maintenance processes these inputs THEN Message 'No record found for this key in database' with prompt 'Press F05 to add. F12 to cancel'. (TTRDM-C12-AC-08; TTRDM-BR-131) *Legacy interaction: F05, F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 12: TTRDM-REQ-F-106 (error handling)

**Business need (TTRDM-C12-N-04):** The system shall tell the administrator 'No record found for this key in database' and 'Press F05 to add. F12 to cancel' when the code does not exist, and report a failed lookup as 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with the error code and text.

**As built today:** If reading the transaction type table fails with a database error, then the system shall show 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' followed by the error code and text, and treat the type as not found (state 'X').

#### Acceptance criteria

1. If reading the transaction type table fails with a database error, then the system shall show 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' followed by the error code and text, and treat the type as not found (state 'X'). (rules TTRDM-BR-132)
2. GIVEN Reading the transaction type table fails with a database error WHEN The administrator submits a valid code THEN 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' followed by the error code and text is shown and the type is treated as not found (state 'X') (TTRDM-C12-AC-16; TTRDM-BR-132)

## Screens and components

### Transaction type details (S-TRANTYPE-DETAIL)

Look up one transaction type by code to change its description or delete it, or add it when it is not on file. Buttons appear only when their action applies, replacing the state-dependent F4/F5/F12 keys and the two-step validate-then-save.

Prototype: `ui-reference/index.html#/S-TRANTYPE-DETAIL`. Replaces the legacy screens CTRTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Find a transaction type | form | Code lookup; the screen opens empty with focus on the code |  |  | TTRDM-REQ-F-095 |
| Transaction type code | text | 1-2 digit code, padded to 2 digits (7 becomes 07); read-only once a type is found | Required: 'Tran Type code must be supplied.'; digits only: 'Tran Type code must be numeric.'; not zero: 'Tran Type code must not be zero.' Shown under the field with the field marked in error; only the first failing check is shown. |  | TTRDM-REQ-F-097, TTRDM-REQ-F-098, TTRDM-REQ-F-099, TTRDM-REQ-F-100, TTRDM-REQ-F-101, TTRDM-REQ-F-102 |
| Find | button | Looks the code up and shows its description |  |  | TTRDM-REQ-F-096, TTRDM-REQ-F-103, TTRDM-REQ-F-104 |
| Not on file | message | Warning that the code is not on file, with the Add button beside it | 'No record found for this key in database' - add it or change the code; if the table cannot be read: 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with the code and text. |  | TTRDM-REQ-F-105, TTRDM-REQ-F-106 |

### Application header and navigation (S-APP-SHELL)

New shared frame shown once around every screen: the application title, today's date and time, the signed-on user and the main navigation. Replaces the transaction, program, title, date and time fields every legacy screen repeated and the F3 return to the main menu.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Find or add a transaction type | link | Opens the details screen empty, ready for a code |  | S-TRANTYPE-DETAIL | TTRDM-REQ-F-095 |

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
| TTRDM-BR-121 | Present search screen on fresh entry | formatting | WHEN the program is started with no saved context, or is entered fresh from the admin menu (COADM01C) or the transaction type list (COTRTLIC), THE Transaction Type Maintenance screen SHALL clear any saved context, show an empty search screen with only the transaction type code open for entry, and prompt 'Enter transaction type to be maintained'. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:366-374, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:429-460, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:465-478 |
| TTRDM-BR-122 | Prompt for key when not fetched or invalid | formatting | WHEN no transaction type has been fetched yet (state blank) or the code entered was invalid (state 'K'), THE Transaction Type Maintenance screen SHALL show the prompt 'Enter transaction type to be maintained' and keep only the code field open for entry. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:366-374, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:429-460, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:465-478 |
| TTRDM-BR-123 | Treat asterisk or blank as missing | design note | WHEN the administrator enters '*' or leaves the transaction type code blank, THE transaction type maintenance screen SHALL treat the code as not supplied; any other entry SHALL be taken with leading and trailing spaces removed. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:667-684, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:712-737, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:820-842, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:907-976 |
| TTRDM-BR-124 | Reject missing transaction type code | business rule | WHEN the screen is waiting for a search key (not creating a new record or awaiting confirmation of a save) and the transaction type code is not supplied, THE transaction type maintenance screen SHALL show 'Tran Type code must be supplied.', show '*' in red in the code field and ask again for a search key. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:667-684, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:712-737, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:820-842, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:907-976 |
| TTRDM-BR-125 | Reject non-numeric transaction type code | business rule | WHEN the screen is waiting for a search key and the transaction type code supplied is not a number, THE transaction type maintenance screen SHALL show 'Tran Type code must be numeric.', show the code in red and ask again for a search key without looking up a record. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:667-684, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:712-737, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:820-842, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:907-976 |
| TTRDM-BR-126 | Reject zero transaction type code | business rule | WHEN the screen is waiting for a search key and the transaction type code supplied is a number equal to zero, THE transaction type maintenance screen SHALL show 'Tran Type code must not be zero.', show the code in red and ask again for a search key without looking up a record. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:667-684, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:712-737, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:820-842, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:907-976 |
| TTRDM-BR-127 | Validate and normalize transaction type code | business rule | WHEN the transaction type code supplied is a non-zero number, THE transaction type maintenance screen SHALL accept it, convert it to two digits padded with a leading zero, and use that value to look up the transaction type. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:667-684, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:712-737, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:820-842, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:907-976 |
| TTRDM-BR-128 | Reject missing transaction type code | formatting | WHEN more than one check fails in the same entry, THE transaction type maintenance screen SHALL show only the first message produced and SHALL NOT replace it with a later one. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:667-684, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:712-737, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:820-842, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:907-976 |
| TTRDM-BR-129 | Look up requested transaction type | business rule | WHEN the administrator submits a valid transaction type code on the maintenance screen, THE transaction type maintenance SHALL look the code up in the transaction type table (CARDDEMO.TRANSACTION_TYPE) and, when found, show its type and description for editing (state 'S'). | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1447-1530, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:978-997, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:503-508, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533 |
| TTRDM-BR-130 | Keep fetched values as originals | design note | WHEN a transaction type is found, THE transaction type maintenance SHALL keep the stored code and description as the original values, used later to detect changes and to delete; when it is not found, the original values are left blank. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1447-1530, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:978-997, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:503-508, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533 |
| TTRDM-BR-131 | Offer to add missing transaction type | business rule | WHEN the searched transaction type code is not in the table, THE transaction type maintenance SHALL show 'No record found for this key in database' and the prompt 'Press F05 to add. F12 to cancel' (state 'X'). | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1447-1530, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:978-997, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:503-508, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533 |
| TTRDM-BR-132 | Retrieve transaction type record | error handling | WHEN reading the transaction type table fails with a database error, THE transaction type maintenance SHALL show 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' followed by the error code and text, and treat the type as not found (state 'X'). | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1447-1530, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:978-997, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:503-508, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533 |

### Worked examples

- TTRDM-BR-121: Coming from = COADM01C (admin menu option 6) → Empty search screen, only the code field editable, message 'Enter transaction type to be maintained'.
- TTRDM-BR-121: Coming from = COTRTLIC; First time in = yes → Saved context cleared; search screen with 'Enter transaction type to be maintained'.
- TTRDM-BR-123: Transaction type code entered = '*' → The code is treated as not supplied.
- TTRDM-BR-123: Transaction type code entered = ' 5' → The code is taken as '5'.
- TTRDM-BR-127: Transaction type code entered = '5' → The code becomes '05' and transaction type '05' is looked up.
- TTRDM-BR-127: Transaction type code entered = '12' → The code stays '12' and transaction type '12' is looked up.
- TTRDM-BR-130: Transaction type entered = 42; Table holds type 42 = no → Original values stay blank.
- TTRDM-BR-131: Transaction type entered = 42; Table holds type 42 = no → Message 'No record found for this key in database' with prompt 'Press F05 to add. F12 to cancel'.

## Decision tables

#### Transaction type code check on search

| Code supplied (not blank or '*') | Code is numeric | Code is zero | Screen response | Rule |
|---|---|---|---|---|
| No | - | - | Show 'Tran Type code must be supplied.', '*' in red, ask again for a search key | TTRDM-BR-124 |
| Yes | No | - | Show 'Tran Type code must be numeric.', code in red, no lookup | TTRDM-BR-125 |
| Yes | Yes | Yes | Show 'Tran Type code must not be zero.', code in red, no lookup | TTRDM-BR-126 |
| Yes | Yes | No | Accept, pad to two digits with a leading zero, look up the type | TTRDM-BR-127 |


## Design notes

- TTRDM-BR-123: Input normalisation for the code field: trim the entry and map '*' or blank to 'not supplied' before validation (same helper as the list's description field).
- TTRDM-BR-130: Hold the fetched code and description in the editing session as the original values (blank when not found); later change detection and the delete use these originals rather than the screen values, and can serve as an optimistic-concurrency check.

## Open questions

- SME-187: When the operator leaves the transaction type description blank or enters characters that are not allowed, the legacy screen flags the error but shows no message. Should the new system show a message specific to the description, and if so, what should it say? (Business analyst) On TTRDM-BR-123, TTRDM-BR-126, TTRDM-BR-127, TTRDM-BR-128.
- SME-188: The transaction type maintenance screen stops with a termination message when it finds itself in a state it does not expect. Which states count as unexpected, and what should the operator be told when this happens? (Application owner) On TTRDM-BR-123, TTRDM-BR-126, TTRDM-BR-127, TTRDM-BR-128.
- DEF-038: Is this intended? For an invalid code, the invalid-search-keys state ('K') is set and then immediately overwritten by not-fetched in the same field, so the 'K' branches later in the program never run from this path. Separately, the numeric check uses TEST-NUMVAL, so signed or decimal entries such as '-5' or '1.5' pass the check and are truncated into an unsigned two-digit code ('05', '01'). (Subject-matter expert) On TTRDM-BR-123, TTRDM-BR-126, TTRDM-BR-127, TTRDM-BR-128.
- DEF-070: Is this intended? Before the re-read on F12 from a pending save or delete, the program sets the found flag to true (line 528), and the read never clears it. If the record has since been deleted or the read fails, the screen still goes to the show-details state. Also, a database error on a normal search leaves the screen in the not-found state, so it offers 'Press F05 to add' even though the record may exist. (Subject-matter expert) On TTRDM-BR-131, TTRDM-BR-132, TTRDM-BR-130.
- : {'code': 'SME-196', 'rules': ['TransactionTypeReferenceMaintenance/TransactionTypeReferenceDataMaintenance/id-2df774fd2a'], 'status': 'open', 'text': 'When the operator re-sends a transaction type code that was just reported as not found, should the system skip the detail checks? What exactly should happen in that case?', 'unit': 'aws:TransactionTypeReferenceMaintenance/TransactionTypeReferenceDataMaintenance/id-2df774fd2a'}

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (16 in all).
