# Feature specification: Start over after an update

**Feature:** CCRM-C13 · Credit Card Record Management · Credit Card Record Management

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CCRM-C13)

As a card operations user, I want the screen to reset after an update is committed or fails, so that I can start a new search or go back to the card list I came from.

Once a card update has been saved or has failed, the Update card screen resets so the card operations user can start the next piece of work cleanly. Users who came from the card list go back to the card list, and everyone else is asked for a new account and card number. The screen must never carry the previous account and card numbers into the next interaction, because a later change could then land on the wrong card.

**Acceptance scenarios:**

1. **Given** State: 'C'; Came from: main menu option 5; Key pressed: Enter, **when** the Card Update screen processes these inputs, **then** Account and card fields are cleared and the user is asked to enter new search keys. (CCRM-C13-AC-01)
2. **Given** State: 'C'; Came from: card list screen; Key pressed: Enter, **when** the Card Update screen processes these inputs, **then** The user is returned to the card list program. (CCRM-C13-AC-02)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C13-N-01**: The system shall, after a card update has been saved or has failed, clear the account and card numbers on the next interaction and ask a user who did not come from the card list for new search keys. (restates CCRM-REQ-F-118)
- **CCRM-C13-N-02**: The system shall, after a card update has been saved or has failed, clear the account and card numbers on the next interaction and return a user who came from the card list to that list. (restates CCRM-REQ-F-119)

## Requirements

### Functional requirements

- **CCRM-REQ-F-118** (business rule): The system shall, after a card update has been saved or has failed, clear the account and card numbers on the next interaction and ask a user who did not come from the card list for new search keys. *As built today:* When an update has been committed ('C') or has failed ('L' or 'F') and the user did not come from the card list screen, the system shall on the next interaction clear the account and card numbers and ask for fresh search keys. Rules: CCRM-BR-140.
- **CCRM-REQ-F-119** (business rule): The system shall, after a card update has been saved or has failed, clear the account and card numbers on the next interaction and return a user who came from the card list to that list. *As built today:* When an update has been committed ('C') or has failed ('L' or 'F') and the user came from the card list screen, the system shall on the next interaction clear the account and card numbers and return the user to the card list. Rules: CCRM-BR-141.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CCRM-BR-140 | Restart search after completed or failed update | business rule | WHEN an update has been committed ('C') or has failed ('L' or 'F') and the user did not come from the card list screen, THE Card Update screen SHALL on the next interaction clear the account and card numbers and ask for fresh search keys. | high | app/cbl/COCRDUPC.cbl:276-290, app/cbl/COCRDUPC.cbl:413-419, app/cbl/COCRDUPC.cbl:434-475, app/cbl/COCRDUPC.cbl:517-528 |
| CCRM-BR-141 | Restart search after completed or failed update | business rule | WHEN an update has been committed ('C') or has failed ('L' or 'F') and the user came from the card list screen, THE Card Update screen SHALL on the next interaction clear the account and card numbers and return the user to the card list. | high | app/cbl/COCRDUPC.cbl:276-290, app/cbl/COCRDUPC.cbl:413-419, app/cbl/COCRDUPC.cbl:434-475, app/cbl/COCRDUPC.cbl:517-528 |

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

- SME-109: On the card update screen, should the operator be allowed to change the card's expiry day? (Card operations business owner) On CCRM-BR-141.
- SME-110: When the card update process reaches a state it does not recognise, what should the operator see, what diagnostic details should be recorded, and how should the system recover? (Application architecture) On CCRM-BR-141.
- SME-111: When a card update finds that someone else changed the card in the meantime, should the screen show the newly stored values or the operator's own entries? Which message should take priority? (Card operations business owner) On CCRM-BR-141.
- DEF-080: Is this intended? The decision paragraph has a branch for the committed state ('C') that resets the screen to show details and clears the account and card when there is no calling transaction, but it can never run: the main routine always handles 'C' (and 'L'/'F') before the decision paragraph is performed. (Subject-matter expert) On CCRM-BR-140, CCRM-BR-141.

### Decision table gaps

None.
