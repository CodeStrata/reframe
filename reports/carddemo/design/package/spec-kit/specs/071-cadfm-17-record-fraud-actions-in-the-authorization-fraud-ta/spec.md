# Feature specification: Record fraud actions in the authorization fraud table

**Feature:** CADFM-C17 · Card Authorization Decision and Fraud Management · Card Authorization Control

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CADFM-C17)

As a fraud analyst, I want every fraud marking or removal recorded against the authorization in the fraud table, so that there is a dated record of each authorization's fraud status.

Keeps a dated fraud record for each authorization that is marked as fraud or has its fraud mark removed, holding the authorization's details, the account and customer, the latest action and the date it was reported. Each authorization, identified by card number and authorization date and time, has at most one fraud record, which is updated on later actions. Every outcome returns a clear success or failure status and message to the screen that asked for it.

**Acceptance scenarios:**

1. **Given** Card number: 4111111111111111; Fraud action: F; Account ID: 00000000011; Customer ID: 000000001, **when** the fraud recording program processes these inputs, **then** A fraud row is added for the card and authorization with fraud flag 'F', account 00000000011, customer 000000001 and today's report date. (CADFM-C17-AC-01)
2. **Given** Authorization original date: 260530; Stored authorization time: 857777876, **when** the fraud recording program processes these inputs, **then** The authorization timestamp is 26-05-30 14.22.21.123 (999999999 - 857777876 = 142222123). (CADFM-C17-AC-02)
3. **Given** Existing fraud row for card and timestamp: none; Fraud action: F, **when** the fraud recording program processes these inputs, **then** Status 'S', message 'ADD SUCCESS'. (CADFM-C17-AC-03)
4. **Given** Existing fraud row: yes; Fraud action: R, **when** the fraud recording program processes these inputs, **then** Status 'S', message 'UPDT SUCCESS'. (CADFM-C17-AC-04)
5. **Given** A fraud row already exists for card number 4111111111111111 and authorization timestamp 26-11-30 14.25.07 plus milliseconds, with fraud flag 'F' and an earlier fraud report date, **when** Action 'R' is recorded for that same authorization, **then** Adding the row is rejected as a duplicate (SQLCODE -803), and the existing row's fraud flag is updated to 'R' and its fraud report date to today, without adding a second row (CADFM-C17-AC-05)
6. **Given** No fraud row exists for the authorization, and adding the row fails with an SQLCODE other than -803, **when** Action 'F' is recorded for the authorization, **then** Status 'F' is returned with the message ' SYSTEM ERROR DB2: CODE:' followed by the SQLCODE, ', STATE: ' and the SQLSTATE (CADFM-C17-AC-06)
7. **Given** A fraud row already exists for the authorization's card number and timestamp, and updating that row fails, **when** Action 'R' is recorded for the authorization, **then** Status 'F' is returned with the message ' UPDT ERROR DB2: CODE:' followed by the SQLCODE, ', STATE: ' and the SQLSTATE (CADFM-C17-AC-07)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C17-N-01**: The system shall record every fraud marking ('F') or removal ('R') against the authorization, with the authorization's details, the action as the fraud flag, the account and customer IDs, and today's date (month/day/year) as the fraud report date. The authorization is identified by its card number and its authorization date and time. (restates CADFM-REQ-F-129, CADFM-REQ-F-130)
- **CADFM-C17-N-02**: The system shall keep one fraud record per authorization. The first action adds it and confirms with status 'S' and 'ADD SUCCESS'. A later action updates that record's fraud flag and fraud report date to today and confirms with status 'S' and 'UPDT SUCCESS'. (restates CADFM-REQ-F-131, CADFM-REQ-F-132, CADFM-REQ-F-133)
- **CADFM-C17-N-03**: The system shall return status 'F' when the fraud record cannot be saved: ' SYSTEM ERROR DB2: CODE:' when adding fails, or ' UPDT ERROR DB2: CODE:' when updating fails, each followed by the database error code, ', STATE: ' and the database state. (restates CADFM-REQ-F-134, CADFM-REQ-F-135)

## Requirements

### Functional requirements

