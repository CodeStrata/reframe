# Feature specification: Step through an account's authorizations

**Feature:** CADFM-C15 · Card Authorization Decision and Fraud Management · Card Authorization Control

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CADFM-C15)

As a card operations staff member, I want to move from the selected authorization to the next authorization under the same account, so that I can review each pending authorization in turn.

Lets card operations staff move from the authorization they are viewing to the next pending authorization of the same account, so they can review them one by one. It must never jump to another account's authorizations. At the last one it must say so and keep the current one on screen.

**Acceptance scenarios:**

1. **Given** An authorization of account 00000000011 is shown, and reading the next authorization of that account returns a status other than 'GE' or 'GB', for example 'AI', **when** The user presses PF8, **then** An error is flagged, the message ' System error while reading next Auth: Code:AI' is shown, and no authorization details are shown (CADFM-C15-AC-01)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C15-N-01**: The system shall let staff move with PF8 from the authorization shown to the next pending authorization of the same account, and show that one's details. (restates CADFM-REQ-F-121)
- **CADFM-C15-N-02**: The system shall tell staff 'Already at the last Authorization...' when the account has no further authorization, and keep the current authorization on screen. (restates CADFM-REQ-F-122)
- **CADFM-C15-N-03**: The system shall report a failure to read the next authorization as ' System error while reading next Auth: Code:' followed by the status code, and show no authorization details. (restates CADFM-REQ-F-123)

## Requirements

### Functional requirements

- **CADFM-REQ-F-121** (legacy interaction): The system shall let staff move with PF8 from the authorization shown to the next pending authorization of the same account, and show that one's details. *As built today:* When the user presses PF8 on the authorization detail screen, the system shall re-read the currently selected authorization for the account, read the next authorization under the same account, make it the selected authorization and show its details. Rules: CADFM-BR-121.
- **CADFM-REQ-F-122** (legacy interaction): The system shall tell staff 'Already at the last Authorization...' when the account has no further authorization, and keep the current authorization on screen. *As built today:* If the user presses PF8 and no further authorization exists for the account (IMS status 'GE' or 'GB'), then the system shall keep the selected authorization, resend the screen without erasing it and show 'Already at the last Authorization...'. Rules: CADFM-BR-122.
- **CADFM-REQ-F-123** (error handling): The system shall report a failure to read the next authorization as ' System error while reading next Auth: Code:' followed by the status code, and show no authorization details. *As built today:* If reading the next authorization returns any other IMS status, then the system shall flag an error, show ' System error while reading next Auth: Code:' followed by the IMS status, and not show authorization details. Rules: CADFM-BR-123.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CADFM-BR-121 | Advance to next authorization on PF8 | legacy interaction | WHEN the user presses PF8 on the authorization detail screen, THE Authorization Detail View SHALL re-read the currently selected authorization for the account, read the next authorization under the same account, make it the selected authorization and show its details. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:190-192, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:268-289, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:493-518, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:380-395 |
| CADFM-BR-122 | Navigate to next authorization or report last | legacy interaction | WHEN the user presses PF8 and no further authorization exists for the account (IMS status 'GE' or 'GB'), THE Authorization Detail View SHALL keep the selected authorization, resend the screen without erasing it and show 'Already at the last Authorization...'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:190-192, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:268-289, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:493-518, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:380-395 |
| CADFM-BR-123 | Retrieve next authorization detail | error handling | WHEN reading the next authorization returns any other IMS status, THE Authorization Detail View SHALL flag an error, show ' System error while reading next Auth: Code:' followed by the IMS status, and not show authorization details. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:190-192, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:268-289, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:493-518, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:380-395 |

### Key entities

- CIPAUDTY (working storage)
- CIPAUSMY (working storage)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSMSG02Y (working storage)

### Needs clarification

- SME-141: What should the authorization detail screen do when it is opened without a selected authorization from the calling screen, and what should the exit key (PF3) do there? (Business analyst / Authorization operations) On CADFM-BR-121, CADFM-BR-122, CADFM-BR-123.
- DEF-088: Is this intended? When an IMS read fails, the read paragraph sends the screen itself and the main flow then sends it a second time in the same task. (Subject-matter expert) On CADFM-BR-121, CADFM-BR-122, CADFM-BR-123.

### Decision table gaps

None.
