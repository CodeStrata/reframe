# Design: Answer system date and time requests (CADFM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Answers requests from other systems for the host's current date and time, replying 'SYSTEM DATE : <MM-DD-YYYY>SYSTEM TIME : <time>' matched to each request. It must never leave a request unanswered without reporting why: any failure to read requests or send replies is written to the error channel, or to the system log if that channel itself fails.

Runs as online.

## Screens and components

No screens: it runs as online.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CADFM-BR-048 | Orchestrate request-reply processing run | design note | WHEN the date/time request transaction (CDRD) is started by a queue trigger, THE Date/Time Request Processing SHALL open the error queue 'CARD.DEMO.ERROR', the triggering input queue and the reply queue 'CARD.DEMO.REPLY.DATE', then read and answer request messages one at a time until none remain, and then close its queues and end. | high | app/app-vsam-mq/cbl/CODATE01.cbl:127-167, app/app-vsam-mq/cbl/CODATE01.cbl:274-280, app/app-vsam-mq/cbl/CODATE01.cbl:283-337, app/app-vsam-mq/cbl/CODATE01.cbl:442-454 |
| CADFM-BR-049 | Identify triggering input queue | design note | WHEN the transaction is started by a trigger message, THE Trigger Queue Identification SHALL use the queue named in the trigger message as the input queue and always use 'CARD.DEMO.REPLY.DATE' as the reply queue. | high | app/app-vsam-mq/cbl/CODATE01.cbl:140-159, app/app-vsam-mq/cbl/CODATE01.cbl:204-236, app/app-vsam-mq/cbl/CODATE01.cbl:312-321, app/app-vsam-mq/cbl/CODATE01.cbl:366-403 |
| CADFM-BR-050 | Identify triggering input queue | error handling | WHEN the trigger message cannot be retrieved, THE Trigger Queue Identification SHALL write an error record 'CICS RETRIEVE' with the text 'RESP: ' followed by the CICS response codes and 'END' to 'CARD.DEMO.ERROR', close open queues and end the transaction. | high | app/app-vsam-mq/cbl/CODATE01.cbl:140-159, app/app-vsam-mq/cbl/CODATE01.cbl:204-236, app/app-vsam-mq/cbl/CODATE01.cbl:312-321, app/app-vsam-mq/cbl/CODATE01.cbl:366-403 |
| CADFM-BR-051 | Receive request and keep its identifiers | design note | WHEN reading the next request, THE Date/Time Request Processing SHALL wait up to 5 seconds (5000 ms) for a message and, WHEN none arrives ('no message available'), SHALL treat the queue as drained (NO-MORE-MSGS) and finish normally. | high | app/app-vsam-mq/cbl/CODATE01.cbl:127-167, app/app-vsam-mq/cbl/CODATE01.cbl:274-280, app/app-vsam-mq/cbl/CODATE01.cbl:283-337, app/app-vsam-mq/cbl/CODATE01.cbl:442-454 |
| CADFM-BR-052 | Triggered message-drain loop with 5-second wait and per-message commit | error handling | WHEN reading a request fails for any reason other than 'no message available', THE Date/Time Request Processing SHALL write an error record 'INP MQGET ERR:' with the condition code, reason code and input queue name to 'CARD.DEMO.ERROR', close its open queues and end the transaction. | high | app/app-vsam-mq/cbl/CODATE01.cbl:127-167, app/app-vsam-mq/cbl/CODATE01.cbl:274-280, app/app-vsam-mq/cbl/CODATE01.cbl:283-337, app/app-vsam-mq/cbl/CODATE01.cbl:442-454 |
| CADFM-BR-053 | Receive request and keep its identifiers | business rule | WHEN a request message is received, THE Request Intake SHALL keep the request's message identifier and correlation identifier for the reply and answer the request with a system date/time reply. | high | app/app-vsam-mq/cbl/CODATE01.cbl:127-167, app/app-vsam-mq/cbl/CODATE01.cbl:274-280, app/app-vsam-mq/cbl/CODATE01.cbl:283-337, app/app-vsam-mq/cbl/CODATE01.cbl:442-454 |
| CADFM-BR-054 | Compose system date and time reply | formatting | WHEN a request has been received, THE Date/Time Reply Composition SHALL build the reply 'SYSTEM DATE : <MM-DD-YYYY>SYSTEM TIME : <time>' from the current system date and time and send it | medium | app/app-vsam-mq/cbl/CODATE01.cbl:339-340,343-345,347-353,355-364, app/app-vsam-mq/cbl/CODATE01.cbl:339-364 |
| CADFM-BR-055 | Send date and time reply | design note | WHEN a date/time reply has been composed, THE Date/Time Reply Delivery SHALL put it on 'CARD.DEMO.REPLY.DATE' as a text (MQSTR) message in the queue manager's character set, carrying the request's message identifier and correlation identifier, within the current unit of work. | high | app/app-vsam-mq/cbl/CODATE01.cbl:140-159, app/app-vsam-mq/cbl/CODATE01.cbl:204-236, app/app-vsam-mq/cbl/CODATE01.cbl:312-321, app/app-vsam-mq/cbl/CODATE01.cbl:366-403 |
| CADFM-BR-056 | Reply routing and correlation | business rule | THE Date/Time Reply Delivery SHALL ignore the reply-to queue named in the request and always send the reply to 'CARD.DEMO.REPLY.DATE'. | high | app/app-vsam-mq/cbl/CODATE01.cbl:140-159, app/app-vsam-mq/cbl/CODATE01.cbl:204-236, app/app-vsam-mq/cbl/CODATE01.cbl:312-321, app/app-vsam-mq/cbl/CODATE01.cbl:366-403 |
| CADFM-BR-057 | Send date and time reply | error handling | WHEN putting the reply fails, THE Date/Time Reply Delivery SHALL write an error record 'MQPUT ERR' with the condition code, reason code and queue 'CARD.DEMO.REPLY.DATE' to 'CARD.DEMO.ERROR', close open queues and end the transaction. | high | app/app-vsam-mq/cbl/CODATE01.cbl:140-159, app/app-vsam-mq/cbl/CODATE01.cbl:204-236, app/app-vsam-mq/cbl/CODATE01.cbl:312-321, app/app-vsam-mq/cbl/CODATE01.cbl:366-403 |
| CADFM-BR-058 | Triggered message-drain loop with 5-second wait and per-message commit | design note | THE Date/Time Request Processing SHALL read each request and write its reply within a unit of work and commit (CICS SYNCPOINT) before reading the following request, so each answered request is committed separately; the last one is committed when the transaction ends. | high | app/app-vsam-mq/cbl/CODATE01.cbl:127-167, app/app-vsam-mq/cbl/CODATE01.cbl:274-280, app/app-vsam-mq/cbl/CODATE01.cbl:283-337, app/app-vsam-mq/cbl/CODATE01.cbl:442-454 |
| CADFM-BR-059 | Fatal error reporting to error queue | error handling | WHEN a queue open, request read, reply put or trigger retrieval fails, THE Error Reporting SHALL put an error record (return message such as 'INP MQOPEN ERR', 2-digit condition code, 5-digit reason code and queue name) as text on 'CARD.DEMO.ERROR' within the unit of work, close the queues that were opened and return to CICS. | medium | app/app-vsam-mq/cbl/CODATE01.cbl:58-67, app/app-vsam-mq/cbl/CODATE01.cbl:189-202, app/app-vsam-mq/cbl/CODATE01.cbl:238-271, app/app-vsam-mq/cbl/CODATE01.cbl:405-454 |
| CADFM-BR-060 | Fatal error reporting to error queue | error handling | WHEN the error queue 'CARD.DEMO.ERROR' cannot be opened, or putting an error record on it fails, THE Error Reporting SHALL instead display the error record ('ERR MQOPEN ERR' or 'MQPUT ERR') on the CICS job log and end the transaction. | medium | app/app-vsam-mq/cbl/CODATE01.cbl:58-67, app/app-vsam-mq/cbl/CODATE01.cbl:189-202, app/app-vsam-mq/cbl/CODATE01.cbl:238-271, app/app-vsam-mq/cbl/CODATE01.cbl:405-454 |

