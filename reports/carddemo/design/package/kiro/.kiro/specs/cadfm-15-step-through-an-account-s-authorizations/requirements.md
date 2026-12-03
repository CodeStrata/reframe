# Requirements: Step through an account's authorizations (CADFM-C15)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Card Authorization Decision and Fraud Management · runs as online · risk medium

## Introduction

Lets card operations staff move from the authorization they are viewing to the next pending authorization of the same account, so they can review them one by one. It must never jump to another account's authorizations. At the last one it must say so and keep the current one on screen.

**User story:** As a card operations staff member, I want to move from the selected authorization to the next authorization under the same account, so that I can review each pending authorization in turn.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C15-N-01**: The system shall let staff move with PF8 from the authorization shown to the next pending authorization of the same account, and show that one's details. (restates CADFM-REQ-F-121)
- **CADFM-C15-N-02**: The system shall tell staff 'Already at the last Authorization...' when the account has no further authorization, and keep the current authorization on screen. (restates CADFM-REQ-F-122)
- **CADFM-C15-N-03**: The system shall report a failure to read the next authorization as ' System error while reading next Auth: Code:' followed by the status code, and show no authorization details. (restates CADFM-REQ-F-123)

## Requirements

### Requirement 1: CADFM-REQ-F-121 (legacy interaction)

**Business need (CADFM-C15-N-01):** The system shall let staff move with PF8 from the authorization shown to the next pending authorization of the same account, and show that one's details.

**As built today:** When the user presses PF8 on the authorization detail screen, the system shall re-read the currently selected authorization for the account, read the next authorization under the same account, make it the selected authorization and show its details.

#### Acceptance criteria

1. When the user presses PF8 on the authorization detail screen, the system shall re-read the currently selected authorization for the account, read the next authorization under the same account, make it the selected authorization and show its details. (rules CADFM-BR-121)

### Requirement 2: CADFM-REQ-F-122 (legacy interaction)

**Business need (CADFM-C15-N-02):** The system shall tell staff 'Already at the last Authorization...' when the account has no further authorization, and keep the current authorization on screen.

**As built today:** If the user presses PF8 and no further authorization exists for the account (IMS status 'GE' or 'GB'), then the system shall keep the selected authorization, resend the screen without erasing it and show 'Already at the last Authorization...'.

#### Acceptance criteria

1. If the user presses PF8 and no further authorization exists for the account (IMS status 'GE' or 'GB'), then the system shall keep the selected authorization, resend the screen without erasing it and show 'Already at the last Authorization...'. (rules CADFM-BR-122)

### Requirement 3: CADFM-REQ-F-123 (error handling)

**Business need (CADFM-C15-N-03):** The system shall report a failure to read the next authorization as ' System error while reading next Auth: Code:' followed by the status code, and show no authorization details.

**As built today:** If reading the next authorization returns any other IMS status, then the system shall flag an error, show ' System error while reading next Auth: Code:' followed by the IMS status, and not show authorization details.

#### Acceptance criteria

1. If reading the next authorization returns any other IMS status, then the system shall flag an error, show ' System error while reading next Auth: Code:' followed by the IMS status, and not show authorization details. (rules CADFM-BR-123)
2. GIVEN An authorization of account 00000000011 is shown, and reading the next authorization of that account returns a status other than 'GE' or 'GB', for example 'AI' WHEN The user presses PF8 THEN An error is flagged, the message ' System error while reading next Auth: Code:AI' is shown, and no authorization details are shown (CADFM-C15-AC-01; CADFM-BR-123)
