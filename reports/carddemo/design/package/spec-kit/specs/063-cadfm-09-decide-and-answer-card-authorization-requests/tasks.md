# Tasks: Decide and answer card authorization requests (CADFM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 104 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Export account master extracts: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CADFM-C09-T1 [data] Model the data the capability reads and writes. Requirements: CADFM-REQ-F-063, CADFM-REQ-F-064, CADFM-REQ-F-065, CADFM-REQ-F-066, CADFM-REQ-F-067, CADFM-REQ-F-068, CADFM-REQ-N-001, CADFM-REQ-F-069.
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
- [ ] CADFM-C09-T2 [business-rules] Implement the business rules. Requirements: CADFM-REQ-F-063, CADFM-REQ-F-064, CADFM-REQ-F-065, CADFM-REQ-F-066. Rules: CADFM-BR-061, CADFM-BR-062, CADFM-BR-063, CADFM-BR-064. After: CADFM-C09-T1.
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: CADFM-BR-064.
- [ ] CADFM-C09-T3 [business-rules] Implement error handling and messages. Requirements: CADFM-REQ-F-069. Rules: CADFM-BR-067. After: CADFM-C09-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CADFM-C09-T4 [api] Build the services behind the screens. Requirements: CADFM-REQ-F-067, CADFM-REQ-F-068, CADFM-REQ-N-001. Rules: CADFM-BR-065, CADFM-BR-066. After: CADFM-C09-T1, CADFM-C09-T2, CADFM-C09-T3.
  - CADFM-BR-065: Define the authorization response as a message contract: card number, transaction id, authorization id code, response code, reason code and approved amount, comma-separated with a comma after each field, for compatibility with existing requesters.
  - CADFM-BR-066: Publish the response to the request's reply-to destination with its correlation id, non-persistent with a 5-second time-to-live, and outside the request's database transaction so it is sent even if later updates roll back.
- [ ] CADFM-C09-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CADFM-REQ-F-063, CADFM-REQ-F-064, CADFM-REQ-F-065, CADFM-REQ-F-066, CADFM-REQ-F-067, CADFM-REQ-F-068, CADFM-REQ-N-001, CADFM-REQ-F-069. Criteria: CADFM-C09-AC-01, CADFM-C09-AC-02, CADFM-C09-AC-03, CADFM-C09-AC-04, CADFM-C09-AC-05, CADFM-C09-AC-06, CADFM-C09-AC-07, CADFM-C09-AC-08. Golden cases: CADFM-C09-GD-01, CADFM-C09-GD-02, CADFM-C09-GD-03, CADFM-C09-GD-04, CADFM-C09-GD-05, CADFM-C09-GD-06, CADFM-C09-GD-07, CADFM-C09-GD-08, CADFM-C09-GD-09, CADFM-C09-GD-10, CADFM-C09-GD-11, CADFM-C09-GD-12, CADFM-C09-GD-13, CADFM-C09-GD-14. After: CADFM-C09-T1, CADFM-C09-T2, CADFM-C09-T3, CADFM-C09-T4.
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C09.json: 14 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CADFM-C09-T6 [compliance] Review the handling of card data, money. Requirements: CADFM-REQ-F-063, CADFM-REQ-F-064, CADFM-REQ-F-065, CADFM-REQ-F-066, CADFM-REQ-F-067, CADFM-REQ-F-068, CADFM-REQ-N-001, CADFM-REQ-F-069. After: CADFM-C09-T1, CADFM-C09-T2, CADFM-C09-T3, CADFM-C09-T4.
  - Check storage, logs, screens and audit against the rules.
