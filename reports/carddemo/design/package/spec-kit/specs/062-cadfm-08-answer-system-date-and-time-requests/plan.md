# Implementation plan: Answer system date and time requests (CADFM-C08)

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

None found in the source.

## Design notes

- CADFM-BR-048: A message-driven service started when requests arrive: it connects to the error channel, the request channel and 'CARD.DEMO.REPLY.DATE', drains requests one at a time, then disconnects and ends.
- CADFM-BR-049: The request channel comes from the triggering event (or listener configuration); the reply channel is fixed configuration 'CARD.DEMO.REPLY.DATE'.
- CADFM-BR-051: Receive with a 5-second timeout; a timeout with no message means the channel is drained and the service ends normally.
- CADFM-BR-055: Send the reply as a text message in the channel's character set, with the request's message ID and correlation ID, inside the same transaction as consuming the request.
- CADFM-BR-058: One transaction per request: consume the request and send its reply, then commit before receiving the next.

## Decision tables

None.
