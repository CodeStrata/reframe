# Requirements: Answer account inquiry requests (CADFM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Card Authorization Decision and Fraud Management · runs as online · risk high

## Introduction

Answers account inquiry requests sent by other systems with the account's status, balance, limits, dates and cycle totals, or with an 'INVALID REQUEST PARAMETERS ' reply when the request is not valid or the account does not exist. It must never send account details for a request that is not a valid 'INQA' inquiry, and an unexpected failure to read accounts must be reported and stop the service.

**User story:** As a requesting system, I want to send an account inquiry message and receive the account's details or an error reply, so that I can show account status, balance and limits.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C07-N-01**: The system shall answer a valid account inquiry (function 'INQA', account number greater than zero) for an existing account with its id, status, balance, limits, dates, cycle credit and debit, and group id. (restates CADFM-REQ-F-042)
- **CADFM-C07-N-02**: The system shall answer 'INVALID REQUEST PARAMETERS ' with the account id when a valid inquiry names an account that does not exist, and with the account id and function code when the function is not 'INQA' or the account number is not greater than zero. (restates CADFM-REQ-F-043, CADFM-REQ-F-044)
- **CADFM-C07-N-03**: The system shall report 'ERROR WHILE READING ACCTF' with the response and reason codes and the request source to the error channel, and stop answering inquiries for the run, when an account cannot be read for a reason other than not existing. (restates CADFM-REQ-F-045, CADFM-REQ-F-046)
- **CADFM-C07-N-04**: The system shall release every connection it opened whenever the inquiry service ends, normally or after an error. (restates CADFM-REQ-F-047)
- **CADFM-C07-N-05**: The system shall deliver every account inquiry reply to the account reply channel, matched to its request by the request's message and correlation IDs. (restates CADFM-REQ-F-048, CADFM-REQ-F-049)

## Requirements

### Requirement 1: CADFM-REQ-F-042 (business rule)

**Business need (CADFM-C07-N-01):** The system shall answer a valid account inquiry (function 'INQA', account number greater than zero) for an existing account with its id, status, balance, limits, dates, cycle credit and debit, and group id.

**As built today:** When the function code is 'INQA', the account key is greater than zero, and the account exists, the system shall read the account from the account file by account key and send a labelled reply with its id, status, balance, limits, dates, cycle credit and debit, and group id.

#### Acceptance criteria

1. When the function code is 'INQA', the account key is greater than zero, and the account exists, the system shall read the account from the account file by account key and send a labelled reply with its id, status, balance, limits, dates, cycle credit and debit, and group id. (rules CADFM-BR-040)
2. GIVEN function code (WS-FUNC): 'INQA'; account key (WS-KEY): 00000000011; account 00000000011 in ACCTDAT: exists, status 'Y', balance 1250.00, credit limit 5000.00 WHEN the account key is greater than zero, and the account exists, THE Account Inquiry processes these inputs THEN A reply goes on 'CARD.DEMO.REPLY.ACCT' with labelled fields for the account: id 00000000011, status 'Y', balance 1250.00, credit limit 5000.00, cash limit, open/expiry/reissue dates, 'CREDIT BAL : ', 'DEBIT BAL : ' and 'GROUP ID : '. (CADFM-C07-AC-01; CADFM-BR-040)

### Requirement 2: CADFM-REQ-F-043 (business rule)

**Business need (CADFM-C07-N-02):** The system shall answer 'INVALID REQUEST PARAMETERS ' with the account id when a valid inquiry names an account that does not exist, and with the account id and function code when the function is not 'INQA' or the account number is not greater than zero.

**As built today:** If the requested account is not found for a valid 'INQA' inquiry, then the system shall send a reply stating 'INVALID REQUEST PARAMETERS ' with the requested account id.

#### Acceptance criteria

1. If the requested account is not found for a valid 'INQA' inquiry, then the system shall send a reply stating 'INVALID REQUEST PARAMETERS ' with the requested account id. (rules CADFM-BR-041)
2. GIVEN an inquiry with function code 'INQA' and account id 00000000099, and no account 00000000099 exists WHEN the inquiry is processed THEN the reply states 'INVALID REQUEST PARAMETERS ' with account id 00000000099 and contains no account details (CADFM-C07-AC-06; CADFM-BR-041)

### Requirement 3: CADFM-REQ-F-044 (business rule)

**Business need (CADFM-C07-N-02):** The system shall answer 'INVALID REQUEST PARAMETERS ' with the account id when a valid inquiry names an account that does not exist, and with the account id and function code when the function is not 'INQA' or the account number is not greater than zero.

**As built today:** If the function code is not 'INQA' or the account key is not greater than zero, then the system shall send a reply stating 'INVALID REQUEST PARAMETERS ' with the supplied account id and function code.

#### Acceptance criteria

