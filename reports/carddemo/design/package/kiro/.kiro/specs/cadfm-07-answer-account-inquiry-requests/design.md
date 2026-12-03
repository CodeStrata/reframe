# Design: Answer account inquiry requests (CADFM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Answers account inquiry requests sent by other systems with the account's status, balance, limits, dates and cycle totals, or with an 'INVALID REQUEST PARAMETERS ' reply when the request is not valid or the account does not exist. It must never send account details for a request that is not a valid 'INQA' inquiry, and an unexpected failure to read accounts must be reported and stop the service.

Runs as online.

## Screens and components

No screens: it runs as online.

## Data models

#### CVACT01Y

File record of COACCT01. Source: `app/cpy/CVACT01Y.cpy`.

Record `ACCOUNT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| ACCT-ACTIVE-STATUS |  | X(01) | text, 1 character |  |  |  |
| ACCT-CURR-BAL |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CASH-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-OPEN-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-EXPIRAION-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-REISSUE-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-CURR-CYC-CREDIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CURR-CYC-DEBIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-ADDR-ZIP |  | X(10) | text, 10 characters |  |  |  |
| ACCT-GROUP-ID |  | X(10) | text, 10 characters |  |  |  |
| FILLER |  | X(178) | text, 178 characters |  |  |  |


## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CADFM-BR-040 | Reply with account details when found | business rule | WHEN the function code is 'INQA', the account key is greater than zero, and the account exists, THE Account Inquiry SHALL read the account from the account file (`LIT-ACCTFILENAME`) (`ACCTDAT`) by account key and send a labelled reply with its id, status, balance, limits, dates, cycle credit and debit, and group id | medium | app/app-vsam-mq/cbl/COACCT01.cbl:390-391,393-394,396-404,406-427, app/app-vsam-mq/cbl/COACCT01.cbl:394-427 |
| CADFM-BR-041 | Reply invalid parameters for unknown account | business rule | IF the requested account is not found for a valid 'INQA' inquiry, THEN THE Account Inquiry SHALL send a reply stating 'INVALID REQUEST PARAMETERS ' with the requested account id | medium | app/app-vsam-mq/cbl/COACCT01.cbl:428-435, app/app-vsam-mq/cbl/COACCT01.cbl:428-435 |
| CADFM-BR-042 | Reject invalid inquiry request | business rule | IF the function code is not 'INQA' or the account key is not greater than zero, THEN THE Account Inquiry SHALL send a reply stating 'INVALID REQUEST PARAMETERS ' with the supplied account id and function code | medium | app/app-vsam-mq/cbl/COACCT01.cbl:448-457, app/app-vsam-mq/cbl/COACCT01.cbl:393-456 |
| CADFM-BR-043 | Unexpected account file error stops the inquiry service | error handling | WHEN an account inquiry ('INQA') read of the account file (ACCTDAT) returns anything other than found or not found, THE account inquiry service SHALL put an error record on CARD.DEMO.ERROR holding the message 'ERROR WHILE READING ACCTFILE' (cut to 'ERROR WHILE READING ACCTF'), the response and reason codes and the input queue name. | medium | app/app-vsam-mq/cbl/COACCT01.cbl:393-447, app/app-vsam-mq/cbl/COACCT01.cbl:501-536, app/app-vsam-mq/cbl/COACCT01.cbl:538-550, app/app-vsam-mq/cbl/COACCT01.cbl:58-67 |
| CADFM-BR-044 | Unexpected account file error stops the inquiry service | error handling | WHEN that account file error occurs, THE account inquiry service SHALL close its open queues and end the transaction, leaving any further request messages on the input queue unprocessed in this run. | medium | app/app-vsam-mq/cbl/COACCT01.cbl:393-447, app/app-vsam-mq/cbl/COACCT01.cbl:501-536, app/app-vsam-mq/cbl/COACCT01.cbl:538-550, app/app-vsam-mq/cbl/COACCT01.cbl:58-67 |
| CADFM-BR-045 | Termination closes only the queues that were opened | design note | WHEN the account inquiry service ends, normally or after an error, THE account inquiry service SHALL close only the queues it managed to open (input, reply, error) and then return control to CICS. | medium | app/app-vsam-mq/cbl/COACCT01.cbl:238-287, app/app-vsam-mq/cbl/COACCT01.cbl:538-550, app/app-vsam-mq/cbl/COACCT01.cbl:16-23 |
| CADFM-BR-046 | Replies are correlated to the request but always sent to a fixed reply queue | design note | THE account inquiry service SHALL send every reply to the fixed queue CARD.DEMO.REPLY.ACCT, ignoring the reply-to queue named in the request. | medium | app/app-vsam-mq/cbl/COACCT01.cbl:196-198, app/app-vsam-mq/cbl/COACCT01.cbl:255-261, app/app-vsam-mq/cbl/COACCT01.cbl:363-372, app/app-vsam-mq/cbl/COACCT01.cbl:462-499 |
| CADFM-BR-047 | Replies are correlated to the request but always sent to a fixed reply queue | design note | THE account inquiry service SHALL give each reply the request's message ID and correlation ID, string format, the queue manager's character set and a fixed length of 1000 bytes, and put it under syncpoint. | medium | app/app-vsam-mq/cbl/COACCT01.cbl:196-198, app/app-vsam-mq/cbl/COACCT01.cbl:255-261, app/app-vsam-mq/cbl/COACCT01.cbl:363-372, app/app-vsam-mq/cbl/COACCT01.cbl:462-499 |

### Worked examples

- CADFM-BR-040: function code (WS-FUNC) = 'INQA'; account key (WS-KEY) = 00000000011; account 00000000011 in ACCTDAT = exists, status 'Y', balance 1250.00, credit limit 5000.00 → A reply goes on 'CARD.DEMO.REPLY.ACCT' with labelled fields for the account: id 00000000011, status 'Y', balance 1250.00, credit limit 5000.00, cash limit, open/expiry/reissue dates, 'CREDIT BAL : ', 'DEBIT BAL : ' and 'GROUP ID : '.
- CADFM-BR-043: function = 'INQA'; account = 00000000100; account file = disabled → An error record 'ERROR WHILE READING ACCTF' with the response code is put on CARD.DEMO.ERROR and no reply is sent.
- CADFM-BR-044: requests waiting = 5; first request = read fails with a disabled file → The transaction ends after the first request; the other 4 stay on the queue.
- CADFM-BR-045: error queue = opened; input queue = opened; reply queue CARD.DEMO.REPLY.ACCT = open failed → 'OUT MQOPEN ERR' is put on the error queue; the input and error queues are closed, the reply queue is not, and the transaction returns.
- CADFM-BR-047: request message ID = M1; request correlation ID = C1 → The reply carries message ID M1 and correlation ID C1, 1000 bytes long, committed with the unit of work.

## Decision tables

#### Account inquiry reply

| Function code is 'INQA' | Account key greater than zero | Account file read result | Reply or error | Rule |
|---|---|---|---|---|
| Yes | Yes | Found | Reply with account id, status, balance, limits, dates, cycle credit and debit, group id | CADFM-BR-040 |
| Yes | Yes | Not found | Reply 'INVALID REQUEST PARAMETERS ' with the requested account id | CADFM-BR-041 |
| No | Any | Not read | Reply 'INVALID REQUEST PARAMETERS ' with the supplied account id and function code | CADFM-BR-042 |
| Any | No | Not read | Reply 'INVALID REQUEST PARAMETERS ' with the supplied account id and function code | CADFM-BR-042 |
| Yes | Yes | Other error | Error record 'ERROR WHILE READING ACCTF' on CARD.DEMO.ERROR; close queues and end transaction | CADFM-BR-043 |


## Design notes

- CADFM-BR-045: Open message-channel connections in a scoped resource (try-with-resources or equivalent) so only those actually opened are closed, on normal end and on error.
- CADFM-BR-046: The reply destination is fixed configuration (the account reply channel, 'CARD.DEMO.REPLY.ACCT' today); the request's reply-to field is ignored.
- CADFM-BR-047: Replies are text messages of fixed 1000-byte length carrying the request's message ID and correlation ID so the requester can match them, sent transactionally with the processing of the request.

## Open questions

- SME-052: The account inquiry reply names only the 'ACCOUNT ID : ' and 'BALANCE : ' labels. What is the exact label for each of the other nine fields: active status, credit limit, cash credit limit, open date, expiry date, reissue date, current-cycle credit, current-cycle debit and group ID? (Integration team) On CADFM-BR-040, CADFM-BR-041, CADFM-BR-042.
- SME-053: This message path is described as card authorization request and response routing, but its rules cover only an account inquiry service. Should the card authorization decision rules be captured separately? (Business analyst, card authorization) On CADFM-BR-040, CADFM-BR-041, CADFM-BR-042.
- SME-054: Reviewers disagreed on priority. Should the account inquiry, which returns a snapshot of the account record, be treated as a top-priority (P0) rule? (Business analyst) On CADFM-BR-040.
- SME-055: Should account inquiry replies go to the reply queue the requester names, or always to the fixed queue CARD.DEMO.REPLY.ACCT? Today the requester's reply queue is saved but never used. (Integration architect) On CADFM-BR-047.
- SME-056: When the account inquiry hits a file error, should the request message go back on the queue to be retried, or be consumed? Today it is consumed. (Business analyst) On CADFM-BR-044.
- SME-057: When the account inquiry service fails to close a queue as it shuts down, what should it do? Today it retries the shutdown repeatedly. Should the failure be logged once and then ignored, and should failures to close the input and output queues also be reported to CARD.DEMO.ERROR? (Operations) On CADFM-BR-045.
- DEF-179: Is this intended? The error record for a failed account read carries a blank paragraph name and the message truncated to 'ERROR WHILE READING ACCTF', because the message field holds 25 characters and the paragraph field is only set on the RETRIEVE failure path. (Subject-matter expert) On CADFM-BR-044.
- DEF-181: Is this intended? Open flags are never reset after a close, so when a close fails the routine re-enters termination and tries the same close again, which can loop; a failed reply-queue close also reports the input queue's name. (Subject-matter expert) On CADFM-BR-045.
- DEF-186: Confirm this is deliberate: The requester's reply-to queue is captured but never used, so a requester expecting its reply on its own queue never receives it. (Subject-matter expert) On CADFM-BR-047.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (9 in all).