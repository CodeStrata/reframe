# Feature specification: Leave transaction type maintenance

**Feature:** TTRDM-C11 · Transaction Type Reference Data Maintenance · Transaction Type Reference Maintenance

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TTRDM-C11)

As an administrator, I want F3 to save my work and take me back to where I came from, so that I can continue in the admin menu.

Lets an administrator leave transaction type maintenance with F3, saving their work and returning to the screen that opened it, or to the admin menu. It must never lose committed work on exit and must keep the user recognised as an administrator on the next screen.

**Acceptance scenarios:**


## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C11-N-01**: The system shall save the administrator's work and return them to the screen that opened transaction type maintenance, or to the admin menu when there is none, when they press F3. (restates TTRDM-REQ-F-093)
- **TTRDM-C11-N-02**: The system shall keep the user identified as an administrator (user type 'A') when they leave transaction type maintenance. (restates TTRDM-REQ-F-094)

## Requirements

### Functional requirements

- **TTRDM-REQ-F-093** (legacy interaction): The system shall save the administrator's work and return them to the screen that opened transaction type maintenance, or to the admin menu when there is none, when they press F3. *As built today:* When F3 is pressed, the system shall commit the work and transfer control to the program recorded as the caller, or to the admin menu COADM01C (transaction CA00) when no caller is recorded, naming COTRTUPC/CTTU as the program it came from. Rules: TTRDM-BR-119.
- **TTRDM-REQ-F-094** (legacy interaction): The system shall keep the user identified as an administrator (user type 'A') when they leave transaction type maintenance. *As built today:* When F3 is pressed, the system shall mark the user as an administrator (user type 'A') in the data handed to the next program. Rules: TTRDM-BR-120.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-119 | Exit returns to the calling program or the admin menu | legacy interaction | WHEN F3 is pressed, THE Transaction Type Maintenance screen SHALL commit the work (SYNCPOINT) and transfer control to the program recorded as the caller, or to the admin menu COADM01C (transaction CA00) when no caller is recorded, naming COTRTUPC/CTTU as the program it came from. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:429-460, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:366-374, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:209-212, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:630-652 |
| TTRDM-BR-120 | Exit returns to the calling program or the admin menu | legacy interaction | WHEN F3 is pressed, THE Transaction Type Maintenance screen SHALL mark the user as an administrator (user type 'A') in the data handed to the next program. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:429-460, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:366-374, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:209-212, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:630-652 |

### Key entities

- CSMSG02Y (file record)
- TRANSACTION_TYPE (table)
- TRANSACTION_TYPE_CATEGORY (table)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSSETATY (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CSUTLDWY (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- DEF-196: Is this intended? The exit logic is written to return to the calling program, but the program wipes the caller details on first entry, so a user who came from the transaction type list is sent to the admin menu instead of back to the list. (Subject-matter expert) On TTRDM-BR-120.

### Decision table gaps

None.
