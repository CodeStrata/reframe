# Tasks: Answer account inquiry requests (CADFM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 103 of 144, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk. Follows Export account master extracts: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CADFM-C07-T1 [data] Model the data the capability reads and writes. Requirements: CADFM-REQ-F-042, CADFM-REQ-F-043, CADFM-REQ-F-044, CADFM-REQ-F-045, CADFM-REQ-F-046, CADFM-REQ-F-047, CADFM-REQ-F-048, CADFM-REQ-F-049.
  - Stored records (file records, tables or entities): CVACT01Y (see data-contracts.md).
- [ ] CADFM-C07-T2 [business-rules] Implement the business rules. Requirements: CADFM-REQ-F-042, CADFM-REQ-F-043, CADFM-REQ-F-044. Rules: CADFM-BR-040, CADFM-BR-041, CADFM-BR-042. After: CADFM-C07-T1.
  - Keep each business rule exactly as specified.
- [ ] CADFM-C07-T3 [business-rules] Implement error handling and messages. Requirements: CADFM-REQ-F-045, CADFM-REQ-F-046. Rules: CADFM-BR-043, CADFM-BR-044. After: CADFM-C07-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CADFM-C07-T4 [api] Build the services behind the screens. Requirements: CADFM-REQ-F-047, CADFM-REQ-F-048, CADFM-REQ-F-049. Rules: CADFM-BR-045, CADFM-BR-046, CADFM-BR-047. After: CADFM-C07-T1, CADFM-C07-T2, CADFM-C07-T3.
  - CADFM-BR-045: Open message-channel connections in a scoped resource (try-with-resources or equivalent) so only those actually opened are closed, on normal end and on error.
  - CADFM-BR-046: The reply destination is fixed configuration (the account reply channel, 'CARD.DEMO.REPLY.ACCT' today); the request's reply-to field is ignored.
  - CADFM-BR-047: Replies are text messages of fixed 1000-byte length carrying the request's message ID and correlation ID so the requester can match them, sent transactionally with the processing of the request.
- [ ] CADFM-C07-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CADFM-REQ-F-042, CADFM-REQ-F-043, CADFM-REQ-F-044, CADFM-REQ-F-045, CADFM-REQ-F-046, CADFM-REQ-F-047, CADFM-REQ-F-048, CADFM-REQ-F-049. Criteria: CADFM-C07-AC-01, CADFM-C07-AC-02, CADFM-C07-AC-03, CADFM-C07-AC-04, CADFM-C07-AC-05, CADFM-C07-AC-06, CADFM-C07-AC-07, CADFM-C07-AC-08, CADFM-C07-AC-09. Golden cases: CADFM-C07-GD-01, CADFM-C07-GD-02, CADFM-C07-GD-03, CADFM-C07-GD-04, CADFM-C07-GD-05, CADFM-C07-GD-06, CADFM-C07-GD-07, CADFM-C07-GD-08. After: CADFM-C07-T1, CADFM-C07-T2, CADFM-C07-T3, CADFM-C07-T4.
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C07.json: 8 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CADFM-C07-T6 [compliance] Review the handling of money. Requirements: CADFM-REQ-F-042, CADFM-REQ-F-043, CADFM-REQ-F-044, CADFM-REQ-F-045, CADFM-REQ-F-046, CADFM-REQ-F-047, CADFM-REQ-F-048, CADFM-REQ-F-049. After: CADFM-C07-T1, CADFM-C07-T2, CADFM-C07-T3, CADFM-C07-T4.
  - Check storage, logs, screens and audit against the rules.
