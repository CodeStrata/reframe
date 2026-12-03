# Requirements: Return to the main menu (CCRM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Credit Card Record Management · Credit Card Record Management · runs as online · risk low

## Introduction

Card operations users leave the card list and return to the main menu. The menu must open fresh, as a first entry. No exit message is shown to the user.

**User story:** As a card operations user, I want to leave the card list with PF3, so that I can go back to the main menu.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C04-N-01**: When the user exits the card list, the system shall return to the main menu, opened as a fresh entry, without showing an exit message. (restates CCRM-REQ-F-042, CCRM-REQ-F-043)

## Requirements

### Requirement 1: CCRM-REQ-F-042 (legacy interaction)

**Business need (CCRM-C04-N-01):** When the user exits the card list, the system shall return to the main menu, opened as a fresh entry, without showing an exit message.

**As built today:** When the user presses PF3 on the card list screen, the system shall transfer to the main menu program 'COMEN01C', passing the shared session data marked as a first entry from 'COCRDLIC'.

#### Acceptance criteria

1. When the user presses PF3 on the card list screen, the system shall transfer to the main menu program 'COMEN01C', passing the shared session data marked as a first entry from 'COCRDLIC'. (rules CCRM-BR-046)

### Requirement 2: CCRM-REQ-F-043 (legacy interaction)

**Business need (CCRM-C04-N-01):** When the user exits the card list, the system shall return to the main menu, opened as a fresh entry, without showing an exit message.

**As built today:** When the user presses PF3 to leave the card list, the system shall set the message 'PF03 PRESSED.EXITING', which is never displayed because the message is not passed to the main menu.

#### Acceptance criteria

1. When the user presses PF3 to leave the card list, the system shall set the message 'PF03 PRESSED.EXITING', which is never displayed because the message is not passed to the main menu. (rules CCRM-BR-047)
