# Mark or unmark an authorization as fraud (CADFM-C16)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Card Authorization Decision and Fraud Management · runs as online · risk medium

## Introduction

Saves a fraud mark or unmark, made from the authorization detail view, on the pending authorization together with the date it was reported, after the fraud service has recorded it. The change must be all or nothing: if the fraud service fails, or the authorization cannot be saved afterwards, everything is rolled back, including the fraud service's record.

**User story:** As a card operations staff member, I want to mark a selected authorization as fraud or remove its fraud mark, so that fraudulent authorizations are flagged and the decision is saved on the pending authorization.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C16-N-01**: The system shall, on PF5 from the authorization detail view, switch the authorization's fraud status (fraud confirmed becomes removed 'R', anything else becomes fraud confirmed 'F') and send the updated authorization with the account and customer number to the fraud service. (restates CADFM-REQ-F-124)
- **CADFM-C16-N-02**: The system shall, once the fraud service reports success ('S'), save the updated authorization with today's date (month/day/year) as its fraud report date. It then shows 'AUTH FRAUD REMOVED...' when fraud was removed and 'AUTH MARKED FRAUD...' otherwise. (restates CADFM-REQ-F-125)
- **CADFM-C16-N-03**: The system shall keep the fraud service's record and the saved authorization consistent and roll back all work whenever either step fails. It shows the fraud service's message when the service reports failure ('F'), no message when the service could not be called, and ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the status code when saving the authorization fails. (restates CADFM-REQ-F-126, CADFM-REQ-F-127, CADFM-REQ-F-128)

## Requirements

### Requirement 1: CADFM-REQ-F-124 (business rule)

**Business need (CADFM-C16-N-01):** The system shall, on PF5 from the authorization detail view, switch the authorization's fraud status (fraud confirmed becomes removed 'R', anything else becomes fraud confirmed 'F') and send the updated authorization with the account and customer number to the fraud service.

**As built today:** When a user presses PF5 on the authorization detail screen, the system shall flip the selected authorization's fraud status (fraud-confirmed becomes fraud-removed 'R', otherwise it becomes fraud-confirmed 'F') and send the updated authorization with the account and customer number to the fraud service.

#### Acceptance criteria

1. When a user presses PF5 on the authorization detail screen, the system shall flip the selected authorization's fraud status (fraud-confirmed becomes fraud-removed 'R', otherwise it becomes fraud-confirmed 'F') and send the updated authorization with the account and customer number to the fraud service. (rules CADFM-BR-124)
2. GIVEN Key pressed: PF5; Current fraud status: not fraud WHEN the Authorization Fraud Marking processes these inputs THEN The authorization is sent to the fraud service with action 'F' (report fraud) (CADFM-C16-AC-01; CADFM-BR-124) *Legacy interaction: PF5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Key pressed: PF5; Current fraud status: fraud confirmed WHEN the Authorization Fraud Marking processes these inputs THEN The authorization is sent to the fraud service with action 'R' (remove fraud) (CADFM-C16-AC-02; CADFM-BR-124) *Legacy interaction: PF5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: CADFM-REQ-F-125 (business rule)

**Business need (CADFM-C16-N-02):** The system shall, once the fraud service reports success ('S'), save the updated authorization with today's date (month/day/year) as its fraud report date. It then shows 'AUTH FRAUD REMOVED...' when fraud was removed and 'AUTH MARKED FRAUD...' otherwise.

**As built today:** When the fraud service reports success ('S'), the system shall replace the stored pending authorization detail with the updated authorization, including the fraud report date stamped with today's date in month/day/year form, commit the work, and show 'AUTH FRAUD REMOVED...' if fraud was removed or 'AUTH MARKED FRAUD...' otherwise.

#### Acceptance criteria

1. When the fraud service reports success ('S'), the system shall replace the stored pending authorization detail with the updated authorization, including the fraud report date stamped with today's date in month/day/year form, commit the work, and show 'AUTH FRAUD REMOVED...' if fraud was removed or 'AUTH MARKED FRAUD...' otherwise. (rules CADFM-BR-125, CADFM-BR-126)
2. GIVEN Fraud action: F; Fraud service status: S; Database update: succeeds WHEN the Authorization Fraud Marking processes these inputs THEN Change is committed and 'AUTH MARKED FRAUD...' is shown (CADFM-C16-AC-03; CADFM-BR-125)
3. GIVEN Fraud action: R; Fraud service status: S; Database update: succeeds WHEN the Authorization Fraud Marking processes these inputs THEN Change is committed and 'AUTH FRAUD REMOVED...' is shown (CADFM-C16-AC-04; CADFM-BR-125)

### Requirement 3: CADFM-REQ-F-126 (error handling)

