# Feature specification: Answer account inquiry requests

**Feature:** CADFM-C07 · Card Authorization Decision and Fraud Management · Card Authorization Control

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CADFM-C07)

As a requesting system, I want to send an account inquiry message and receive the account's details or an error reply, so that I can show account status, balance and limits.

Answers account inquiry requests sent by other systems with the account's status, balance, limits, dates and cycle totals, or with an 'INVALID REQUEST PARAMETERS ' reply when the request is not valid or the account does not exist. It must never send account details for a request that is not a valid 'INQA' inquiry, and an unexpected failure to read accounts must be reported and stop the service.

**Acceptance scenarios:**

1. **Given** function code (WS-FUNC): 'INQA'; account key (WS-KEY): 00000000011; account 00000000011 in ACCTDAT: exists, status 'Y', balance 1250.00, credit limit 5000.00, **when** the account key is greater than zero, and the account exists, THE Account Inquiry processes these inputs, **then** A reply goes on 'CARD.DEMO.REPLY.ACCT' with labelled fields for the account: id 00000000011, status 'Y', balance 1250.00, credit limit 5000.00, cash limit, open/expiry/reissue dates, 'CREDIT BAL : ', 'DEBIT BAL : ' and 'GROUP ID : '. (CADFM-C07-AC-01)
2. **Given** function: 'INQA'; account: 00000000100; account file: disabled, **when** the account inquiry service processes these inputs, **then** An error record 'ERROR WHILE READING ACCTF' with the response code is put on CARD.DEMO.ERROR and no reply is sent. (CADFM-C07-AC-02)
3. **Given** requests waiting: 5; first request: read fails with a disabled file, **when** the account inquiry service processes these inputs, **then** The transaction ends after the first request; the other 4 stay on the queue. (CADFM-C07-AC-03)
4. **Given** error queue: opened; input queue: opened; reply queue CARD.DEMO.REPLY.ACCT: open failed, **when** the account inquiry service processes these inputs, **then** 'OUT MQOPEN ERR' is put on the error queue; the input and error queues are closed, the reply queue is not, and the transaction returns. (CADFM-C07-AC-04)
5. **Given** request message ID: M1; request correlation ID: C1, **when** the account inquiry service processes these inputs, **then** The reply carries message ID M1 and correlation ID C1, 1000 bytes long, committed with the unit of work. (CADFM-C07-AC-05)
6. **Given** an inquiry with function code 'INQA' and account id 00000000099, and no account 00000000099 exists, **when** the inquiry is processed, **then** the reply states 'INVALID REQUEST PARAMETERS ' with account id 00000000099 and contains no account details (CADFM-C07-AC-06)
7. **Given** an inquiry with function code 'INQB' and account id 00000000011, **when** the inquiry is processed, **then** the reply states 'INVALID REQUEST PARAMETERS ' with account id 00000000011 and function code 'INQB', and the account is not read (CADFM-C07-AC-07)
8. **Given** an inquiry with function code 'INQA' and account id 0, **when** the inquiry is processed, **then** the reply states 'INVALID REQUEST PARAMETERS ' with account id 0 and function code 'INQA' (CADFM-C07-AC-08)
9. **Given** an account inquiry request naming reply-to queue 'OTHER.REPLY.QUEUE', **when** the reply is sent, **then** the reply is put on 'CARD.DEMO.REPLY.ACCT' and nothing is put on 'OTHER.REPLY.QUEUE' (CADFM-C07-AC-09)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C07-N-01**: The system shall answer a valid account inquiry (function 'INQA', account number greater than zero) for an existing account with its id, status, balance, limits, dates, cycle credit and debit, and group id. (restates CADFM-REQ-F-042)
- **CADFM-C07-N-02**: The system shall answer 'INVALID REQUEST PARAMETERS ' with the account id when a valid inquiry names an account that does not exist, and with the account id and function code when the function is not 'INQA' or the account number is not greater than zero. (restates CADFM-REQ-F-043, CADFM-REQ-F-044)
- **CADFM-C07-N-03**: The system shall report 'ERROR WHILE READING ACCTF' with the response and reason codes and the request source to the error channel, and stop answering inquiries for the run, when an account cannot be read for a reason other than not existing. (restates CADFM-REQ-F-045, CADFM-REQ-F-046)
- **CADFM-C07-N-04**: The system shall release every connection it opened whenever the inquiry service ends, normally or after an error. (restates CADFM-REQ-F-047)
- **CADFM-C07-N-05**: The system shall deliver every account inquiry reply to the account reply channel, matched to its request by the request's message and correlation IDs. (restates CADFM-REQ-F-048, CADFM-REQ-F-049)

## Requirements

### Functional requirements

