# Step through an account's authorizations (CADFM-C15)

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

## Screens and components

### Authorization details (S-AUTH-DETAIL)

See the full decision, processing codes, fraud status and merchant of one pending authorization, step to the account's next authorization, and mark or clear fraud on it.

Prototype: `ui-reference/index.html#/S-AUTH-DETAIL`. Replaces the legacy screens COPAU1A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Status message | message | Live region for confirmations and errors on this authorization | Unsupported key (anything other than Refresh, Back, Mark/Remove fraud or Next authorization): the selected authorization is reloaded, the invalid-key message is shown and the screen redisplayed. No account or no authorization selected: details stay blank and nothing is read. Read errors: ' System error while reading Auth Summary: Code:<code>', ' System error while reading Auth Details: Code:<code>', ' System error while reading next Auth: Code:<code>'. |  | CADFM-REQ-F-123 |
| Next authorization | button | Opens the account's next authorization | When there is none: 'Already at the last Authorization...' and the current authorization stays shown |  | CADFM-REQ-F-121, CADFM-REQ-F-122 |

Also in its journeys, with nothing of this capability: Pending authorizations (S-AUTH-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CADFM-BR-121 Advance to next authorization on PF8: a paging key.
- CADFM-BR-122 Navigate to next authorization or report last: a paging key.

## Data models

- CIPAUDTY (working storage of COPAUS1C): see data-contracts.md.
- CIPAUSMY (working storage of COPAUS1C): see data-contracts.md.
- COCOM01Y (working storage of COPAUS1C): see data-contracts.md.
- COTTL01Y (working storage of COPAUS1C): see data-contracts.md.
- CSDAT01Y (working storage of COPAUS1C): see data-contracts.md.
- CSMSG01Y (working storage of COPAUS1C): see data-contracts.md.
- CSMSG02Y (working storage of COPAUS1C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CADFM-BR-121 | Advance to next authorization on PF8 | legacy interaction | WHEN the user presses PF8 on the authorization detail screen, THE Authorization Detail View SHALL re-read the currently selected authorization for the account, read the next authorization under the same account, make it the selected authorization and show its details. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:190-192, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:268-289, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:493-518, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:380-395 |
| CADFM-BR-122 | Navigate to next authorization or report last | legacy interaction | WHEN the user presses PF8 and no further authorization exists for the account (IMS status 'GE' or 'GB'), THE Authorization Detail View SHALL keep the selected authorization, resend the screen without erasing it and show 'Already at the last Authorization...'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:190-192, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:268-289, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:493-518, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:380-395 |
| CADFM-BR-123 | Retrieve next authorization detail | error handling | WHEN reading the next authorization returns any other IMS status, THE Authorization Detail View SHALL flag an error, show ' System error while reading next Auth: Code:' followed by the IMS status, and not show authorization details. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:190-192, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:268-289, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:493-518, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:380-395 |

### Worked examples

- CADFM-BR-121: Account = 00000012345; Authorizations under account = K1, K2; Selected authorization = K1; Key pressed = PF8 → K2 becomes the selected authorization and its details are shown.
- CADFM-BR-122: Selected authorization = K2 (last for the account); Key pressed = PF8 → K2 stays on screen and the message 'Already at the last Authorization...' is shown.

## Decision tables

#### Result of PF8 (next authorization)

| Next authorization read result | Screen behaviour | Rule |
|---|---|---|
| Next authorization found | Make it the selected authorization and show its details | CADFM-BR-121 |
| IMS status 'GE' or 'GB' (no further authorization) | Keep the selected authorization, resend the screen without erasing it, show 'Already at the last Authorization...' | CADFM-BR-122 |
| Any other IMS status | Flag an error, show ' System error while reading next Auth: Code:' with the IMS status, no authorization details shown | CADFM-BR-123 |


## Design notes

None.

## Open questions

- SME-141: What should the authorization detail screen do when it is opened without a selected authorization from the calling screen, and what should the exit key (PF3) do there? (Business analyst / Authorization operations) On CADFM-BR-121, CADFM-BR-122, CADFM-BR-123.
- DEF-088: Is this intended? When an IMS read fails, the read paragraph sends the screen itself and the main flow then sends it a second time in the same task. (Subject-matter expert) On CADFM-BR-121, CADFM-BR-122, CADFM-BR-123.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (1 in all).
