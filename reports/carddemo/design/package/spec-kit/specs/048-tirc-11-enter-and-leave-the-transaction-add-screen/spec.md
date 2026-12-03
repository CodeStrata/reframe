# Feature specification: Enter and leave the Transaction Add screen

**Feature:** TIRC-C11 · Transaction Inquiry Reporting and Consolidation · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TIRC-C11)

As a signed-on user, I want to open the Transaction Add screen and move back to where I came from, so that I can add transactions within a signed-on session.

Signed-on users open the Transaction Add screen to an empty form and leave it back to where they came from. Only signed-on users may reach the screen.

**Acceptance scenarios:**

1. **Given** Session data: none (transaction CT02 typed directly), **when** the Transaction Add screen processes these inputs, **then** Control passes to sign-on COSGN00C (TIRC-C11-AC-01)
2. **Given** Menu option: 8 'Transaction Add', **when** the Transaction Add screen processes these inputs, **then** An empty Transaction Add screen is shown with the cursor on Account ID (TIRC-C11-AC-02)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TIRC-C11-N-01**: The system shall let only signed-on users add transactions, sending anyone else to sign on. (restates TIRC-REQ-F-118)
- **TIRC-C11-N-02**: The system shall open the Transaction Add screen with an empty form ready for the account ID. (restates TIRC-REQ-F-119)
- **TIRC-C11-N-03**: The system shall return the user to the screen they came from, or the main menu, when they leave, and shall answer unsupported keys with 'Invalid key pressed. Please see below...'. (restates TIRC-REQ-F-120, TIRC-REQ-F-121)

## Requirements

### Functional requirements

- **TIRC-REQ-F-118** (business rule): The system shall let only signed-on users add transactions, sending anyone else to sign on. *As built today:* When the Transaction Add program is started without any session data, the system shall transfer to the sign-on screen (COSGN00C). Rules: TIRC-BR-117.
- **TIRC-REQ-F-119** (formatting): The system shall open the Transaction Add screen with an empty form ready for the account ID. *As built today:* When the Transaction Add screen is opened from another screen, the system shall display an empty entry screen with the cursor on the account ID. Rules: TIRC-BR-118.
- **TIRC-REQ-F-120** (legacy interaction): The system shall return the user to the screen they came from, or the main menu, when they leave, and shall answer unsupported keys with 'Invalid key pressed. Please see below...'. *As built today:* When the user presses PF3 on the Transaction Add screen, the system shall transfer to the program that called it, or to the main menu (COMEN01C) when no calling program is recorded, passing itself (COTRN02C, transaction CT02) as the origin. Rules: TIRC-BR-119.
- **TIRC-REQ-F-121** (legacy interaction): The system shall return the user to the screen they came from, or the main menu, when they leave, and shall answer unsupported keys with 'Invalid key pressed. Please see below...'. *As built today:* If the user presses a key other than Enter, PF3, PF4 or PF5 on the Transaction Add screen, then the system shall redisplay the screen with 'Invalid key pressed. Please see below...'. Rules: TIRC-BR-120.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TIRC-BR-117 | Screen navigation and session entry rules | business rule | WHEN the Transaction Add program is started without any session data, THE Transaction Add screen SHALL transfer to the sign-on screen (COSGN00C). | medium | app/cbl/COTRN02C.cbl:115-159, app/cbl/COTRN02C.cbl:500-511, app/cpy/CSMSG01Y.cpy:20-21 |
| TIRC-BR-118 | Handle first entry and prefill card | formatting | WHEN the Transaction Add screen is opened from another screen, THE Transaction Add screen SHALL display an empty entry screen with the cursor on the account ID. | medium | app/cbl/COTRN02C.cbl:115-130, app/cbl/COTRN02C.cbl:71-80, app/cbl/COMEN01C.cbl:183-187 |
| TIRC-BR-119 | Screen navigation and session entry rules | legacy interaction | WHEN the user presses PF3 on the Transaction Add screen, THE Transaction Add screen SHALL transfer to the program that called it, or to the main menu (COMEN01C) when no calling program is recorded, passing itself (COTRN02C, transaction CT02) as the origin. | medium | app/cbl/COTRN02C.cbl:115-159, app/cbl/COTRN02C.cbl:500-511, app/cpy/CSMSG01Y.cpy:20-21 |
| TIRC-BR-120 | Screen navigation and session entry rules | legacy interaction | WHEN the user presses a key other than Enter, PF3, PF4 or PF5 on the Transaction Add screen, THE Transaction Add screen SHALL redisplay with 'Invalid key pressed. Please see below...'. | medium | app/cbl/COTRN02C.cbl:115-159, app/cbl/COTRN02C.cbl:500-511, app/cpy/CSMSG01Y.cpy:20-21 |

### Key entities

- CVACT03Y (file record)
- CVTRA05Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CVACT01Y (working storage)

### Needs clarification

- SME-168: On the add-transaction screen, what should the exit key (PF3) do? (Business analyst) On TIRC-BR-118.
- SME-169: On the add-transaction screen, what should happen when someone opens it directly, with no information passed in from a previous screen? (Business analyst) On TIRC-BR-118.
- SME-174: When the add-transaction screen first opens, the selected transaction ID is put into the Card Number field. Is that meant to pre-fill a card number, or is it a defect? (Card operations SME) On TIRC-BR-120.
- DEF-128: Is this intended? The program fills in the card number from a pre-selected value and processes the entry at once, but no program in the source passes that value, so this path cannot run. (Subject-matter expert) On TIRC-BR-118.

### Decision table gaps

- Transaction Add key handling: PF4 is accepted as a valid key but no rule says what it does on the Transaction Add screen.
- Transaction Add key handling: PF5 is accepted as a valid key but no rule says what it does on the Transaction Add screen.
