# Implementation plan: Record fraud actions in the authorization fraud table (CADFM-C17)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Authorization details (S-AUTH-DETAIL)

See the full decision, processing codes, fraud status and merchant of one pending authorization, step to the account's next authorization, and mark or clear fraud on it.

Prototype: `ui-reference/index.html#/S-AUTH-DETAIL`. Replaces the legacy screens COPAU1A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Confirm fraud change | dialog | New: states the authorization (card, amount, merchant) and the change about to be made; Confirm (Enter) / Cancel (Escape) |  |  | CADFM-REQ-F-129, CADFM-REQ-F-130, CADFM-REQ-F-131, CADFM-REQ-F-132, CADFM-REQ-F-133, CADFM-REQ-F-134, CADFM-REQ-F-135 |

Also in its journeys, with nothing of this capability: Pending authorizations (S-AUTH-LIST).

## Data model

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

## Design notes

- CADFM-BR-134: The fraud record store needs a unique key of card number plus authorization timestamp (YY-MM-DD HH.MI.SS plus milliseconds), so that an authorization has at most one fraud record. The duplicate-key rejection on insert is what triggers the update path, so use an upsert or an insert-then-update on a unique-constraint violation.
- CADFM-BR-135: The legacy authorization stores its time of day complemented (999999999 minus the time) so that newer authorizations sort first. The new application should store the real authorization timestamp and sort newest-first in its queries. When migrating legacy data, rebuild the timestamp from the original authorization date and 999999999 minus the complemented time, so fraud records stay linked to the right authorization.

## Decision tables

#### Fraud table recording result

| Adding the fraud row | Updating the existing fraud row | Status and message returned | Rule |
|---|---|---|---|
| Succeeds | Not attempted | Status 'S', 'ADD SUCCESS' | CADFM-BR-136 |
| Duplicate (SQLCODE -803) | Succeeds | Status 'S', 'UPDT SUCCESS' | CADFM-BR-138 |
| Duplicate (SQLCODE -803) | Fails | Status 'F', ' UPDT ERROR DB2: CODE:' with SQLCODE and SQLSTATE | CADFM-BR-129 |
| Fails for any other reason | Not attempted | Status 'F', ' SYSTEM ERROR DB2: CODE:' with SQLCODE and SQLSTATE | CADFM-BR-128 |