### Worked examples

- CADFM-BR-048: messages waiting on the input queue = 3 → All 3 requests are answered with a date/time reply, the next read finds no message, and the transaction closes its queues and returns to CICS
- CADFM-BR-049: trigger message queue name = CARD.DEMO.REQUEST.DATE → Requests are read from CARD.DEMO.REQUEST.DATE and replies go to 'CARD.DEMO.REPLY.DATE'
- CADFM-BR-050: CICS RETRIEVE response = not NORMAL (e.g. ENDDATA) → Error record 'CICS RETRIEVE' / 'RESP: ...END' is put on 'CARD.DEMO.ERROR' and the transaction returns to CICS
- CADFM-BR-051: messages waiting = 0; wait time elapsed = 5 seconds → No reply is sent; the transaction closes its queues and ends normally
- CADFM-BR-052: read condition code = 2; read reason code = 2016 → Error record 'INP MQGET ERR:' with CC 02 and RC 02016 is put on 'CARD.DEMO.ERROR' and the transaction ends
- CADFM-BR-053: request message id = M1; request correlation id = C1 → A date/time reply is built and sent carrying message id M1 and correlation id C1
- CADFM-BR-054: Messages waiting on the input queue = none (within the 5-second wait) → No reply is built; the program ends.
- CADFM-BR-055: request message id = M1; request correlation id = C1 → Reply on 'CARD.DEMO.REPLY.DATE' has message id M1, correlation id C1, format MQSTR
- CADFM-BR-056: request reply-to queue = CLIENT.Q → The reply goes to 'CARD.DEMO.REPLY.DATE', not to CLIENT.Q
- CADFM-BR-057: put condition code = 2; put reason code = 2053 → Error record 'MQPUT ERR' CC 02 RC 02053 for 'CARD.DEMO.REPLY.DATE' is put on 'CARD.DEMO.ERROR' and the transaction ends
- CADFM-BR-058: messages waiting = 3 → A commit is taken after the 1st and after the 2nd request; the 3rd is committed when the task returns to CICS after the empty 4th read
- CADFM-BR-059: input queue open condition code = 2; reason code = 2085 → Record 'INP MQOPEN ERR' CC 02 RC 02085 with the input queue name is put on 'CARD.DEMO.ERROR'; the error queue is closed and the program returns to CICS
- CADFM-BR-059: reply queue open condition code = 2 → Record 'OUT MQOPEN ERR' with queue 'CARD.DEMO.REPLY.DATE' is put on 'CARD.DEMO.ERROR' and the transaction ends
- CADFM-BR-060: error queue open condition code = 2 → 'ERR MQOPEN ERR' with 'CARD.DEMO.ERROR' is displayed and the transaction returns to CICS

