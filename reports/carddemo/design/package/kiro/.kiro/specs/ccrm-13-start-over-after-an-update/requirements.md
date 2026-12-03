# Requirements: Start over after an update (CCRM-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Credit Card Record Management · Credit Card Record Management · runs as online · risk medium

## Introduction

Once a card update has been saved or has failed, the Update card screen resets so the card operations user can start the next piece of work cleanly. Users who came from the card list go back to the card list, and everyone else is asked for a new account and card number. The screen must never carry the previous account and card numbers into the next interaction, because a later change could then land on the wrong card.

**User story:** As a card operations user, I want the screen to reset after an update is committed or fails, so that I can start a new search or go back to the card list I came from.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C13-N-01**: The system shall, after a card update has been saved or has failed, clear the account and card numbers on the next interaction and ask a user who did not come from the card list for new search keys. (restates CCRM-REQ-F-118)
- **CCRM-C13-N-02**: The system shall, after a card update has been saved or has failed, clear the account and card numbers on the next interaction and return a user who came from the card list to that list. (restates CCRM-REQ-F-119)

## Requirements

### Requirement 1: CCRM-REQ-F-118 (business rule)

**Business need (CCRM-C13-N-01):** The system shall, after a card update has been saved or has failed, clear the account and card numbers on the next interaction and ask a user who did not come from the card list for new search keys.

**As built today:** When an update has been committed ('C') or has failed ('L' or 'F') and the user did not come from the card list screen, the system shall on the next interaction clear the account and card numbers and ask for fresh search keys.

#### Acceptance criteria

1. When an update has been committed ('C') or has failed ('L' or 'F') and the user did not come from the card list screen, the system shall on the next interaction clear the account and card numbers and ask for fresh search keys. (rules CCRM-BR-140)
2. GIVEN State: 'C'; Came from: main menu option 5; Key pressed: Enter WHEN the Card Update screen processes these inputs THEN Account and card fields are cleared and the user is asked to enter new search keys. (CCRM-C13-AC-01; CCRM-BR-140) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: CCRM-REQ-F-119 (business rule)

**Business need (CCRM-C13-N-02):** The system shall, after a card update has been saved or has failed, clear the account and card numbers on the next interaction and return a user who came from the card list to that list.

**As built today:** When an update has been committed ('C') or has failed ('L' or 'F') and the user came from the card list screen, the system shall on the next interaction clear the account and card numbers and return the user to the card list.

#### Acceptance criteria

1. When an update has been committed ('C') or has failed ('L' or 'F') and the user came from the card list screen, the system shall on the next interaction clear the account and card numbers and return the user to the card list. (rules CCRM-BR-141)
2. GIVEN State: 'C'; Came from: card list screen; Key pressed: Enter WHEN the Card Update screen processes these inputs THEN The user is returned to the card list program. (CCRM-C13-AC-02; CCRM-BR-141) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