- **CADFM-REQ-F-042** (business rule): The system shall answer a valid account inquiry (function 'INQA', account number greater than zero) for an existing account with its id, status, balance, limits, dates, cycle credit and debit, and group id. *As built today:* When the function code is 'INQA', the account key is greater than zero, and the account exists, the system shall read the account from the account file by account key and send a labelled reply with its id, status, balance, limits, dates, cycle credit and debit, and group id. Rules: CADFM-BR-040.
- **CADFM-REQ-F-043** (business rule): The system shall answer 'INVALID REQUEST PARAMETERS ' with the account id when a valid inquiry names an account that does not exist, and with the account id and function code when the function is not 'INQA' or the account number is not greater than zero. *As built today:* If the requested account is not found for a valid 'INQA' inquiry, then the system shall send a reply stating 'INVALID REQUEST PARAMETERS ' with the requested account id. Rules: CADFM-BR-041.
- **CADFM-REQ-F-044** (business rule): The system shall answer 'INVALID REQUEST PARAMETERS ' with the account id when a valid inquiry names an account that does not exist, and with the account id and function code when the function is not 'INQA' or the account number is not greater than zero. *As built today:* If the function code is not 'INQA' or the account key is not greater than zero, then the system shall send a reply stating 'INVALID REQUEST PARAMETERS ' with the supplied account id and function code. Rules: CADFM-BR-042.
- **CADFM-REQ-F-045** (error handling): The system shall report 'ERROR WHILE READING ACCTF' with the response and reason codes and the request source to the error channel, and stop answering inquiries for the run, when an account cannot be read for a reason other than not existing. *As built today:* If an 'INQA' read of the account file returns anything other than found or not found, then the system shall put an error record on CARD.DEMO.ERROR holding the message 'ERROR WHILE READING ACCTFILE' (cut to 'ERROR WHILE READING ACCTF'), the response and reason codes and the input queue name. Rules: CADFM-BR-043.
- **CADFM-REQ-F-046** (error handling): The system shall report 'ERROR WHILE READING ACCTF' with the response and reason codes and the request source to the error channel, and stop answering inquiries for the run, when an account cannot be read for a reason other than not existing. *As built today:* When that account file error occurs, the system shall close its open queues and end the transaction, leaving any further request messages on the input queue unprocessed in this run. Rules: CADFM-BR-044.
- **CADFM-REQ-F-047** (design note): The system shall release every connection it opened whenever the inquiry service ends, normally or after an error. *As built today:* When the account inquiry service ends, normally or after an error, the system shall close only the queues it managed to open (input, reply, error) and then return control to CICS. Rules: CADFM-BR-045.
- **CADFM-REQ-F-048** (design note): The system shall deliver every account inquiry reply to the account reply channel, matched to its request by the request's message and correlation IDs. *As built today:* The system shall send every account inquiry reply to the fixed queue CARD.DEMO.REPLY.ACCT, ignoring the reply-to queue named in the request. Rules: CADFM-BR-046.
- **CADFM-REQ-F-049** (design note): The system shall deliver every account inquiry reply to the account reply channel, matched to its request by the request's message and correlation IDs. *As built today:* The system shall give each account inquiry reply the request's message ID and correlation ID, string format, the queue manager's character set and a fixed length of 1000 bytes, and put it under syncpoint. Rules: CADFM-BR-047.

### Business rules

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

### Key entities

- CVACT01Y (file record)

### Needs clarification

- SME-052: The account inquiry reply names only the 'ACCOUNT ID : ' and 'BALANCE : ' labels. What is the exact label for each of the other nine fields: active status, credit limit, cash credit limit, open date, expiry date, reissue date, current-cycle credit, current-cycle debit and group ID? (Integration team) On CADFM-BR-040, CADFM-BR-041, CADFM-BR-042.
- SME-053: This message path is described as card authorization request and response routing, but its rules cover only an account inquiry service. Should the card authorization decision rules be captured separately? (Business analyst, card authorization) On CADFM-BR-040, CADFM-BR-041, CADFM-BR-042.
- SME-054: Reviewers disagreed on priority. Should the account inquiry, which returns a snapshot of the account record, be treated as a top-priority (P0) rule? (Business analyst) On CADFM-BR-040.
- SME-055: Should account inquiry replies go to the reply queue the requester names, or always to the fixed queue CARD.DEMO.REPLY.ACCT? Today the requester's reply queue is saved but never used. (Integration architect) On CADFM-BR-047.
- SME-056: When the account inquiry hits a file error, should the request message go back on the queue to be retried, or be consumed? Today it is consumed. (Business analyst) On CADFM-BR-044.
- SME-057: When the account inquiry service fails to close a queue as it shuts down, what should it do? Today it retries the shutdown repeatedly. Should the failure be logged once and then ignored, and should failures to close the input and output queues also be reported to CARD.DEMO.ERROR? (Operations) On CADFM-BR-045.
- DEF-179: Is this intended? The error record for a failed account read carries a blank paragraph name and the message truncated to 'ERROR WHILE READING ACCTF', because the message field holds 25 characters and the paragraph field is only set on the RETRIEVE failure path. (Subject-matter expert) On CADFM-BR-044.
- DEF-181: Is this intended? Open flags are never reset after a close, so when a close fails the routine re-enters termination and tries the same close again, which can loop; a failed reply-queue close also reports the input queue's name. (Subject-matter expert) On CADFM-BR-045.
- DEF-186: Confirm this is deliberate: The requester's reply-to queue is captured but never used, so a requester expecting its reply on its own queue never receives it. (Subject-matter expert) On CADFM-BR-047.

### Decision table gaps

None.
