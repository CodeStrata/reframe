# Feature specification: Mark or clear fraud on an authorization

**Feature:** CADFM-C14 · Card Authorization Decision and Fraud Management · Card Authorization Control

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CADFM-C14)

As a fraud analyst, I want to toggle the fraud mark on a pending authorization, so that confirmed fraud is reported and wrongly reported fraud is removed.

Lets a fraud analyst on the authorization detail view switch a pending authorization's fraud mark: confirmed fraud is removed, and anything else is reported as fraud. The change is sent to fraud recording with the account and customer. The authorization is saved only when fraud recording confirms the change; otherwise nothing changes.

**Acceptance scenarios:**

1. **Given** key pressed: PF5; selected authorization: K0000001, **when** the Authorization Detail View processes these inputs, **then** Authorization K0000001 is re-read, its fraud mark toggled and the detail screen redisplayed. (CADFM-C14-AC-01)
2. **Given** fraud status: F, **when** the Authorization Fraud Marking processes these inputs, **then** The status becomes 'R' and action 'R' is sent. (CADFM-C14-AC-02)
3. **Given** fraud status: blank, **when** the Authorization Fraud Marking processes these inputs, **then** The status becomes 'F' and action 'F' is sent. (CADFM-C14-AC-03)
4. **Given** fraud status: R, **when** the Authorization Fraud Marking processes these inputs, **then** The status becomes 'F' and action 'F' is sent. (CADFM-C14-AC-04)
5. **Given** account: 00000012345; customer: 000000123; action: F, **when** the Fraud Service Submission processes these inputs, **then** COPAUS2C receives the record with account 00000012345, customer 000000123 and action 'F'. (CADFM-C14-AC-05)
6. **Given** new fraud status: F; fraud program update status: S, **when** the Authorization Fraud Marking processes these inputs, **then** The detail is saved and 'AUTH MARKED FRAUD...' is shown. (CADFM-C14-AC-06)
7. **Given** new fraud status: R; fraud program update status: S, **when** the Authorization Fraud Marking processes these inputs, **then** The detail is saved and 'AUTH FRAUD REMOVED...' is shown. (CADFM-C14-AC-07)
8. **Given** fraud program call response: not NORMAL, **when** the Authorization Fraud Marking processes these inputs, **then** Changes are rolled back and no message is shown. (CADFM-C14-AC-08)
9. **Given** The authorization shown has fraud status blank, and the fraud program call completes normally but returns a status other than 'S', with the message ' UPDT ERROR DB2: CODE:...', **when** The operator presses PF5, **then** All changes are rolled back, the authorization's fraud status stays blank, and the message ' UPDT ERROR DB2: CODE:...' returned by the fraud program is shown (CADFM-C14-AC-09)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C14-N-01**: The system shall let a fraud analyst switch the fraud mark of the authorization shown on the detail view with PF5. Fraud confirmed ('F') becomes removed ('R') with action 'R' (remove fraud), blank or removed ('R') becomes fraud confirmed ('F') with action 'F' (report fraud), and the refreshed authorization is then shown again. (restates CADFM-REQ-F-114, CADFM-REQ-F-115, CADFM-REQ-F-116)
- **CADFM-C14-N-02**: The system shall send every fraud mark change to fraud recording with the updated authorization, the account id, the customer id and the action. (restates CADFM-REQ-F-117)
- **CADFM-C14-N-03**: The system shall save the authorization's new fraud mark only when fraud recording confirms success ('S'). It then shows 'AUTH FRAUD REMOVED...' when the mark is now 'R' and 'AUTH MARKED FRAUD...' otherwise. (restates CADFM-REQ-F-118)
- **CADFM-C14-N-04**: The system shall undo the whole change when fraud recording does not confirm it. It shows fraud recording's message when one is returned, and no message when fraud recording could not be reached at all. (restates CADFM-REQ-F-119, CADFM-REQ-F-120)

## Requirements

### Functional requirements

