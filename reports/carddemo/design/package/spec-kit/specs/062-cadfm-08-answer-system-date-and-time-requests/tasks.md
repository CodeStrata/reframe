# Tasks: Answer system date and time requests (CADFM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 13 of 144, read-only. Read-only, so first: it touches reporting only; low risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CADFM-C08-T1 [business-rules] Implement the business rules. Requirements: CADFM-REQ-F-055, CADFM-REQ-F-058. Rules: CADFM-BR-053, CADFM-BR-056.
  - Keep each business rule exactly as specified.
- [ ] CADFM-C08-T2 [business-rules] Implement error handling and messages. Requirements: CADFM-REQ-F-052, CADFM-REQ-F-054, CADFM-REQ-F-059, CADFM-REQ-F-061, CADFM-REQ-F-062, CADFM-REQ-F-056. Rules: CADFM-BR-050, CADFM-BR-052, CADFM-BR-054, CADFM-BR-057, CADFM-BR-059, CADFM-BR-060.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CADFM-C08-T3 [api] Build the services behind the screens. Requirements: CADFM-REQ-F-050, CADFM-REQ-F-051, CADFM-REQ-F-053, CADFM-REQ-F-057, CADFM-REQ-F-060. Rules: CADFM-BR-048, CADFM-BR-049, CADFM-BR-051, CADFM-BR-055, CADFM-BR-058. After: CADFM-C08-T1, CADFM-C08-T2.
  - CADFM-BR-048: A message-driven service started when requests arrive: it connects to the error channel, the request channel and 'CARD.DEMO.REPLY.DATE', drains requests one at a time, then disconnects and ends.
  - CADFM-BR-049: The request channel comes from the triggering event (or listener configuration); the reply channel is fixed configuration 'CARD.DEMO.REPLY.DATE'.
  - CADFM-BR-051: Receive with a 5-second timeout; a timeout with no message means the channel is drained and the service ends normally.
  - CADFM-BR-055: Send the reply as a text message in the channel's character set, with the request's message ID and correlation ID, inside the same transaction as consuming the request.
  - CADFM-BR-058: One transaction per request: consume the request and send its reply, then commit before receiving the next.
- [ ] CADFM-C08-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CADFM-REQ-F-050, CADFM-REQ-F-051, CADFM-REQ-F-052, CADFM-REQ-F-053, CADFM-REQ-F-054, CADFM-REQ-F-055, CADFM-REQ-F-056, CADFM-REQ-F-057, CADFM-REQ-F-058, CADFM-REQ-F-059, CADFM-REQ-F-060, CADFM-REQ-F-061, CADFM-REQ-F-062. Criteria: CADFM-C08-AC-01, CADFM-C08-AC-02, CADFM-C08-AC-03, CADFM-C08-AC-04, CADFM-C08-AC-05, CADFM-C08-AC-06, CADFM-C08-AC-07, CADFM-C08-AC-08, CADFM-C08-AC-09, CADFM-C08-AC-10, CADFM-C08-AC-11, CADFM-C08-AC-12, CADFM-C08-AC-13, CADFM-C08-AC-14. Golden cases: CADFM-C08-GD-01, CADFM-C08-GD-02, CADFM-C08-GD-03, CADFM-C08-GD-04, CADFM-C08-GD-05, CADFM-C08-GD-06, CADFM-C08-GD-07, CADFM-C08-GD-08, CADFM-C08-GD-09. After: CADFM-C08-T1, CADFM-C08-T2, CADFM-C08-T3.
  - 14 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C08.json: 9 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
