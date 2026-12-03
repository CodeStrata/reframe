# Requirements: Leave the card update screen (CCRM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Credit Card Record Management · Credit Card Record Management · runs as online · risk medium

## Introduction

Card operations users leave the card update screen and go back to where they came from: the card list, the calling screen, or the main menu. After a save has finished or failed, a user who came from the card list goes back to it on their next key. The card list must not keep the card that was selected.

**User story:** As a card operations user, I want to leave the card update screen and return to where I came from, so that I can carry on with my work once I have finished with a card.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C09-N-01**: When the user exits the card update screen, the system shall finish any pending work and return to the screen the user came from, or to the main menu when there is none. (restates CCRM-REQ-F-097)
- **CCRM-C09-N-02**: When the user came from the card list and the save has completed or failed, the system shall return to the card list on the user's next action without requiring exit. (restates CCRM-REQ-F-098)
- **CCRM-C09-N-03**: When returning to the card list, the system shall clear the selected account and card so the list does not keep the selection. (restates CCRM-REQ-F-099)

## Requirements

### Requirement 1: CCRM-REQ-F-097 (legacy interaction)

**Business need (CCRM-C09-N-01):** When the user exits the card update screen, the system shall finish any pending work and return to the screen the user came from, or to the main menu when there is none.

**As built today:** When the user presses PF3 on the card update screen, the system shall commit any pending work and return to the program the user came from, or to the main menu ('COMEN01C') when there is no calling program.

#### Acceptance criteria

1. When the user presses PF3 on the card update screen, the system shall commit any pending work and return to the program the user came from, or to the main menu ('COMEN01C') when there is no calling program. (rules CCRM-BR-118)

### Requirement 2: CCRM-REQ-F-098 (legacy interaction)

**Business need (CCRM-C09-N-02):** When the user came from the card list and the save has completed or failed, the system shall return to the card list on the user's next action without requiring exit.

**As built today:** When the user reached the card update screen from the card list ('COCRDLIC') and the update has been committed ('C') or has failed ('L' or 'F'), the system shall, on the user's next key, commit pending work and return to the card list without needing PF3.

#### Acceptance criteria

1. When the user reached the card update screen from the card list ('COCRDLIC') and the update has been committed ('C') or has failed ('L' or 'F'), the system shall, on the user's next key, commit pending work and return to the card list without needing PF3. (rules CCRM-BR-119)

### Requirement 3: CCRM-REQ-F-099 (design note)

**Business need (CCRM-C09-N-03):** When returning to the card list, the system shall clear the selected account and card so the list does not keep the selection.

**As built today:** When the card update screen is left while the previous screen was the card list ('COCRDLI'), the system shall clear the selected account and card number before returning, so the list does not keep the selection.

#### Acceptance criteria

1. When the card update screen is left while the previous screen was the card list ('COCRDLI'), the system shall clear the selected account and card number before returning, so the list does not keep the selection. (rules CCRM-BR-120)
2. GIVEN previous screen: 'COCRDLI'; selected account: 00000000001 WHEN the Card Update function processes these inputs THEN Account and card number are set to zeros before returning (CCRM-C09-AC-01; CCRM-BR-120) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
