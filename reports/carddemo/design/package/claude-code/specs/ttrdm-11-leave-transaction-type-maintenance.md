# Leave transaction type maintenance (TTRDM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Type Reference Maintenance · Transaction Type Reference Data Maintenance · runs as online · risk high

## Introduction

Lets an administrator leave transaction type maintenance with F3, saving their work and returning to the screen that opened it, or to the admin menu. It must never lose committed work on exit and must keep the user recognised as an administrator on the next screen.

**User story:** As an administrator, I want F3 to save my work and take me back to where I came from, so that I can continue in the admin menu.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C11-N-01**: The system shall save the administrator's work and return them to the screen that opened transaction type maintenance, or to the admin menu when there is none, when they press F3. (restates TTRDM-REQ-F-093)
- **TTRDM-C11-N-02**: The system shall keep the user identified as an administrator (user type 'A') when they leave transaction type maintenance. (restates TTRDM-REQ-F-094)

## Requirements

### Requirement 1: TTRDM-REQ-F-093 (legacy interaction)

**Business need (TTRDM-C11-N-01):** The system shall save the administrator's work and return them to the screen that opened transaction type maintenance, or to the admin menu when there is none, when they press F3.

**As built today:** When F3 is pressed, the system shall commit the work and transfer control to the program recorded as the caller, or to the admin menu COADM01C (transaction CA00) when no caller is recorded, naming COTRTUPC/CTTU as the program it came from.

#### Acceptance criteria

1. When F3 is pressed, the system shall commit the work and transfer control to the program recorded as the caller, or to the admin menu COADM01C (transaction CA00) when no caller is recorded, naming COTRTUPC/CTTU as the program it came from. (rules TTRDM-BR-119)

### Requirement 2: TTRDM-REQ-F-094 (legacy interaction)

**Business need (TTRDM-C11-N-02):** The system shall keep the user identified as an administrator (user type 'A') when they leave transaction type maintenance.

**As built today:** When F3 is pressed, the system shall mark the user as an administrator (user type 'A') in the data handed to the next program.

#### Acceptance criteria

1. When F3 is pressed, the system shall mark the user as an administrator (user type 'A') in the data handed to the next program. (rules TTRDM-BR-120)

## Screens and components

### Application header and navigation (S-APP-SHELL)

New shared frame shown once around every screen: the application title, today's date and time, the signed-on user and the main navigation. Replaces the transaction, program, title, date and time fields every legacy screen repeated and the F3 return to the main menu.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Admin menu | link | Returns to the administration menu, keeping the administrator role; nothing unsaved is applied |  |  | TTRDM-REQ-F-093, TTRDM-REQ-F-094 |

Also in its journeys, with nothing of this capability: Transaction types (S-TRANTYPE-LIST), Transaction type details (S-TRANTYPE-DETAIL).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TTRDM-BR-119 Exit returns to the calling program or the admin menu: session plumbing.
- TTRDM-BR-120 Exit returns to the calling program or the admin menu: session plumbing.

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
| TTRDM-BR-119 | Exit returns to the calling program or the admin menu | legacy interaction | WHEN F3 is pressed, THE Transaction Type Maintenance screen SHALL commit the work (SYNCPOINT) and transfer control to the program recorded as the caller, or to the admin menu COADM01C (transaction CA00) when no caller is recorded, naming COTRTUPC/CTTU as the program it came from. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:429-460, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:366-374, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:209-212, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:630-652 |
| TTRDM-BR-120 | Exit returns to the calling program or the admin menu | legacy interaction | WHEN F3 is pressed, THE Transaction Type Maintenance screen SHALL mark the user as an administrator (user type 'A') in the data handed to the next program. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:429-460, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:366-374, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:209-212, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:630-652 |

### Worked examples

- TTRDM-BR-119: key = F3; recorded caller = (blank) → Work is committed and control passes to COADM01C with transaction CA00.
- TTRDM-BR-120: key = F3 → The next program receives user type 'A'.

## Decision tables

None.

## Design notes

None.

## Open questions

- DEF-196: Is this intended? The exit logic is written to return to the calling program, but the program wipes the caller details on first entry, so a user who came from the transaction type list is sent to the admin menu instead of back to the list. (Subject-matter expert) On TTRDM-BR-120.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (0 in all).
