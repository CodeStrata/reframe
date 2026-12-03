# Requirements: Leave or navigate the Update User screen (USPM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

User Security Profile Management · User Security Profile Management · runs as online · risk high

## Introduction

The Update User screen lets the administrator save and go back where they came from, cancel back to the Admin menu without saving, or be told when a key does nothing. Leaving without saving must never change the user.

**User story:** As an administrator, I want the Update User screen to respond to the keys I press, so that I can save and return, cancel back to the Admin menu, or be told when a key is not supported.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C06-N-01**: The system shall let the administrator save and return to the screen they came from (PF3), or to the Admin menu when there is none. (restates USPM-REQ-F-059)
- **USPM-C06-N-02**: The system shall let the administrator leave the Update User screen for the Admin menu without saving (PF12). (restates USPM-REQ-F-060)
- **USPM-C06-N-03**: The system shall answer any unsupported key on the Update User screen with 'Invalid key pressed. Please see below...'. (restates USPM-REQ-F-061)

## Requirements

### Requirement 1: USPM-REQ-F-059 (legacy interaction)

**Business need (USPM-C06-N-01):** The system shall let the administrator save and return to the screen they came from (PF3), or to the Admin menu when there is none.

**As built today:** When the administrator presses PF3, the system shall attempt to save the changes on the Update User screen and then return to the program that called it, or to the Admin menu (COADM01C) when no caller is recorded.

#### Acceptance criteria

1. When the administrator presses PF3, the system shall attempt to save the changes on the Update User screen and then return to the program that called it, or to the Admin menu (COADM01C) when no caller is recorded. (rules USPM-BR-061)

### Requirement 2: USPM-REQ-F-060 (legacy interaction)

**Business need (USPM-C06-N-02):** The system shall let the administrator leave the Update User screen for the Admin menu without saving (PF12).

**As built today:** When the administrator presses PF12, the system shall return from the Update User screen to the Admin menu (COADM01C) without saving.

#### Acceptance criteria

1. When the administrator presses PF12, the system shall return from the Update User screen to the Admin menu (COADM01C) without saving. (rules USPM-BR-062)

### Requirement 3: USPM-REQ-F-061 (legacy interaction)

**Business need (USPM-C06-N-03):** The system shall answer any unsupported key on the Update User screen with 'Invalid key pressed. Please see below...'.

**As built today:** If any other key is pressed on the Update User screen, then the system shall show 'Invalid key pressed. Please see below...'.

#### Acceptance criteria

1. If any other key is pressed on the Update User screen, then the system shall show 'Invalid key pressed. Please see below...'. (rules USPM-BR-063)