## Decision tables

None.

## Design notes

- CADFM-BR-048: A message-driven service started when requests arrive: it connects to the error channel, the request channel and 'CARD.DEMO.REPLY.DATE', drains requests one at a time, then disconnects and ends.
- CADFM-BR-049: The request channel comes from the triggering event (or listener configuration); the reply channel is fixed configuration 'CARD.DEMO.REPLY.DATE'.
- CADFM-BR-051: Receive with a 5-second timeout; a timeout with no message means the channel is drained and the service ends normally.
- CADFM-BR-055: Send the reply as a text message in the channel's character set, with the request's message ID and correlation ID, inside the same transaction as consuming the request.
- CADFM-BR-058: One transaction per request: consume the request and send its reply, then commit before receiving the next.

## Open questions

- SME-116: In the date and time inquiry reply, what exact format should the time use (order of fields, separator and precision)? (Business analyst) On CADFM-BR-054, CADFM-BR-048, CADFM-BR-053, CADFM-BR-050, CADFM-BR-057.
- SME-117: In the date and time inquiry service, when should the reading and sending of messages be committed or rolled back: after each message, at the end, or when an error ends the service? (Application architect) On CADFM-BR-054, CADFM-BR-048, CADFM-BR-053, CADFM-BR-050, CADFM-BR-057.
- SME-118: What should the error notifications from the date and time inquiry service contain? Should failures to open, read or close the queues also send a notification? (Operations support) On CADFM-BR-054, CADFM-BR-048, CADFM-BR-053, CADFM-BR-050, CADFM-BR-057.
- SME-119: Should the date and time inquiry reply be treated as a top-priority (P0) business rule? (Business analyst) On CADFM-BR-054.
- SME-120: Should date and time replies go to the reply queue the requester names, instead of the fixed CARD.DEMO.REPLY.DATE queue? Should the reply's message ID copy the request's ID, or should only the correlation ID identify the request? (Integration architect) On CADFM-BR-056.
- DEF-091: Is this intended? On a CICS RETRIEVE failure the second response code is moved onto itself instead of into its display field, so the error record always shows RESP2 as zeros; separately, the request's reply-to queue is saved but never used. (Subject-matter expert) On CADFM-BR-050, CADFM-BR-056, CADFM-BR-057.
- DEF-187: Is this intended? Termination after a failed close of the reply queue reports the input queue name, and close failures call termination again from within termination; the error record also reuses whatever message/correlation id was left from the request. (Subject-matter expert) On CADFM-BR-060.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (14 in all).