**Business need (CADFM-C16-N-03):** The system shall keep the fraud service's record and the saved authorization consistent and roll back all work whenever either step fails. It shows the fraud service's message when the service reports failure ('F'), no message when the service could not be called, and ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the status code when saving the authorization fails.

**As built today:** If the fraud service reports failure ('F'), then the system shall roll back all work and show the message the fraud service returned (for example ' SYSTEM ERROR DB2: CODE:...' or ' UPDT ERROR DB2: CODE:...').

#### Acceptance criteria

1. If the fraud service reports failure ('F'), then the system shall roll back all work and show the message the fraud service returned (for example ' SYSTEM ERROR DB2: CODE:...' or ' UPDT ERROR DB2: CODE:...'). (rules CADFM-BR-127, CADFM-BR-128, CADFM-BR-129)
2. GIVEN The selected authorization has fraud status blank, and adding its fraud row fails for a reason other than a duplicate, so the fraud service reports failure ('F') with ' SYSTEM ERROR DB2: CODE:' followed by the SQLCODE, ', STATE: ' and the SQLSTATE WHEN The user presses PF5 on the authorization detail screen THEN All work is rolled back, the stored authorization still has fraud status blank, and the fraud service's ' SYSTEM ERROR DB2: CODE:..., STATE: ...' message is shown (CADFM-C16-AC-06; CADFM-BR-127, CADFM-BR-128)
3. GIVEN The selected authorization has fraud status 'F', and updating its existing fraud row fails, so the fraud service reports failure ('F') with ' UPDT ERROR DB2: CODE:' followed by the SQLCODE, ', STATE: ' and the SQLSTATE WHEN The user presses PF5 on the authorization detail screen THEN All work is rolled back, the stored authorization still has fraud status 'F', and the fraud service's ' UPDT ERROR DB2: CODE:..., STATE: ...' message is shown (CADFM-C16-AC-07; CADFM-BR-127, CADFM-BR-129)

### Requirement 4: CADFM-REQ-F-127 (error handling)

**Business need (CADFM-C16-N-03):** The system shall keep the fraud service's record and the saved authorization consistent and roll back all work whenever either step fails. It shows the fraud service's message when the service reports failure ('F'), no message when the service could not be called, and ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the status code when saving the authorization fails.

**As built today:** If the call to the fraud service itself fails, then the system shall roll back all work without showing any error message.

#### Acceptance criteria

1. If the call to the fraud service itself fails, then the system shall roll back all work without showing any error message. (rules CADFM-BR-130)
2. GIVEN Fraud service call: fails (program unavailable) WHEN the Authorization Fraud Marking processes these inputs THEN Work is rolled back and the detail screen is redisplayed with no message (CADFM-C16-AC-05; CADFM-BR-130)

### Requirement 5: CADFM-REQ-F-128 (error handling)

**Business need (CADFM-C16-N-03):** The system shall keep the fraud service's record and the saved authorization consistent and roll back all work whenever either step fails. It shows the fraud service's message when the service reports failure ('F'), no message when the service could not be called, and ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the status code when saving the authorization fails.

**As built today:** If the fraud service succeeds but saving the updated authorization detail fails, then the system shall roll back all work, including the fraud service's update, set the error flag and show ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the database status code.

#### Acceptance criteria

1. If the fraud service succeeds but saving the updated authorization detail fails, then the system shall roll back all work, including the fraud service's update, set the error flag and show ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the database status code. (rules CADFM-BR-131, CADFM-BR-132)
2. GIVEN The selected authorization has fraud status blank, the fraud service reports success ('S'), but replacing the stored authorization detail fails with a database status code WHEN The user presses PF5 on the authorization detail screen THEN All work is rolled back, including the fraud service's update, the error flag is set, the stored authorization still has fraud status blank, and ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the database status code is shown (CADFM-C16-AC-08; CADFM-BR-131, CADFM-BR-132)

## Screens and components

### Authorization details (S-AUTH-DETAIL)

See the full decision, processing codes, fraud status and merchant of one pending authorization, step to the account's next authorization, and mark or clear fraud on it.

Prototype: `ui-reference/index.html#/S-AUTH-DETAIL`. Replaces the legacy screens COPAU1A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Mark as fraud / Remove fraud mark | button | Label follows the current state: 'Remove fraud mark' when fraud is confirmed (F), otherwise 'Mark as fraud'; opens the confirmation dialog |  |  | CADFM-REQ-F-124 |
| Confirm fraud change | dialog | New: states the authorization (card, amount, merchant) and the change about to be made; Confirm (Enter) / Cancel (Escape) |  |  | CADFM-REQ-F-125, CADFM-REQ-F-126, CADFM-REQ-F-127, CADFM-REQ-F-128 |
| Fraud change result | message | Success: 'AUTH MARKED FRAUD...' or 'AUTH FRAUD REMOVED...'. Failure: the fraud service's message (e.g. ' SYSTEM ERROR DB2: CODE:...') or ' System error while FRAUD Tagging, ROLLBACK' with the status code; nothing is changed on failure |  |  | CADFM-REQ-F-126, CADFM-REQ-F-128 |

