# Feature specification: Leave the card update screen

**Feature:** CCRM-C09 · Credit Card Record Management · Credit Card Record Management

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CCRM-C09)

As a card operations user, I want to leave the card update screen and return to where I came from, so that I can carry on with my work once I have finished with a card.

Card operations users leave the card update screen and go back to where they came from: the card list, the calling screen, or the main menu. After a save has finished or failed, a user who came from the card list goes back to it on their next key. The card list must not keep the card that was selected.

**Acceptance scenarios:**

1. **Given** previous screen: 'COCRDLI'; selected account: 00000000001, **when** the Card Update function processes these inputs, **then** Account and card number are set to zeros before returning (CCRM-C09-AC-01)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C09-N-01**: When the user exits the card update screen, the system shall finish any pending work and return to the screen the user came from, or to the main menu when there is none. (restates CCRM-REQ-F-097)
- **CCRM-C09-N-02**: When the user came from the card list and the save has completed or failed, the system shall return to the card list on the user's next action without requiring exit. (restates CCRM-REQ-F-098)
- **CCRM-C09-N-03**: When returning to the card list, the system shall clear the selected account and card so the list does not keep the selection. (restates CCRM-REQ-F-099)

## Requirements

### Functional requirements

- **CCRM-REQ-F-097** (legacy interaction): When the user exits the card update screen, the system shall finish any pending work and return to the screen the user came from, or to the main menu when there is none. *As built today:* When the user presses PF3 on the card update screen, the system shall commit any pending work and return to the program the user came from, or to the main menu ('COMEN01C') when there is no calling program. Rules: CCRM-BR-118.
- **CCRM-REQ-F-098** (legacy interaction): When the user came from the card list and the save has completed or failed, the system shall return to the card list on the user's next action without requiring exit. *As built today:* When the user reached the card update screen from the card list ('COCRDLIC') and the update has been committed ('C') or has failed ('L' or 'F'), the system shall, on the user's next key, commit pending work and return to the card list without needing PF3. Rules: CCRM-BR-119.
- **CCRM-REQ-F-099** (design note): When returning to the card list, the system shall clear the selected account and card so the list does not keep the selection. *As built today:* When the card update screen is left while the previous screen was the card list ('COCRDLI'), the system shall clear the selected account and card number before returning, so the list does not keep the selection. Rules: CCRM-BR-120.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CCRM-BR-118 | Exit navigation returns to the caller or the main menu | legacy interaction | WHEN the user presses PF3 on the card update screen, THE Card Update function SHALL commit any pending work and return to the program the user came from, or to the main menu ('COMEN01C') when there is no calling program. | medium | app/cbl/COCRDUPC.cbl:435-476, app/cbl/COCRDUPC.cbl:227-241, app/cbl/COCRDLIC.cbl:550-552 |
| CCRM-BR-119 | Exit navigation returns to the caller or the main menu | legacy interaction | WHEN the user reached the card update screen from the card list ('COCRDLIC') and the update has been committed ('C') or has failed ('L' or 'F'), THE Card Update function SHALL, on the user's next key, commit pending work and return to the card list without needing PF3. | medium | app/cbl/COCRDUPC.cbl:435-476, app/cbl/COCRDUPC.cbl:227-241, app/cbl/COCRDLIC.cbl:550-552 |
| CCRM-BR-120 | Exit navigation returns to the caller or the main menu | design note | WHEN the card update screen is left while the previous screen was the card list ('COCRDLI'), THE Card Update function SHALL clear the selected account and card number before returning, so the list does not keep the selection. | medium | app/cbl/COCRDUPC.cbl:435-476, app/cbl/COCRDUPC.cbl:227-241, app/cbl/COCRDLIC.cbl:550-552 |

### Key entities

- CSMSG02Y (file record)
- CVACT02Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CVCRD01Y (working storage)
- CVCUS01Y (working storage)

### Needs clarification

- SME-108: When the operator leaves the card detail or card update screen, the user type is reset to regular user. Is this intended, or should the signed-on user's type (for example admin) be kept? (Security and access control) On CCRM-BR-120.

### Decision table gaps

None.
