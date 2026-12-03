# Design: Mark or clear fraud on an authorization (CADFM-C14)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Lets a fraud analyst on the authorization detail view switch a pending authorization's fraud mark: confirmed fraud is removed, and anything else is reported as fraud. The change is sent to fraud recording with the account and customer. The authorization is saved only when fraud recording confirms the change; otherwise nothing changes.

Runs as online. Journeys: J08.

## Screens and components

### Authorization details (S-AUTH-DETAIL)

See the full decision, processing codes, fraud status and merchant of one pending authorization, step to the account's next authorization, and mark or clear fraud on it.

Prototype: `ui-reference/index.html#/S-AUTH-DETAIL`. Replaces the legacy screens COPAU1A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Mark as fraud / Remove fraud mark | button | Label follows the current state: 'Remove fraud mark' when fraud is confirmed (F), otherwise 'Mark as fraud'; opens the confirmation dialog |  |  | CADFM-REQ-F-114, CADFM-REQ-F-115, CADFM-REQ-F-116, CADFM-REQ-F-117 |
| Confirm fraud change | dialog | New: states the authorization (card, amount, merchant) and the change about to be made; Confirm (Enter) / Cancel (Escape) |  |  | CADFM-REQ-F-118, CADFM-REQ-F-119, CADFM-REQ-F-120 |
| Fraud change result | message | Success: 'AUTH MARKED FRAUD...' or 'AUTH FRAUD REMOVED...'. Failure: the fraud service's message (e.g. ' SYSTEM ERROR DB2: CODE:...') or ' System error while FRAUD Tagging, ROLLBACK' with the status code; nothing is changed on failure |  |  | CADFM-REQ-F-118, CADFM-REQ-F-119 |

Also in its journeys, with nothing of this capability: Pending authorizations (S-AUTH-LIST).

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
| CADFM-BR-116 | Toggle fraud mark on PF5 | business rule | WHEN the operator presses PF5 on the authorization detail screen after it has been displayed, THE Authorization Detail View SHALL re-read the selected authorization, toggle its fraud mark and then redisplay the detail screen. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:178-189, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:520-552, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:93-104 |
| CADFM-BR-117 | Toggle authorization fraud status | business rule | WHEN the authorization's fraud status is 'F' (fraud confirmed), THE Authorization Fraud Marking SHALL set it to 'R' (removed) with action 'R' (remove fraud); otherwise (blank or 'R') it SHALL set it to 'F' with action 'F' (report fraud). | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:178-189, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:520-552, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:93-104 |
| CADFM-BR-118 | Submit fraud change to fraud service | side effect | THE Fraud Service Submission SHALL pass the toggled authorization record, the account id, the customer id and the action to the fraud program 'COPAUS2C'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:178-189, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:520-552, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:93-104 |
| CADFM-BR-119 | Submit fraud change to fraud service | business rule | WHEN the fraud program call completes normally and returns update status 'S', THE Authorization Fraud Marking SHALL save the updated authorization detail, commit, and show 'AUTH FRAUD REMOVED...' if the status is now 'R' or 'AUTH MARKED FRAUD...' otherwise. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:178-189, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:520-552, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:93-104 |
| CADFM-BR-120 | Submit fraud change to fraud service | error handling | WHEN the fraud program returns a status other than 'S', THE Authorization Fraud Marking SHALL roll back and show the fraud program's message; WHEN the call itself fails, it SHALL roll back without a message. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:178-189, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:520-552, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:93-104 |

### Worked examples

- CADFM-BR-116: key pressed = PF5; selected authorization = K0000001 → Authorization K0000001 is re-read, its fraud mark toggled and the detail screen redisplayed.
- CADFM-BR-117: fraud status = F → The status becomes 'R' and action 'R' is sent.
- CADFM-BR-117: fraud status = blank → The status becomes 'F' and action 'F' is sent.
- CADFM-BR-117: fraud status = R → The status becomes 'F' and action 'F' is sent.
- CADFM-BR-118: account = 00000012345; customer = 000000123; action = F → COPAUS2C receives the record with account 00000012345, customer 000000123 and action 'F'.
- CADFM-BR-119: new fraud status = F; fraud program update status = S → The detail is saved and 'AUTH MARKED FRAUD...' is shown.
- CADFM-BR-119: new fraud status = R; fraud program update status = S → The detail is saved and 'AUTH FRAUD REMOVED...' is shown.
- CADFM-BR-120: fraud program call response = not NORMAL → Changes are rolled back and no message is shown.

## Decision tables

#### Fraud mark toggle

| Current fraud status | Fraud program result | Result | Rule |
|---|---|---|---|
| 'F' | Update status 'S' | Status set to 'R', saved and committed, show 'AUTH FRAUD REMOVED...' | CADFM-BR-119 |
| Blank or 'R' | Update status 'S' | Status set to 'F', saved and committed, show 'AUTH MARKED FRAUD...' | CADFM-BR-119 |
| Any | Status other than 'S' | Roll back, show the fraud program's message | CADFM-BR-120 |
| Any | Call fails | Roll back without a message | CADFM-BR-120 |
| Any other value than blank, 'F' or 'R' | - | **Gap:** Rules treat any status other than 'F' as reporting fraud; confirm this is intended for unexpected values. | |


## Design notes

None.

## Open questions

- SME-142: If the call to the fraud service fails abnormally when an authorization is marked or unmarked as fraud, what should the operator see, and should the authorization detail remain unchanged? (Business analyst / Fraud operations) On CADFM-BR-116, CADFM-BR-117, CADFM-BR-120.
- SME-143: The fraud-tagging failure message ends with 'ROLLBACK\|\|'. Is '\|\|' meant to be part of the message? And if saving the authorization detail fails after the fraud service has already recorded the change, is the fraud record actually rolled back? (Fraud operations / Technical lead) On CADFM-BR-116, CADFM-BR-117, CADFM-BR-120.
- DEF-063: Is this intended? When the fraud program fails or the save is rolled back, the screen still shows the toggled fraud status from the in-memory record, so the operator sees a change that was not saved. A failed call also gives no message. The re-read result is not checked either, so PF5 toggles and sends whatever record is in memory even when the authorization was not found. (Subject-matter expert) On CADFM-BR-116, CADFM-BR-117, CADFM-BR-120.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (9 in all).