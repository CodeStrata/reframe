# Requirements: Leave transaction type maintenance (TTRDM-C11)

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
