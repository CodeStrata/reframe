# Feature specification: Mark or unmark an authorization as fraud

**Feature:** CADFM-C16 · Card Authorization Decision and Fraud Management · Card Authorization Control

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CADFM-C16)

As a card operations staff member, I want to mark a selected authorization as fraud or remove its fraud mark, so that fraudulent authorizations are flagged and the decision is saved on the pending authorization.

Saves a fraud mark or unmark, made from the authorization detail view, on the pending authorization together with the date it was reported, after the fraud service has recorded it. The change must be all or nothing: if the fraud service fails, or the authorization cannot be saved afterwards, everything is rolled back, including the fraud service's record.

**Acceptance scenarios:**

1. **Given** Key pressed: PF5; Current fraud status: not fraud, **when** the Authorization Fraud Marking processes these inputs, **then** The authorization is sent to the fraud service with action 'F' (report fraud) (CADFM-C16-AC-01)
2. **Given** Key pressed: PF5; Current fraud status: fraud confirmed, **when** the Authorization Fraud Marking processes these inputs, **then** The authorization is sent to the fraud service with action 'R' (remove fraud) (CADFM-C16-AC-02)
3. **Given** Fraud action: F; Fraud service status: S; Database update: succeeds, **when** the Authorization Fraud Marking processes these inputs, **then** Change is committed and 'AUTH MARKED FRAUD...' is shown (CADFM-C16-AC-03)
4. **Given** Fraud action: R; Fraud service status: S; Database update: succeeds, **when** the Authorization Fraud Marking processes these inputs, **then** Change is committed and 'AUTH FRAUD REMOVED...' is shown (CADFM-C16-AC-04)
5. **Given** Fraud service call: fails (program unavailable), **when** the Authorization Fraud Marking processes these inputs, **then** Work is rolled back and the detail screen is redisplayed with no message (CADFM-C16-AC-05)
6. **Given** The selected authorization has fraud status blank, and adding its fraud row fails for a reason other than a duplicate, so the fraud service reports failure ('F') with ' SYSTEM ERROR DB2: CODE:' followed by the SQLCODE, ', STATE: ' and the SQLSTATE, **when** The user presses PF5 on the authorization detail screen, **then** All work is rolled back, the stored authorization still has fraud status blank, and the fraud service's ' SYSTEM ERROR DB2: CODE:..., STATE: ...' message is shown (CADFM-C16-AC-06)
7. **Given** The selected authorization has fraud status 'F', and updating its existing fraud row fails, so the fraud service reports failure ('F') with ' UPDT ERROR DB2: CODE:' followed by the SQLCODE, ', STATE: ' and the SQLSTATE, **when** The user presses PF5 on the authorization detail screen, **then** All work is rolled back, the stored authorization still has fraud status 'F', and the fraud service's ' UPDT ERROR DB2: CODE:..., STATE: ...' message is shown (CADFM-C16-AC-07)
8. **Given** The selected authorization has fraud status blank, the fraud service reports success ('S'), but replacing the stored authorization detail fails with a database status code, **when** The user presses PF5 on the authorization detail screen, **then** All work is rolled back, including the fraud service's update, the error flag is set, the stored authorization still has fraud status blank, and ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the database status code is shown (CADFM-C16-AC-08)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C16-N-01**: The system shall, on PF5 from the authorization detail view, switch the authorization's fraud status (fraud confirmed becomes removed 'R', anything else becomes fraud confirmed 'F') and send the updated authorization with the account and customer number to the fraud service. (restates CADFM-REQ-F-124)
- **CADFM-C16-N-02**: The system shall, once the fraud service reports success ('S'), save the updated authorization with today's date (month/day/year) as its fraud report date. It then shows 'AUTH FRAUD REMOVED...' when fraud was removed and 'AUTH MARKED FRAUD...' otherwise. (restates CADFM-REQ-F-125)
- **CADFM-C16-N-03**: The system shall keep the fraud service's record and the saved authorization consistent and roll back all work whenever either step fails. It shows the fraud service's message when the service reports failure ('F'), no message when the service could not be called, and ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the status code when saving the authorization fails. (restates CADFM-REQ-F-126, CADFM-REQ-F-127, CADFM-REQ-F-128)

## Requirements

### Functional requirements