1. If the function code is not 'INQA' or the account key is not greater than zero, then the system shall send a reply stating 'INVALID REQUEST PARAMETERS ' with the supplied account id and function code. (rules CADFM-BR-042)
2. GIVEN an inquiry with function code 'INQB' and account id 00000000011 WHEN the inquiry is processed THEN the reply states 'INVALID REQUEST PARAMETERS ' with account id 00000000011 and function code 'INQB', and the account is not read (CADFM-C07-AC-07; CADFM-BR-042)
3. GIVEN an inquiry with function code 'INQA' and account id 0 WHEN the inquiry is processed THEN the reply states 'INVALID REQUEST PARAMETERS ' with account id 0 and function code 'INQA' (CADFM-C07-AC-08; CADFM-BR-042)

### Requirement 4: CADFM-REQ-F-045 (error handling)

**Business need (CADFM-C07-N-03):** The system shall report 'ERROR WHILE READING ACCTF' with the response and reason codes and the request source to the error channel, and stop answering inquiries for the run, when an account cannot be read for a reason other than not existing.

**As built today:** If an 'INQA' read of the account file returns anything other than found or not found, then the system shall put an error record on CARD.DEMO.ERROR holding the message 'ERROR WHILE READING ACCTFILE' (cut to 'ERROR WHILE READING ACCTF'), the response and reason codes and the input queue name.

#### Acceptance criteria

1. If an 'INQA' read of the account file returns anything other than found or not found, then the system shall put an error record on CARD.DEMO.ERROR holding the message 'ERROR WHILE READING ACCTFILE' (cut to 'ERROR WHILE READING ACCTF'), the response and reason codes and the input queue name. (rules CADFM-BR-043)
2. GIVEN function: 'INQA'; account: 00000000100; account file: disabled WHEN the account inquiry service processes these inputs THEN An error record 'ERROR WHILE READING ACCTF' with the response code is put on CARD.DEMO.ERROR and no reply is sent. (CADFM-C07-AC-02; CADFM-BR-043)

### Requirement 5: CADFM-REQ-F-046 (error handling)

**Business need (CADFM-C07-N-03):** The system shall report 'ERROR WHILE READING ACCTF' with the response and reason codes and the request source to the error channel, and stop answering inquiries for the run, when an account cannot be read for a reason other than not existing.

**As built today:** When that account file error occurs, the system shall close its open queues and end the transaction, leaving any further request messages on the input queue unprocessed in this run.

#### Acceptance criteria

1. When that account file error occurs, the system shall close its open queues and end the transaction, leaving any further request messages on the input queue unprocessed in this run. (rules CADFM-BR-044)
2. GIVEN requests waiting: 5; first request: read fails with a disabled file WHEN the account inquiry service processes these inputs THEN The transaction ends after the first request; the other 4 stay on the queue. (CADFM-C07-AC-03; CADFM-BR-044)

### Requirement 6: CADFM-REQ-F-047 (design note)

**Business need (CADFM-C07-N-04):** The system shall release every connection it opened whenever the inquiry service ends, normally or after an error.

**As built today:** When the account inquiry service ends, normally or after an error, the system shall close only the queues it managed to open (input, reply, error) and then return control to CICS.

#### Acceptance criteria

1. When the account inquiry service ends, normally or after an error, the system shall close only the queues it managed to open (input, reply, error) and then return control to CICS. (rules CADFM-BR-045)
2. GIVEN error queue: opened; input queue: opened; reply queue CARD.DEMO.REPLY.ACCT: open failed WHEN the account inquiry service processes these inputs THEN 'OUT MQOPEN ERR' is put on the error queue; the input and error queues are closed, the reply queue is not, and the transaction returns. (CADFM-C07-AC-04; CADFM-BR-045)

### Requirement 7: CADFM-REQ-F-048 (design note)

**Business need (CADFM-C07-N-05):** The system shall deliver every account inquiry reply to the account reply channel, matched to its request by the request's message and correlation IDs.

**As built today:** The system shall send every account inquiry reply to the fixed queue CARD.DEMO.REPLY.ACCT, ignoring the reply-to queue named in the request.

#### Acceptance criteria

1. The system shall send every account inquiry reply to the fixed queue CARD.DEMO.REPLY.ACCT, ignoring the reply-to queue named in the request. (rules CADFM-BR-046)
2. GIVEN an account inquiry request naming reply-to queue 'OTHER.REPLY.QUEUE' WHEN the reply is sent THEN the reply is put on 'CARD.DEMO.REPLY.ACCT' and nothing is put on 'OTHER.REPLY.QUEUE' (CADFM-C07-AC-09; CADFM-BR-046)

### Requirement 8: CADFM-REQ-F-049 (design note)

**Business need (CADFM-C07-N-05):** The system shall deliver every account inquiry reply to the account reply channel, matched to its request by the request's message and correlation IDs.

**As built today:** The system shall give each account inquiry reply the request's message ID and correlation ID, string format, the queue manager's character set and a fixed length of 1000 bytes, and put it under syncpoint.

#### Acceptance criteria

1. The system shall give each account inquiry reply the request's message ID and correlation ID, string format, the queue manager's character set and a fixed length of 1000 bytes, and put it under syncpoint. (rules CADFM-BR-047)
2. GIVEN request message ID: M1; request correlation ID: C1 WHEN the account inquiry service processes these inputs THEN The reply carries message ID M1 and correlation ID C1, 1000 bytes long, committed with the unit of work. (CADFM-C07-AC-05; CADFM-BR-047)
