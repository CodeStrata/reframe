# Implementation plan: Produce the daily transaction report (TIRC-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 111 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, reporting only; high risk. Follows Calculate and post monthly interest: they share CVACT03Y, CVTRA05Y.

- [ ] 1. TIRC-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA03Y, CVTRA04Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: CVTRA07Y.
  - _Requirements: TIRC-REQ-F-001, TIRC-REQ-F-002, TIRC-REQ-F-003, TIRC-REQ-F-004, TIRC-REQ-F-005, TIRC-REQ-F-006, TIRC-REQ-F-007, TIRC-REQ-F-008, TIRC-REQ-F-009, TIRC-REQ-F-010, TIRC-REQ-F-011, TIRC-REQ-F-012, TIRC-REQ-F-013, TIRC-REQ-F-014_
- [ ] 2. TIRC-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TIRC-REQ-F-003, TIRC-REQ-F-007, TIRC-REQ-F-008, TIRC-REQ-F-011, TIRC-REQ-F-012_
  - _Rules: TIRC-BR-003, TIRC-BR-006, TIRC-BR-007, TIRC-BR-010, TIRC-BR-011_
  - _After: TIRC-C01-T1_
- [ ] 3. TIRC-C01-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TIRC-REQ-F-002, TIRC-REQ-F-004, TIRC-REQ-F-005, TIRC-REQ-F-013, TIRC-REQ-F-014, TIRC-REQ-F-006, TIRC-REQ-F-009, TIRC-REQ-F-010_
  - _Rules: TIRC-BR-002, TIRC-BR-004, TIRC-BR-005, TIRC-BR-008, TIRC-BR-009, TIRC-BR-012, TIRC-BR-013_
  - _After: TIRC-C01-T1_
- [ ] 4. TIRC-C01-T4 [api] Build the scheduled job
  - TIRC-BR-001: Run as a scheduled batch job that takes the reporting date range as a parameter, streams the transactions in order, resolves account, type and category by keyed lookups against the reference data, and writes the report as an output document.
  - _Requirements: TIRC-REQ-F-001_
  - _Rules: TIRC-BR-001_
  - _After: TIRC-C01-T1, TIRC-C01-T2, TIRC-C01-T3_
- [ ] 5. TIRC-C01-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 18 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C01.json: 17 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-001, TIRC-REQ-F-002, TIRC-REQ-F-003, TIRC-REQ-F-004, TIRC-REQ-F-005, TIRC-REQ-F-006, TIRC-REQ-F-007, TIRC-REQ-F-008, TIRC-REQ-F-009, TIRC-REQ-F-010, TIRC-REQ-F-011, TIRC-REQ-F-012, TIRC-REQ-F-013, TIRC-REQ-F-014_
  - _Criteria: TIRC-C01-AC-01, TIRC-C01-AC-02, TIRC-C01-AC-03, TIRC-C01-AC-04, TIRC-C01-AC-05, TIRC-C01-AC-06, TIRC-C01-AC-07, TIRC-C01-AC-08, TIRC-C01-AC-09, TIRC-C01-AC-10, TIRC-C01-AC-11, TIRC-C01-AC-12, TIRC-C01-AC-13, TIRC-C01-AC-14, TIRC-C01-AC-15, TIRC-C01-AC-16, TIRC-C01-AC-17, TIRC-C01-AC-18_
  - _Golden cases: TIRC-C01-GD-01, TIRC-C01-GD-02, TIRC-C01-GD-03, TIRC-C01-GD-04, TIRC-C01-GD-05, TIRC-C01-GD-06, TIRC-C01-GD-07, TIRC-C01-GD-08, TIRC-C01-GD-09, TIRC-C01-GD-10, TIRC-C01-GD-11, TIRC-C01-GD-12, TIRC-C01-GD-13, TIRC-C01-GD-14, TIRC-C01-GD-15, TIRC-C01-GD-16, TIRC-C01-GD-17_
  - _After: TIRC-C01-T1, TIRC-C01-T2, TIRC-C01-T3, TIRC-C01-T4_
- [ ] 6. TIRC-C01-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: TIRC-REQ-F-001, TIRC-REQ-F-002, TIRC-REQ-F-003, TIRC-REQ-F-004, TIRC-REQ-F-005, TIRC-REQ-F-006, TIRC-REQ-F-007, TIRC-REQ-F-008, TIRC-REQ-F-009, TIRC-REQ-F-010, TIRC-REQ-F-011, TIRC-REQ-F-012, TIRC-REQ-F-013, TIRC-REQ-F-014_
  - _After: TIRC-C01-T1, TIRC-C01-T2, TIRC-C01-T3, TIRC-C01-T4_