- **CADFM-REQ-F-129** (business rule): The system shall record every fraud marking ('F') or removal ('R') against the authorization, with the authorization's details, the action as the fraud flag, the account and customer IDs, and today's date (month/day/year) as the fraud report date. The authorization is identified by its card number and its authorization date and time. *As built today:* When an authorization is marked as fraud ('F') or its fraud mark is removed ('R'), the system shall add a row to the authorization fraud table holding the authorization's details, the fraud action as the fraud flag, the account and customer IDs, and today's date in month/day/year form as the fraud report date. Rules: CADFM-BR-133, CADFM-BR-126.
- **CADFM-REQ-F-130** (design note): The system shall record every fraud marking ('F') or removal ('R') against the authorization, with the authorization's details, the action as the fraud flag, the account and customer IDs, and today's date (month/day/year) as the fraud report date. The authorization is identified by its card number and its authorization date and time. *As built today:* The system shall identify the authorization in the fraud table by card number and an authorization timestamp built from the authorization's original date and its time of day (999999999 minus the stored complemented time), in the form YY-MM-DD HH.MI.SS plus milliseconds. Rules: CADFM-BR-134, CADFM-BR-135.
- **CADFM-REQ-F-131** (business rule): The system shall keep one fraud record per authorization. The first action adds it and confirms with status 'S' and 'ADD SUCCESS'. A later action updates that record's fraud flag and fraud report date to today and confirms with status 'S' and 'UPDT SUCCESS'. *As built today:* When the fraud row is added successfully, the system shall return status 'S' with the message 'ADD SUCCESS'. Rules: CADFM-BR-136.
- **CADFM-REQ-F-132** (business rule): The system shall keep one fraud record per authorization. The first action adds it and confirms with status 'S' and 'ADD SUCCESS'. A later action updates that record's fraud flag and fraud report date to today and confirms with status 'S' and 'UPDT SUCCESS'. *As built today:* When a fraud row already exists for the same card number and authorization timestamp (duplicate, SQLCODE -803), the system shall instead update that row's fraud flag to the requested action and its fraud report date to today. Rules: CADFM-BR-137.
- **CADFM-REQ-F-133** (business rule): The system shall keep one fraud record per authorization. The first action adds it and confirms with status 'S' and 'ADD SUCCESS'. A later action updates that record's fraud flag and fraud report date to today and confirms with status 'S' and 'UPDT SUCCESS'. *As built today:* When the existing fraud row is updated successfully, the system shall return status 'S' with the message 'UPDT SUCCESS'. Rules: CADFM-BR-138.
- **CADFM-REQ-F-134** (error handling): The system shall return status 'F' when the fraud record cannot be saved: ' SYSTEM ERROR DB2: CODE:' when adding fails, or ' UPDT ERROR DB2: CODE:' when updating fails, each followed by the database error code, ', STATE: ' and the database state. *As built today:* If adding the fraud row fails for any reason other than a duplicate, then the system shall return status 'F' with the message ' SYSTEM ERROR DB2: CODE:' followed by the SQLCODE, ', STATE: ' and the SQLSTATE. Rules: CADFM-BR-128.
- **CADFM-REQ-F-135** (error handling): The system shall return status 'F' when the fraud record cannot be saved: ' SYSTEM ERROR DB2: CODE:' when adding fails, or ' UPDT ERROR DB2: CODE:' when updating fails, each followed by the database error code, ', STATE: ' and the database state. *As built today:* If updating the existing fraud row fails, then the system shall return status 'F' with the message ' UPDT ERROR DB2: CODE:' followed by the SQLCODE, ', STATE: ' and the SQLSTATE. Rules: CADFM-BR-129.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CADFM-BR-133 | Record new authorization fraud entry | business rule | WHEN an authorization is marked as fraud ('F') or its fraud mark is removed ('R'), THE fraud recording program SHALL add a row to the authorization fraud table (CARDDEMO.AUTHFRDS) holding the authorization's details, the fraud action as the fraud flag, the account and customer IDs, and today's date as the fraud report date. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:89-139, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:141-220, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:221-244, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266 |
| CADFM-BR-126 | Stamp fraud report date with today | business rule | WHEN an authorization is marked or unmarked as fraud, THE fraud recording program SHALL stamp the authorization's fraud report date with today's date in month/day/year form, which the detail screen then saves on the pending authorization. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:89-139, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:141-220, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:221-244, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266 |
| CADFM-BR-134 | Record new authorization fraud entry | design note | THE fraud recording program SHALL identify the authorization in the fraud table by card number and an authorization timestamp built from the authorization's original date and its time (stored as 999999999 minus the time), in the form YY-MM-DD HH.MI.SS plus milliseconds. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:89-139, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:141-220, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:221-244, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266 |
| CADFM-BR-135 | Rebuild authorization timestamp from key | design note | THE Fraud Report Processing SHALL derive the authorization date from the original authorization date (`PA-AUTH-ORIG-DATE`) and the time of day as 999999999 minus the complemented time key (`PA-AUTH-TIME-9C`), and assemble them into the formatted authorization timestamp (`WS-AUTH-TS`) | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:103-105,107-111, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:103-114 |
| CADFM-BR-136 | Confirm successful fraud entry addition | business rule | WHEN the fraud row is added successfully, THE fraud recording program SHALL return status 'S' with the message 'ADD SUCCESS'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:89-139, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:141-220, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:221-244, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266 |
| CADFM-BR-137 | Update existing fraud entry on duplicate | business rule | WHEN a fraud row already exists for the same card number and authorization timestamp (DB2 duplicate, SQLCODE -803), THE fraud recording program SHALL instead update that row's fraud flag to the requested action and its fraud report date to today. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:89-139, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:141-220, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:221-244, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266 |
| CADFM-BR-138 | Confirm successful fraud entry update | business rule | WHEN the existing fraud row is updated successfully, THE fraud recording program SHALL return status 'S' with the message 'UPDT SUCCESS'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:89-139, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:141-220, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:221-244, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266 |
| CADFM-BR-128 | Fraud report/removal recorded against an authorization (insert or update) | error handling | WHEN adding the fraud row fails for any reason other than a duplicate, THE fraud recording program SHALL return status 'F' with the message ' SYSTEM ERROR DB2: CODE:' followed by the DB2 SQLCODE, ', STATE: ' and the SQLSTATE, and the detail screen then rolls back and shows that message. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:89-139, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:141-220, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:221-244, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266 |
| CADFM-BR-129 | Fraud report/removal recorded against an authorization (insert or update) | error handling | WHEN updating the existing fraud row fails, THE fraud recording program SHALL return status 'F' with the message ' UPDT ERROR DB2: CODE:' followed by the DB2 SQLCODE, ', STATE: ' and the SQLSTATE, and the detail screen then rolls back and shows that message. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:89-139, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:141-220, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:221-244, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266 |

### Key entities

- AUTHFRDS (table)
- CIPAUDTY (working storage)

### Needs clarification

- SME-145: When recording a fraud entry fails for a reason other than it already existing, or when updating an existing fraud entry fails, what status and message should be returned? (Fraud operations / Technical lead) On CADFM-BR-135, CADFM-BR-126, CADFM-BR-134, CADFM-BR-136, CADFM-BR-137, CADFM-BR-138.

### Decision table gaps

None.
