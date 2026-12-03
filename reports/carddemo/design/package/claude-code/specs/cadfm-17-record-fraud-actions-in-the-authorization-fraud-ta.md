# Record fraud actions in the authorization fraud table (CADFM-C17)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Card Authorization Decision and Fraud Management · runs as online · risk high

## Introduction

Keeps a dated fraud record for each authorization that is marked as fraud or has its fraud mark removed, holding the authorization's details, the account and customer, the latest action and the date it was reported. Each authorization, identified by card number and authorization date and time, has at most one fraud record, which is updated on later actions. Every outcome returns a clear success or failure status and message to the screen that asked for it.

**User story:** As a fraud analyst, I want every fraud marking or removal recorded against the authorization in the fraud table, so that there is a dated record of each authorization's fraud status.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C17-N-01**: The system shall record every fraud marking ('F') or removal ('R') against the authorization, with the authorization's details, the action as the fraud flag, the account and customer IDs, and today's date (month/day/year) as the fraud report date. The authorization is identified by its card number and its authorization date and time. (restates CADFM-REQ-F-129, CADFM-REQ-F-130)
- **CADFM-C17-N-02**: The system shall keep one fraud record per authorization. The first action adds it and confirms with status 'S' and 'ADD SUCCESS'. A later action updates that record's fraud flag and fraud report date to today and confirms with status 'S' and 'UPDT SUCCESS'. (restates CADFM-REQ-F-131, CADFM-REQ-F-132, CADFM-REQ-F-133)
- **CADFM-C17-N-03**: The system shall return status 'F' when the fraud record cannot be saved: ' SYSTEM ERROR DB2: CODE:' when adding fails, or ' UPDT ERROR DB2: CODE:' when updating fails, each followed by the database error code, ', STATE: ' and the database state. (restates CADFM-REQ-F-134, CADFM-REQ-F-135)

## Requirements

### Requirement 1: CADFM-REQ-F-129 (business rule)

**Business need (CADFM-C17-N-01):** The system shall record every fraud marking ('F') or removal ('R') against the authorization, with the authorization's details, the action as the fraud flag, the account and customer IDs, and today's date (month/day/year) as the fraud report date. The authorization is identified by its card number and its authorization date and time.

**As built today:** When an authorization is marked as fraud ('F') or its fraud mark is removed ('R'), the system shall add a row to the authorization fraud table holding the authorization's details, the fraud action as the fraud flag, the account and customer IDs, and today's date in month/day/year form as the fraud report date.

#### Acceptance criteria

1. When an authorization is marked as fraud ('F') or its fraud mark is removed ('R'), the system shall add a row to the authorization fraud table holding the authorization's details, the fraud action as the fraud flag, the account and customer IDs, and today's date in month/day/year form as the fraud report date. (rules CADFM-BR-133, CADFM-BR-126)
2. GIVEN Card number: 4111111111111111; Fraud action: F; Account ID: 00000000011; Customer ID: 000000001 WHEN the fraud recording program processes these inputs THEN A fraud row is added for the card and authorization with fraud flag 'F', account 00000000011, customer 000000001 and today's report date. (CADFM-C17-AC-01; CADFM-BR-133)

### Requirement 2: CADFM-REQ-F-130 (design note)

**Business need (CADFM-C17-N-01):** The system shall record every fraud marking ('F') or removal ('R') against the authorization, with the authorization's details, the action as the fraud flag, the account and customer IDs, and today's date (month/day/year) as the fraud report date. The authorization is identified by its card number and its authorization date and time.

**As built today:** The system shall identify the authorization in the fraud table by card number and an authorization timestamp built from the authorization's original date and its time of day (999999999 minus the stored complemented time), in the form YY-MM-DD HH.MI.SS plus milliseconds.

#### Acceptance criteria

1. The system shall identify the authorization in the fraud table by card number and an authorization timestamp built from the authorization's original date and its time of day (999999999 minus the stored complemented time), in the form YY-MM-DD HH.MI.SS plus milliseconds. (rules CADFM-BR-134, CADFM-BR-135)
2. GIVEN Authorization original date: 260530; Stored authorization time: 857777876 WHEN the fraud recording program processes these inputs THEN The authorization timestamp is 26-05-30 14.22.21.123 (999999999 - 857777876 = 142222123). (CADFM-C17-AC-02; CADFM-BR-134)