Also in its journeys, with nothing of this capability: Pending authorizations (S-AUTH-LIST).

## Data models

#### AUTHFRDS

Table of COPAUS2C. Source: `app/app-authorization-ims-db2-mq/ddl/AUTHFRDS.ddl`.

Table `AUTHFRDS`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CARD_NUM | primary | CHAR(16) NOT NULL | text, 16 characters |  |  |  |
| AUTH_TS | primary | TIMESTAMP NOT NULL | date and time |  |  |  |
| AUTH_TYPE |  | CHAR(4) | text, 4 characters |  |  |  |
| CARD_EXPIRY_DATE |  | CHAR(4) | text, 4 characters |  |  |  |
| MESSAGE_TYPE |  | CHAR(6) | text, 6 characters |  |  |  |
| MESSAGE_SOURCE |  | CHAR(6) | text, 6 characters |  |  |  |
| AUTH_ID_CODE |  | CHAR(6) | text, 6 characters |  |  |  |
| AUTH_RESP_CODE |  | CHAR(2) | text, 2 characters |  |  |  |
| AUTH_RESP_REASON |  | CHAR(4) | text, 4 characters |  |  |  |
| PROCESSING_CODE |  | CHAR(6) | text, 6 characters |  |  |  |
| TRANSACTION_AMT |  | DECIMAL(12,2) | decimal, 10 integer and 2 fraction digits |  |  |  |
| APPROVED_AMT |  | DECIMAL(12,2) | decimal, 10 integer and 2 fraction digits |  |  |  |
| MERCHANT_CATAGORY_CODE |  | CHAR(4) | text, 4 characters |  |  |  |
| ACQR_COUNTRY_CODE |  | CHAR(3) | text, 3 characters |  |  |  |
| POS_ENTRY_MODE |  | SMALLINT | integer, 5 digits |  |  |  |
| MERCHANT_ID |  | CHAR(15) | text, 15 characters |  |  |  |
| MERCHANT_NAME |  | VARCHAR(22) | text, 22 characters |  |  |  |
| MERCHANT_CITY |  | CHAR(13) | text, 13 characters |  |  |  |
| MERCHANT_STATE |  | CHAR(02) | text, 2 characters |  |  |  |
| MERCHANT_ZIP |  | CHAR(09) | text, 9 characters |  |  |  |
| TRANSACTION_ID |  | CHAR(15) | text, 15 characters |  |  |  |
| MATCH_STATUS |  | CHAR(1) | text, 1 characters |  |  |  |
| AUTH_FRAUD |  | CHAR(1) | text, 1 characters |  |  |  |
| FRAUD_RPT_DATE |  | DATE | date |  |  |  |
| ACCT_ID |  | DECIMAL(11) | integer, 11 digits |  |  |  |
| CUST_ID |  | DECIMAL(9) | integer, 9 digits |  |  |  |

Host variables: copybook AUTHFRDS, declared as the table is.

- CIPAUDTY (working storage of COPAUS1C, COPAUS2C): see data-contracts.md.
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
| CADFM-BR-124 | Submit fraud update to fraud service | business rule | WHEN a user presses PF5 on the authorization detail screen, THE Authorization Fraud Marking SHALL flip the selected authorization's fraud status (fraud-confirmed becomes fraud-removed 'R', otherwise it becomes fraud-confirmed 'F') and send the updated authorization with the account and customer number to the fraud service (COPAUS2C). | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:520-552, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:557-568, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:35 |
| CADFM-BR-125 | Save updated authorization fraud status | business rule | WHEN the fraud service reports success ('S'), THE Authorization Fraud Marking SHALL replace the stored pending authorization detail with the updated authorization, commit the work, and show 'AUTH FRAUD REMOVED...' if fraud was removed or 'AUTH MARKED FRAUD...' otherwise. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:520-552, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:557-568, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:35 |
| CADFM-BR-126 | Stamp fraud report date with today | business rule | WHEN an authorization is marked or unmarked as fraud, THE fraud recording program SHALL stamp the authorization's fraud report date with today's date in month/day/year form, which the detail screen then saves on the pending authorization. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:89-139, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:141-220, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:221-244, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266 |
| CADFM-BR-127 | Submit fraud update to fraud service | error handling | WHEN the fraud service reports failure ('F'), THE Authorization Fraud Marking SHALL roll back all work and show the message the fraud service returned (for example ' SYSTEM ERROR DB2: CODE:...' or ' UPDT ERROR DB2: CODE:...'). | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:520-552, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:557-568, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:35 |
| CADFM-BR-128 | Fraud report/removal recorded against an authorization (insert or update) | error handling | WHEN adding the fraud row fails for any reason other than a duplicate, THE fraud recording program SHALL return status 'F' with the message ' SYSTEM ERROR DB2: CODE:' followed by the DB2 SQLCODE, ', STATE: ' and the SQLSTATE, and the detail screen then rolls back and shows that message. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:89-139, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:141-220, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:221-244, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266 |
| CADFM-BR-129 | Fraud report/removal recorded against an authorization (insert or update) | error handling | WHEN updating the existing fraud row fails, THE fraud recording program SHALL return status 'F' with the message ' UPDT ERROR DB2: CODE:' followed by the DB2 SQLCODE, ', STATE: ' and the SQLSTATE, and the detail screen then rolls back and shows that message. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:89-139, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:141-220, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:221-244, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266 |
| CADFM-BR-130 | Fraud update committed only when fraud program and database update both succeed | error handling | WHEN the call to the fraud service itself fails, THE Authorization Fraud Marking SHALL roll back all work without showing any error message. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:520-552, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:557-568, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:35 |
| CADFM-BR-131 | Confirm fraud tagging result | error handling | WHEN the fraud service succeeds but replacing the stored authorization detail fails, THE Authorization Fraud Marking SHALL roll back all work, including the fraud service's update, and show ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the database status code. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:520-552, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:557-568, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:35 |
| CADFM-BR-132 | Fraud flag toggle on an authorization (PF5) | error handling | WHEN saving the updated authorization detail fails, THE Authorization Fraud Marking SHALL roll back, set the error flag and show ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the status code. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:178-189, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:520-552, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:93-104 |

