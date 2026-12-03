# Design: Record fraud actions in the authorization fraud table (CADFM-C17)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Keeps a dated fraud record for each authorization that is marked as fraud or has its fraud mark removed, holding the authorization's details, the account and customer, the latest action and the date it was reported. Each authorization, identified by card number and authorization date and time, has at most one fraud record, which is updated on later actions. Every outcome returns a clear success or failure status and message to the screen that asked for it.

Runs as online. Journeys: J08.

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