### Requirement 3: CADFM-REQ-F-131 (business rule)

**Business need (CADFM-C17-N-02):** The system shall keep one fraud record per authorization. The first action adds it and confirms with status 'S' and 'ADD SUCCESS'. A later action updates that record's fraud flag and fraud report date to today and confirms with status 'S' and 'UPDT SUCCESS'.

**As built today:** When the fraud row is added successfully, the system shall return status 'S' with the message 'ADD SUCCESS'.

#### Acceptance criteria

1. When the fraud row is added successfully, the system shall return status 'S' with the message 'ADD SUCCESS'. (rules CADFM-BR-136)
2. GIVEN Existing fraud row for card and timestamp: none; Fraud action: F WHEN the fraud recording program processes these inputs THEN Status 'S', message 'ADD SUCCESS'. (CADFM-C17-AC-03; CADFM-BR-136)

### Requirement 4: CADFM-REQ-F-132 (business rule)

**Business need (CADFM-C17-N-02):** The system shall keep one fraud record per authorization. The first action adds it and confirms with status 'S' and 'ADD SUCCESS'. A later action updates that record's fraud flag and fraud report date to today and confirms with status 'S' and 'UPDT SUCCESS'.

**As built today:** When a fraud row already exists for the same card number and authorization timestamp (duplicate, SQLCODE -803), the system shall instead update that row's fraud flag to the requested action and its fraud report date to today.

#### Acceptance criteria

1. When a fraud row already exists for the same card number and authorization timestamp (duplicate, SQLCODE -803), the system shall instead update that row's fraud flag to the requested action and its fraud report date to today. (rules CADFM-BR-137)
2. GIVEN A fraud row already exists for card number 4111111111111111 and authorization timestamp 26-11-30 14.25.07 plus milliseconds, with fraud flag 'F' and an earlier fraud report date WHEN Action 'R' is recorded for that same authorization THEN Adding the row is rejected as a duplicate (SQLCODE -803), and the existing row's fraud flag is updated to 'R' and its fraud report date to today, without adding a second row (CADFM-C17-AC-05; CADFM-BR-137)

### Requirement 5: CADFM-REQ-F-133 (business rule)

**Business need (CADFM-C17-N-02):** The system shall keep one fraud record per authorization. The first action adds it and confirms with status 'S' and 'ADD SUCCESS'. A later action updates that record's fraud flag and fraud report date to today and confirms with status 'S' and 'UPDT SUCCESS'.

**As built today:** When the existing fraud row is updated successfully, the system shall return status 'S' with the message 'UPDT SUCCESS'.

#### Acceptance criteria

1. When the existing fraud row is updated successfully, the system shall return status 'S' with the message 'UPDT SUCCESS'. (rules CADFM-BR-138)
2. GIVEN Existing fraud row: yes; Fraud action: R WHEN the fraud recording program processes these inputs THEN Status 'S', message 'UPDT SUCCESS'. (CADFM-C17-AC-04; CADFM-BR-138)

### Requirement 6: CADFM-REQ-F-134 (error handling)

**Business need (CADFM-C17-N-03):** The system shall return status 'F' when the fraud record cannot be saved: ' SYSTEM ERROR DB2: CODE:' when adding fails, or ' UPDT ERROR DB2: CODE:' when updating fails, each followed by the database error code, ', STATE: ' and the database state.

**As built today:** If adding the fraud row fails for any reason other than a duplicate, then the system shall return status 'F' with the message ' SYSTEM ERROR DB2: CODE:' followed by the SQLCODE, ', STATE: ' and the SQLSTATE.

#### Acceptance criteria

1. If adding the fraud row fails for any reason other than a duplicate, then the system shall return status 'F' with the message ' SYSTEM ERROR DB2: CODE:' followed by the SQLCODE, ', STATE: ' and the SQLSTATE. (rules CADFM-BR-128)
2. GIVEN No fraud row exists for the authorization, and adding the row fails with an SQLCODE other than -803 WHEN Action 'F' is recorded for the authorization THEN Status 'F' is returned with the message ' SYSTEM ERROR DB2: CODE:' followed by the SQLCODE, ', STATE: ' and the SQLSTATE (CADFM-C17-AC-06; CADFM-BR-128)

### Requirement 7: CADFM-REQ-F-135 (error handling)