- **CADFM-REQ-F-114** (business rule): The system shall let a fraud analyst switch the fraud mark of the authorization shown on the detail view with PF5. Fraud confirmed ('F') becomes removed ('R') with action 'R' (remove fraud), blank or removed ('R') becomes fraud confirmed ('F') with action 'F' (report fraud), and the refreshed authorization is then shown again. *As built today:* When the operator presses PF5 on the authorization detail screen after it has been displayed, the system shall re-read the selected authorization, toggle its fraud mark and then redisplay the detail screen. Rules: CADFM-BR-116.
- **CADFM-REQ-F-115** (business rule): The system shall let a fraud analyst switch the fraud mark of the authorization shown on the detail view with PF5. Fraud confirmed ('F') becomes removed ('R') with action 'R' (remove fraud), blank or removed ('R') becomes fraud confirmed ('F') with action 'F' (report fraud), and the refreshed authorization is then shown again. *As built today:* When the authorization's fraud status is 'F' (fraud confirmed), the system shall set it to 'R' (removed) with action 'R' (remove fraud). Rules: CADFM-BR-117.
- **CADFM-REQ-F-116** (business rule): The system shall let a fraud analyst switch the fraud mark of the authorization shown on the detail view with PF5. Fraud confirmed ('F') becomes removed ('R') with action 'R' (remove fraud), blank or removed ('R') becomes fraud confirmed ('F') with action 'F' (report fraud), and the refreshed authorization is then shown again. *As built today:* When the authorization's fraud status is blank or 'R', the system shall set it to 'F' with action 'F' (report fraud). Rules: CADFM-BR-117.
- **CADFM-REQ-F-117** (side effect): The system shall send every fraud mark change to fraud recording with the updated authorization, the account id, the customer id and the action. *As built today:* The system shall pass the toggled authorization record, the account id, the customer id and the action to the fraud program 'COPAUS2C'. Rules: CADFM-BR-118.
- **CADFM-REQ-F-118** (business rule): The system shall save the authorization's new fraud mark only when fraud recording confirms success ('S'). It then shows 'AUTH FRAUD REMOVED...' when the mark is now 'R' and 'AUTH MARKED FRAUD...' otherwise. *As built today:* When the fraud program call completes normally and returns update status 'S', the system shall save the updated authorization detail, commit, and show 'AUTH FRAUD REMOVED...' if the status is now 'R' or 'AUTH MARKED FRAUD...' otherwise. Rules: CADFM-BR-119.
- **CADFM-REQ-F-119** (error handling): The system shall undo the whole change when fraud recording does not confirm it. It shows fraud recording's message when one is returned, and no message when fraud recording could not be reached at all. *As built today:* If the fraud program returns a status other than 'S', then the system shall roll back and show the fraud program's message. Rules: CADFM-BR-120.
- **CADFM-REQ-F-120** (error handling): The system shall undo the whole change when fraud recording does not confirm it. It shows fraud recording's message when one is returned, and no message when fraud recording could not be reached at all. *As built today:* If the call to the fraud program itself fails, then the system shall roll back without a message. Rules: CADFM-BR-120.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CADFM-BR-116 | Toggle fraud mark on PF5 | business rule | WHEN the operator presses PF5 on the authorization detail screen after it has been displayed, THE Authorization Detail View SHALL re-read the selected authorization, toggle its fraud mark and then redisplay the detail screen. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:178-189, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:520-552, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:93-104 |
| CADFM-BR-117 | Toggle authorization fraud status | business rule | WHEN the authorization's fraud status is 'F' (fraud confirmed), THE Authorization Fraud Marking SHALL set it to 'R' (removed) with action 'R' (remove fraud); otherwise (blank or 'R') it SHALL set it to 'F' with action 'F' (report fraud). | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:178-189, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:520-552, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:93-104 |
| CADFM-BR-118 | Submit fraud change to fraud service | side effect | THE Fraud Service Submission SHALL pass the toggled authorization record, the account id, the customer id and the action to the fraud program 'COPAUS2C'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:178-189, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:520-552, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:93-104 |
| CADFM-BR-119 | Submit fraud change to fraud service | business rule | WHEN the fraud program call completes normally and returns update status 'S', THE Authorization Fraud Marking SHALL save the updated authorization detail, commit, and show 'AUTH FRAUD REMOVED...' if the status is now 'R' or 'AUTH MARKED FRAUD...' otherwise. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:178-189, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:520-552, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:93-104 |
| CADFM-BR-120 | Submit fraud change to fraud service | error handling | WHEN the fraud program returns a status other than 'S', THE Authorization Fraud Marking SHALL roll back and show the fraud program's message; WHEN the call itself fails, it SHALL roll back without a message. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:178-189, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:520-552, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:93-104 |

### Key entities

- CIPAUDTY (working storage)
- CIPAUSMY (working storage)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSMSG02Y (working storage)

### Needs clarification

- SME-142: If the call to the fraud service fails abnormally when an authorization is marked or unmarked as fraud, what should the operator see, and should the authorization detail remain unchanged? (Business analyst / Fraud operations) On CADFM-BR-116, CADFM-BR-117, CADFM-BR-120.
- SME-143: The fraud-tagging failure message ends with 'ROLLBACK\|\|'. Is '\|\|' meant to be part of the message? And if saving the authorization detail fails after the fraud service has already recorded the change, is the fraud record actually rolled back? (Fraud operations / Technical lead) On CADFM-BR-116, CADFM-BR-117, CADFM-BR-120.
- DEF-063: Is this intended? When the fraud program fails or the save is rolled back, the screen still shows the toggled fraud status from the in-memory record, so the operator sees a change that was not saved. A failed call also gives no message. The re-read result is not checked either, so PF5 toggles and sends whatever record is in memory even when the authorization was not found. (Subject-matter expert) On CADFM-BR-116, CADFM-BR-117, CADFM-BR-120.

### Decision table gaps

- Fraud mark toggle: Rules treat any status other than 'F' as reporting fraud; confirm this is intended for unexpected values.
