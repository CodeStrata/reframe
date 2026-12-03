# Feature specification: Return to the main menu

**Feature:** CCRM-C04 · Credit Card Record Management · Credit Card Record Management

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CCRM-C04)

As a card operations user, I want to leave the card list with PF3, so that I can go back to the main menu.

Card operations users leave the card list and return to the main menu. The menu must open fresh, as a first entry. No exit message is shown to the user.

**Acceptance scenarios:**


## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C04-N-01**: When the user exits the card list, the system shall return to the main menu, opened as a fresh entry, without showing an exit message. (restates CCRM-REQ-F-042, CCRM-REQ-F-043)

## Requirements

### Functional requirements

- **CCRM-REQ-F-042** (legacy interaction): When the user exits the card list, the system shall return to the main menu, opened as a fresh entry, without showing an exit message. *As built today:* When the user presses PF3 on the card list screen, the system shall transfer to the main menu program 'COMEN01C', passing the shared session data marked as a first entry from 'COCRDLIC'. Rules: CCRM-BR-046.
- **CCRM-REQ-F-043** (legacy interaction): When the user exits the card list, the system shall return to the main menu, opened as a fresh entry, without showing an exit message. *As built today:* When the user presses PF3 to leave the card list, the system shall set the message 'PF03 PRESSED.EXITING', which is never displayed because the message is not passed to the main menu. Rules: CCRM-BR-047.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CCRM-BR-046 | Exit to main menu on F3 | legacy interaction | WHEN the user presses PF3 on the card list screen, THE card list SHALL transfer to the main menu program 'COMEN01C', passing the shared session data marked as a first entry from 'COCRDLIC'. | high | app/cbl/COCRDLIC.cbl:363-414, app/cbl/COCRDLIC.cbl:119-120, app/cbl/COCRDLIC.cbl:187-188, app/cpy/CSSTRPFY.cpy:38-39 |
| CCRM-BR-047 | Function key handling and exit to main menu | legacy interaction | WHEN the user presses PF3 to leave the card list, THE card list SHALL set the message 'PF03 PRESSED.EXITING', which is never displayed because the message is not passed to the main menu. | high | app/cbl/COCRDLIC.cbl:363-414, app/cbl/COCRDLIC.cbl:119-120, app/cbl/COCRDLIC.cbl:187-188, app/cpy/CSSTRPFY.cpy:38-39 |

### Key entities

- CVACT02Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- SME-095: On the card list screen, when the operator selects a single card to view ('S') or update ('U'), which screen should open next, and what information should be passed to it? (Card operations business analyst) On CCRM-BR-046.

### Decision table gaps

None.