**Business need (CADFM-C17-N-03):** The system shall return status 'F' when the fraud record cannot be saved: ' SYSTEM ERROR DB2: CODE:' when adding fails, or ' UPDT ERROR DB2: CODE:' when updating fails, each followed by the database error code, ', STATE: ' and the database state.

**As built today:** If updating the existing fraud row fails, then the system shall return status 'F' with the message ' UPDT ERROR DB2: CODE:' followed by the SQLCODE, ', STATE: ' and the SQLSTATE.

#### Acceptance criteria

1. If updating the existing fraud row fails, then the system shall return status 'F' with the message ' UPDT ERROR DB2: CODE:' followed by the SQLCODE, ', STATE: ' and the SQLSTATE. (rules CADFM-BR-129)
2. GIVEN A fraud row already exists for the authorization's card number and timestamp, and updating that row fails WHEN Action 'R' is recorded for the authorization THEN Status 'F' is returned with the message ' UPDT ERROR DB2: CODE:' followed by the SQLCODE, ', STATE: ' and the SQLSTATE (CADFM-C17-AC-07; CADFM-BR-129)

## Screens and components

### Authorization details (S-AUTH-DETAIL)

See the full decision, processing codes, fraud status and merchant of one pending authorization, step to the account's next authorization, and mark or clear fraud on it.

Prototype: `ui-reference/index.html#/S-AUTH-DETAIL`. Replaces the legacy screens COPAU1A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Confirm fraud change | dialog | New: states the authorization (card, amount, merchant) and the change about to be made; Confirm (Enter) / Cancel (Escape) |  |  | CADFM-REQ-F-129, CADFM-REQ-F-130, CADFM-REQ-F-131, CADFM-REQ-F-132, CADFM-REQ-F-133, CADFM-REQ-F-134, CADFM-REQ-F-135 |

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

- CIPAUDTY (working storage of COPAUS2C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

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

### Worked examples

- CADFM-BR-133: Card number = 4111111111111111; Fraud action = F; Account ID = 00000000011; Customer ID = 000000001 → A fraud row is added for the card and authorization with fraud flag 'F', account 00000000011, customer 000000001 and today's report date.
- CADFM-BR-134: Authorization original date = 260530; Stored authorization time = 857777876 → The authorization timestamp is 26-05-30 14.22.21.123 (999999999 - 857777876 = 142222123).
- CADFM-BR-136: Existing fraud row for card and timestamp = none; Fraud action = F → Status 'S', message 'ADD SUCCESS'.
- CADFM-BR-138: Existing fraud row = yes; Fraud action = R → Status 'S', message 'UPDT SUCCESS'.

## Decision tables

#### Fraud table recording result

| Adding the fraud row | Updating the existing fraud row | Status and message returned | Rule |
|---|---|---|---|
| Succeeds | Not attempted | Status 'S', 'ADD SUCCESS' | CADFM-BR-136 |
| Duplicate (SQLCODE -803) | Succeeds | Status 'S', 'UPDT SUCCESS' | CADFM-BR-138 |
| Duplicate (SQLCODE -803) | Fails | Status 'F', ' UPDT ERROR DB2: CODE:' with SQLCODE and SQLSTATE | CADFM-BR-129 |
| Fails for any other reason | Not attempted | Status 'F', ' SYSTEM ERROR DB2: CODE:' with SQLCODE and SQLSTATE | CADFM-BR-128 |


## Design notes

- CADFM-BR-134: The fraud record store needs a unique key of card number plus authorization timestamp (YY-MM-DD HH.MI.SS plus milliseconds), so that an authorization has at most one fraud record. The duplicate-key rejection on insert is what triggers the update path, so use an upsert or an insert-then-update on a unique-constraint violation.
- CADFM-BR-135: The legacy authorization stores its time of day complemented (999999999 minus the time) so that newer authorizations sort first. The new application should store the real authorization timestamp and sort newest-first in its queries. When migrating legacy data, rebuild the timestamp from the original authorization date and 999999999 minus the complemented time, so fraud records stay linked to the right authorization.

## Open questions

- SME-145: When recording a fraud entry fails for a reason other than it already existing, or when updating an existing fraud entry fails, what status and message should be returned? (Fraud operations / Technical lead) On CADFM-BR-135, CADFM-BR-126, CADFM-BR-134, CADFM-BR-136, CADFM-BR-137, CADFM-BR-138.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (7 in all).
