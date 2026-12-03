# Implementation plan: Produce one statement per card (ASG-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 93 of 144, money, security and audit. Money, security or audit, so last: it touches money, personal data, reporting only; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. ASG-C02-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: COSTM01, CUSTREC, CVACT01Y, CVACT03Y.
  - _Requirements: ASG-REQ-F-007, ASG-REQ-F-008, ASG-REQ-F-009, ASG-REQ-F-010, ASG-REQ-F-011, ASG-REQ-F-012_
- [ ] 2. ASG-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ASG-REQ-F-007, ASG-REQ-F-009, ASG-REQ-F-010, ASG-REQ-F-011, ASG-REQ-F-012_
  - _Rules: ASG-BR-007, ASG-BR-009, ASG-BR-010, ASG-BR-011, ASG-BR-012_
  - _After: ASG-C02-T1_
- [ ] 3. ASG-C02-T3 [api] Build the scheduled job
  - ASG-BR-008: Write two outputs per run: a plain-text statement document with 80-character lines and an HTML statement document. Publish them together, for example by writing to temporary locations and promoting both only on success, so that a failed run leaves neither.
  - _Requirements: ASG-REQ-F-008_
  - _Rules: ASG-BR-008_
  - _After: ASG-C02-T1, ASG-C02-T2_
- [ ] 4. ASG-C02-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ASG-C02.json: 7 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ASG-REQ-F-007, ASG-REQ-F-008, ASG-REQ-F-009, ASG-REQ-F-010, ASG-REQ-F-011, ASG-REQ-F-012_
  - _Criteria: ASG-C02-AC-01, ASG-C02-AC-02, ASG-C02-AC-03, ASG-C02-AC-04, ASG-C02-AC-05, ASG-C02-AC-06, ASG-C02-AC-07, ASG-C02-AC-08, ASG-C02-AC-09_
  - _Golden cases: ASG-C02-GD-01, ASG-C02-GD-02, ASG-C02-GD-03, ASG-C02-GD-04, ASG-C02-GD-05, ASG-C02-GD-06, ASG-C02-GD-07_
  - _After: ASG-C02-T1, ASG-C02-T2, ASG-C02-T3_
- [ ] 5. ASG-C02-T5 [compliance] Review the handling of money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ASG-REQ-F-007, ASG-REQ-F-008, ASG-REQ-F-009, ASG-REQ-F-010, ASG-REQ-F-011, ASG-REQ-F-012_
  - _After: ASG-C02-T1, ASG-C02-T2, ASG-C02-T3_
