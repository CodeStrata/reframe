# Implementation plan: Answer account inquiry requests (CADFM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

No screens: it runs as online.

## Data model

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


## Design notes

- CADFM-BR-045: Open message-channel connections in a scoped resource (try-with-resources or equivalent) so only those actually opened are closed, on normal end and on error.
- CADFM-BR-046: The reply destination is fixed configuration (the account reply channel, 'CARD.DEMO.REPLY.ACCT' today); the request's reply-to field is ignored.
- CADFM-BR-047: Replies are text messages of fixed 1000-byte length carrying the request's message ID and correlation ID so the requester can match them, sent transactionally with the processing of the request.

## Decision tables

#### Account inquiry reply

| Function code is 'INQA' | Account key greater than zero | Account file read result | Reply or error | Rule |
|---|---|---|---|---|
| Yes | Yes | Found | Reply with account id, status, balance, limits, dates, cycle credit and debit, group id | CADFM-BR-040 |
| Yes | Yes | Not found | Reply 'INVALID REQUEST PARAMETERS ' with the requested account id | CADFM-BR-041 |
| No | Any | Not read | Reply 'INVALID REQUEST PARAMETERS ' with the supplied account id and function code | CADFM-BR-042 |
| Any | No | Not read | Reply 'INVALID REQUEST PARAMETERS ' with the supplied account id and function code | CADFM-BR-042 |
| Yes | Yes | Other error | Error record 'ERROR WHILE READING ACCTF' on CARD.DEMO.ERROR; close queues and end transaction | CADFM-BR-043 |