### Worked examples

- CADFM-BR-124: Key pressed = PF5; Current fraud status = not fraud → The authorization is sent to the fraud service with action 'F' (report fraud)
- CADFM-BR-124: Key pressed = PF5; Current fraud status = fraud confirmed → The authorization is sent to the fraud service with action 'R' (remove fraud)
- CADFM-BR-125: Fraud action = F; Fraud service status = S; Database update = succeeds → Change is committed and 'AUTH MARKED FRAUD...' is shown
- CADFM-BR-125: Fraud action = R; Fraud service status = S; Database update = succeeds → Change is committed and 'AUTH FRAUD REMOVED...' is shown
- CADFM-BR-130: Fraud service call = fails (program unavailable) → Work is rolled back and the detail screen is redisplayed with no message

## Decision tables

#### Outcome of PF5 fraud marking

| Call to fraud service | Fraud service status | Saving updated authorization detail | Result shown and work committed or rolled back | Rule |
|---|---|---|---|---|
| Succeeds | 'S' | Succeeds | Commit; show 'AUTH FRAUD REMOVED...' or 'AUTH MARKED FRAUD...' | CADFM-BR-125 |
| Succeeds | 'F' | Not attempted | Roll back all work; show the fraud service's message | CADFM-BR-127 |
| Fails | - | Not attempted | Roll back all work; no error message shown | CADFM-BR-130 |
| Succeeds | 'S' | Fails | Roll back all work including the fraud service's update; show ' System error while FRAUD Tagging, ROLLBACK\|\|' with the status code | CADFM-BR-131 |
| Succeeds | Any status other than 'S' or 'F' | - | **Gap:** No rule says what happens if the fraud service returns a status other than 'S' or 'F'. | |


## Design notes

None.

## Open questions

- SME-142: If the call to the fraud service fails abnormally when an authorization is marked or unmarked as fraud, what should the operator see, and should the authorization detail remain unchanged? (Business analyst / Fraud operations) On CADFM-BR-125, CADFM-BR-127, CADFM-BR-131.
- SME-143: The fraud-tagging failure message ends with 'ROLLBACK\|\|'. Is '\|\|' meant to be part of the message? And if saving the authorization detail fails after the fraud service has already recorded the change, is the fraud record actually rolled back? (Fraud operations / Technical lead) On CADFM-BR-125, CADFM-BR-127, CADFM-BR-131.
- SME-145: When recording a fraud entry fails for a reason other than it already existing, or when updating an existing fraud entry fails, what status and message should be returned? (Fraud operations / Technical lead) On CADFM-BR-126.
- DEF-063: Is this intended? When the fraud program fails or the save is rolled back, the screen still shows the toggled fraud status from the in-memory record, so the operator sees a change that was not saved. A failed call also gives no message. The re-read result is not checked either, so PF5 toggles and sends whatever record is in memory even when the authorization was not found. (Subject-matter expert) On CADFM-BR-132.
- DEF-089: Is this intended? When the call to the fraud service fails (EIBRESP not NORMAL), the work is rolled back but no message is set, so the user gets no sign that the fraud marking did not happen. (Subject-matter expert) On CADFM-BR-125, CADFM-BR-127, CADFM-BR-131.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (8 in all).
