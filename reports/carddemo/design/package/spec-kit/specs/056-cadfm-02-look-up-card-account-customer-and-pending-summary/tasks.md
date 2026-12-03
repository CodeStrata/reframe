# Tasks: Look up card, account, customer and pending summary (CADFM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 101 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data; high risk. Follows Export account master extracts: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CADFM-C02-T1 [data] Model the data the capability reads and writes. Requirements: CADFM-REQ-F-008, CADFM-REQ-F-009, CADFM-REQ-F-010, CADFM-REQ-F-011, CADFM-REQ-F-012, CADFM-REQ-F-013.
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
- [ ] CADFM-C02-T2 [business-rules] Implement error handling and messages. Requirements: CADFM-REQ-F-008, CADFM-REQ-F-009, CADFM-REQ-F-010, CADFM-REQ-F-011, CADFM-REQ-F-012, CADFM-REQ-F-013. Rules: CADFM-BR-008, CADFM-BR-009, CADFM-BR-010, CADFM-BR-011. After: CADFM-C02-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CADFM-C02-T3 [api] Build the services behind the screens. Requirements: CADFM-REQ-F-008, CADFM-REQ-F-009, CADFM-REQ-F-010, CADFM-REQ-F-011, CADFM-REQ-F-012, CADFM-REQ-F-013. Rules: CADFM-BR-008, CADFM-BR-009, CADFM-BR-010, CADFM-BR-011. After: CADFM-C02-T1, CADFM-C02-T2.
  - Expose the rules as the service the screens call.
- [ ] CADFM-C02-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CADFM-REQ-F-008, CADFM-REQ-F-009, CADFM-REQ-F-010, CADFM-REQ-F-011, CADFM-REQ-F-012, CADFM-REQ-F-013. Criteria: CADFM-C02-AC-01, CADFM-C02-AC-02, CADFM-C02-AC-03, CADFM-C02-AC-04, CADFM-C02-AC-05, CADFM-C02-AC-06, CADFM-C02-AC-07. Golden cases: CADFM-C02-GD-01, CADFM-C02-GD-02, CADFM-C02-GD-03, CADFM-C02-GD-04, CADFM-C02-GD-05, CADFM-C02-GD-06, CADFM-C02-GD-07. After: CADFM-C02-T1, CADFM-C02-T2, CADFM-C02-T3.
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C02.json: 7 cases, 7 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CADFM-C02-T5 [compliance] Review the handling of card data, money, personal data. Requirements: CADFM-REQ-F-008, CADFM-REQ-F-009, CADFM-REQ-F-010, CADFM-REQ-F-011, CADFM-REQ-F-012, CADFM-REQ-F-013. After: CADFM-C02-T1, CADFM-C02-T2, CADFM-C02-T3.
  - Check storage, logs, screens and audit against the rules.
