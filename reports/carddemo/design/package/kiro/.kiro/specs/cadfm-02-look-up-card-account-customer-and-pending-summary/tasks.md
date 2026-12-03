# Implementation plan: Look up card, account, customer and pending summary (CADFM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 101 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. CADFM-C02-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
  - _Requirements: CADFM-REQ-F-008, CADFM-REQ-F-009, CADFM-REQ-F-010, CADFM-REQ-F-011, CADFM-REQ-F-012, CADFM-REQ-F-013_
- [ ] 2. CADFM-C02-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CADFM-REQ-F-008, CADFM-REQ-F-009, CADFM-REQ-F-010, CADFM-REQ-F-011, CADFM-REQ-F-012, CADFM-REQ-F-013_
  - _Rules: CADFM-BR-008, CADFM-BR-009, CADFM-BR-010, CADFM-BR-011_
  - _After: CADFM-C02-T1_
- [ ] 3. CADFM-C02-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CADFM-REQ-F-008, CADFM-REQ-F-009, CADFM-REQ-F-010, CADFM-REQ-F-011, CADFM-REQ-F-012, CADFM-REQ-F-013_
  - _Rules: CADFM-BR-008, CADFM-BR-009, CADFM-BR-010, CADFM-BR-011_
  - _After: CADFM-C02-T1, CADFM-C02-T2_
- [ ] 4. CADFM-C02-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C02.json: 7 cases, 7 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CADFM-REQ-F-008, CADFM-REQ-F-009, CADFM-REQ-F-010, CADFM-REQ-F-011, CADFM-REQ-F-012, CADFM-REQ-F-013_
  - _Criteria: CADFM-C02-AC-01, CADFM-C02-AC-02, CADFM-C02-AC-03, CADFM-C02-AC-04, CADFM-C02-AC-05, CADFM-C02-AC-06, CADFM-C02-AC-07_
  - _Golden cases: CADFM-C02-GD-01, CADFM-C02-GD-02, CADFM-C02-GD-03, CADFM-C02-GD-04, CADFM-C02-GD-05, CADFM-C02-GD-06, CADFM-C02-GD-07_
  - _After: CADFM-C02-T1, CADFM-C02-T2, CADFM-C02-T3_
- [ ] 5. CADFM-C02-T5 [compliance] Review the handling of card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CADFM-REQ-F-008, CADFM-REQ-F-009, CADFM-REQ-F-010, CADFM-REQ-F-011, CADFM-REQ-F-012, CADFM-REQ-F-013_
  - _After: CADFM-C02-T1, CADFM-C02-T2, CADFM-C02-T3_
