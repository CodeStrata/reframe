# Implementation plan: Decide and answer card authorization requests (CADFM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 104 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. CADFM-C09-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
  - _Requirements: CADFM-REQ-F-063, CADFM-REQ-F-064, CADFM-REQ-F-065, CADFM-REQ-F-066, CADFM-REQ-F-067, CADFM-REQ-F-068, CADFM-REQ-N-001, CADFM-REQ-F-069_
- [ ] 2. CADFM-C09-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: CADFM-BR-064.
  - _Requirements: CADFM-REQ-F-063, CADFM-REQ-F-064, CADFM-REQ-F-065, CADFM-REQ-F-066_
  - _Rules: CADFM-BR-061, CADFM-BR-062, CADFM-BR-063, CADFM-BR-064_
  - _After: CADFM-C09-T1_
- [ ] 3. CADFM-C09-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CADFM-REQ-F-069_
  - _Rules: CADFM-BR-067_
  - _After: CADFM-C09-T1_
- [ ] 4. CADFM-C09-T4 [api] Build the services behind the screens
  - CADFM-BR-065: Define the authorization response as a message contract: card number, transaction id, authorization id code, response code, reason code and approved amount, comma-separated with a comma after each field, for compatibility with existing requesters.
  - CADFM-BR-066: Publish the response to the request's reply-to destination with its correlation id, non-persistent with a 5-second time-to-live, and outside the request's database transaction so it is sent even if later updates roll back.
  - _Requirements: CADFM-REQ-F-067, CADFM-REQ-F-068, CADFM-REQ-N-001_
  - _Rules: CADFM-BR-065, CADFM-BR-066_
  - _After: CADFM-C09-T1, CADFM-C09-T2, CADFM-C09-T3_
- [ ] 5. CADFM-C09-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C09.json: 14 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CADFM-REQ-F-063, CADFM-REQ-F-064, CADFM-REQ-F-065, CADFM-REQ-F-066, CADFM-REQ-F-067, CADFM-REQ-F-068, CADFM-REQ-N-001, CADFM-REQ-F-069_
  - _Criteria: CADFM-C09-AC-01, CADFM-C09-AC-02, CADFM-C09-AC-03, CADFM-C09-AC-04, CADFM-C09-AC-05, CADFM-C09-AC-06, CADFM-C09-AC-07, CADFM-C09-AC-08_
  - _Golden cases: CADFM-C09-GD-01, CADFM-C09-GD-02, CADFM-C09-GD-03, CADFM-C09-GD-04, CADFM-C09-GD-05, CADFM-C09-GD-06, CADFM-C09-GD-07, CADFM-C09-GD-08, CADFM-C09-GD-09, CADFM-C09-GD-10, CADFM-C09-GD-11, CADFM-C09-GD-12, CADFM-C09-GD-13, CADFM-C09-GD-14_
  - _After: CADFM-C09-T1, CADFM-C09-T2, CADFM-C09-T3, CADFM-C09-T4_
- [ ] 6. CADFM-C09-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CADFM-REQ-F-063, CADFM-REQ-F-064, CADFM-REQ-F-065, CADFM-REQ-F-066, CADFM-REQ-F-067, CADFM-REQ-F-068, CADFM-REQ-N-001, CADFM-REQ-F-069_
  - _After: CADFM-C09-T1, CADFM-C09-T2, CADFM-C09-T3, CADFM-C09-T4_