- **CADFM-REQ-F-124** (business rule): The system shall, on PF5 from the authorization detail view, switch the authorization's fraud status (fraud confirmed becomes removed 'R', anything else becomes fraud confirmed 'F') and send the updated authorization with the account and customer number to the fraud service. *As built today:* When a user presses PF5 on the authorization detail screen, the system shall flip the selected authorization's fraud status (fraud-confirmed becomes fraud-removed 'R', otherwise it becomes fraud-confirmed 'F') and send the updated authorization with the account and customer number to the fraud service. Rules: CADFM-BR-124.
- **CADFM-REQ-F-125** (business rule): The system shall, once the fraud service reports success ('S'), save the updated authorization with today's date (month/day/year) as its fraud report date. It then shows 'AUTH FRAUD REMOVED...' when fraud was removed and 'AUTH MARKED FRAUD...' otherwise. *As built today:* When the fraud service reports success ('S'), the system shall replace the stored pending authorization detail with the updated authorization, including the fraud report date stamped with today's date in month/day/year form, commit the work, and show 'AUTH FRAUD REMOVED...' if fraud was removed or 'AUTH MARKED FRAUD...' otherwise. Rules: CADFM-BR-125, CADFM-BR-126.
- **CADFM-REQ-F-126** (error handling): The system shall keep the fraud service's record and the saved authorization consistent and roll back all work whenever either step fails. It shows the fraud service's message when the service reports failure ('F'), no message when the service could not be called, and ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the status code when saving the authorization fails. *As built today:* If the fraud service reports failure ('F'), then the system shall roll back all work and show the message the fraud service returned (for example ' SYSTEM ERROR DB2: CODE:...' or ' UPDT ERROR DB2: CODE:...'). Rules: CADFM-BR-127, CADFM-BR-128, CADFM-BR-129.
- **CADFM-REQ-F-127** (error handling): The system shall keep the fraud service's record and the saved authorization consistent and roll back all work whenever either step fails. It shows the fraud service's message when the service reports failure ('F'), no message when the service could not be called, and ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the status code when saving the authorization fails. *As built today:* If the call to the fraud service itself fails, then the system shall roll back all work without showing any error message. Rules: CADFM-BR-130.
- **CADFM-REQ-F-128** (error handling): The system shall keep the fraud service's record and the saved authorization consistent and roll back all work whenever either step fails. It shows the fraud service's message when the service reports failure ('F'), no message when the service could not be called, and ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the status code when saving the authorization fails. *As built today:* If the fraud service succeeds but saving the updated authorization detail fails, then the system shall roll back all work, including the fraud service's update, set the error flag and show ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the database status code. Rules: CADFM-BR-131, CADFM-BR-132.

### Business rules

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

### Key entities

- AUTHFRDS (table)
- CIPAUDTY (working storage)
- CIPAUSMY (working storage)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSMSG02Y (working storage)

### Needs clarification

- SME-142: If the call to the fraud service fails abnormally when an authorization is marked or unmarked as fraud, what should the operator see, and should the authorization detail remain unchanged? (Business analyst / Fraud operations) On CADFM-BR-125, CADFM-BR-127, CADFM-BR-131.
- SME-143: The fraud-tagging failure message ends with 'ROLLBACK\|\|'. Is '\|\|' meant to be part of the message? And if saving the authorization detail fails after the fraud service has already recorded the change, is the fraud record actually rolled back? (Fraud operations / Technical lead) On CADFM-BR-125, CADFM-BR-127, CADFM-BR-131.
- SME-145: When recording a fraud entry fails for a reason other than it already existing, or when updating an existing fraud entry fails, what status and message should be returned? (Fraud operations / Technical lead) On CADFM-BR-126.
- DEF-063: Is this intended? When the fraud program fails or the save is rolled back, the screen still shows the toggled fraud status from the in-memory record, so the operator sees a change that was not saved. A failed call also gives no message. The re-read result is not checked either, so PF5 toggles and sends whatever record is in memory even when the authorization was not found. (Subject-matter expert) On CADFM-BR-132.
- DEF-089: Is this intended? When the call to the fraud service fails (EIBRESP not NORMAL), the work is rolled back but no message is set, so the user gets no sign that the fraud marking did not happen. (Subject-matter expert) On CADFM-BR-125, CADFM-BR-127, CADFM-BR-131.

### Decision table gaps

- Outcome of PF5 fraud marking: No rule says what happens if the fraud service returns a status other than 'S' or 'F'.
