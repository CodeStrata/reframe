# Requirements: Process authorization request messages from the queue (CADFM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Card Authorization Decision and Fraud Management · runs as online · risk medium

## Introduction

Takes authorization requests off the incoming request channel, reads their fields and hands each one to the decision, committing one request at a time. It serves the operations team, and must never let a run go unbounded or lose a request half-processed: each request is committed on its own, and work beyond the per-run limit stays waiting for the next run.

**User story:** As an operations team, I want authorization request messages read from the queue, parsed and committed one at a time within a per-run limit, so that requests are processed reliably and the processor does not run unbounded.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C04-N-01**: The system shall accept authorization requests carrying, in order, date, time, card, auth type, expiry, message type, source, processing code, amount, merchant category, country, POS entry mode, merchant ID, name, city, state, ZIP and transaction ID, with the amount read as a number. (restates CADFM-REQ-F-023)
- **CADFM-C04-N-02**: The system shall process authorization requests one at a time, each completed and committed on its own, handling at most 501 per run and leaving the rest waiting for the next run. (restates CADFM-REQ-F-024)
- **CADFM-C04-N-03**: The system shall end a processing run when no request has arrived for 5 seconds. (restates CADFM-REQ-F-025)

## Requirements

### Requirement 1: CADFM-REQ-F-023 (design note)

**Business need (CADFM-C04-N-01):** The system shall accept authorization requests carrying, in order, date, time, card, auth type, expiry, message type, source, processing code, amount, merchant category, country, POS entry mode, merchant ID, name, city, state, ZIP and transaction ID, with the amount read as a number.

**As built today:** When a request message is received, the system shall split the comma-delimited message into its 18 request fields in fixed order (date, time, card, auth type, expiry, message type, source, processing code, amount, merchant category, country, POS entry mode, merchant ID, name, city, state, ZIP, transaction ID) and convert the amount text to a number.

#### Acceptance criteria

1. When a request message is received, the system shall split the comma-delimited message into its 18 request fields in fixed order (date, time, card, auth type, expiry, message type, source, processing code, amount, merchant category, country, POS entry mode, merchant ID, name, city, state, ZIP, transaction ID) and convert the amount text to a number. (rules CADFM-BR-022)
2. GIVEN amount text in message: 45.00 WHEN the authorization processor processes these inputs THEN Transaction amount 45.00 is used for the decision (CADFM-C04-AC-01; CADFM-BR-022)

### Requirement 2: CADFM-REQ-F-024 (design note)

**Business need (CADFM-C04-N-02):** The system shall process authorization requests one at a time, each completed and committed on its own, handling at most 501 per run and leaving the rest waiting for the next run.

**As built today:** When the authorization processor is started by a queue trigger, the system shall process request messages one at a time, committing after each one, and stop reading once it has processed more than 500 messages (that is, after 501), leaving any further messages on the request queue.

#### Acceptance criteria

1. When the authorization processor is started by a queue trigger, the system shall process request messages one at a time, committing after each one, and stop reading once it has processed more than 500 messages (that is, after 501), leaving any further messages on the request queue. (rules CADFM-BR-023)
2. GIVEN messages waiting on request queue: 600 WHEN the authorization processor processes these inputs THEN 501 messages are processed, each committed on its own; 99 stay on the queue and the program ends (CADFM-C04-AC-02; CADFM-BR-023)
3. GIVEN messages waiting on request queue: 120 WHEN the authorization processor processes these inputs THEN All 120 are processed and committed; the program ends when no further message arrives within the 5-second wait (CADFM-C04-AC-03; CADFM-BR-023)

### Requirement 3: CADFM-REQ-F-025 (design note)

**Business need (CADFM-C04-N-03):** The system shall end a processing run when no request has arrived for 5 seconds.

**As built today:** When no request message arrives on the queue within 5 seconds, the system shall stop processing and end, whatever the number of messages processed so far.

#### Acceptance criteria

1. When no request message arrives on the queue within 5 seconds, the system shall stop processing and end, whatever the number of messages processed so far. (rules CADFM-BR-024)
2. GIVEN messages processed so far: 37; next message arrives within 5 seconds: no WHEN the authorization processor processes these inputs THEN The loop ends and the program returns to CICS after 37 messages (CADFM-C04-AC-04; CADFM-BR-024)
