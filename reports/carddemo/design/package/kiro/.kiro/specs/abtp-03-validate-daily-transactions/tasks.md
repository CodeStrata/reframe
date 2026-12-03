# Implementation plan: Validate daily transactions (ABTP-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 77 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. ABTP-C03-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA01Y, CVTRA05Y, CVTRA06Y (see data-contracts.md).
  - _Requirements: ABTP-REQ-F-025, ABTP-REQ-F-026, ABTP-REQ-F-027, ABTP-REQ-F-028, ABTP-REQ-F-029, ABTP-REQ-F-030, ABTP-REQ-F-031_
- [ ] 2. ABTP-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-026, ABTP-REQ-F-027, ABTP-REQ-F-028, ABTP-REQ-F-029, ABTP-REQ-F-030, ABTP-REQ-F-031_
  - _Rules: ABTP-BR-027, ABTP-BR-028, ABTP-BR-029, ABTP-BR-030, ABTP-BR-031, ABTP-BR-032, ABTP-BR-033, ABTP-BR-034, ABTP-BR-035, ABTP-BR-036, ABTP-BR-037, ABTP-BR-038, ABTP-BR-039_
  - _After: ABTP-C03-T1_
- [ ] 3. ABTP-C03-T3 [api] Build the scheduled job
  - ABTP-BR-026: The validation result belongs to one transaction: create a fresh result (code 0, blank description) for every transaction so that no reason carries over from the one before.
  - _Requirements: ABTP-REQ-F-025_
  - _Rules: ABTP-BR-026_
  - _After: ABTP-C03-T1, ABTP-C03-T2_
- [ ] 4. ABTP-C03-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 27 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C03.json: 31 cases, 27 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-025, ABTP-REQ-F-026, ABTP-REQ-F-027, ABTP-REQ-F-028, ABTP-REQ-F-029, ABTP-REQ-F-030, ABTP-REQ-F-031_
  - _Criteria: ABTP-C03-AC-01, ABTP-C03-AC-02, ABTP-C03-AC-03, ABTP-C03-AC-04, ABTP-C03-AC-05, ABTP-C03-AC-06, ABTP-C03-AC-07, ABTP-C03-AC-08, ABTP-C03-AC-09, ABTP-C03-AC-10, ABTP-C03-AC-11, ABTP-C03-AC-12, ABTP-C03-AC-13, ABTP-C03-AC-14, ABTP-C03-AC-15, ABTP-C03-AC-16, ABTP-C03-AC-17, ABTP-C03-AC-18, ABTP-C03-AC-19, ABTP-C03-AC-20, ABTP-C03-AC-21, ABTP-C03-AC-22, ABTP-C03-AC-23, ABTP-C03-AC-24, ABTP-C03-AC-25, ABTP-C03-AC-26, ABTP-C03-AC-27_
  - _Golden cases: ABTP-C03-GD-01, ABTP-C03-GD-02, ABTP-C03-GD-03, ABTP-C03-GD-04, ABTP-C03-GD-05, ABTP-C03-GD-06, ABTP-C03-GD-07, ABTP-C03-GD-08, ABTP-C03-GD-09, ABTP-C03-GD-10, ABTP-C03-GD-11, ABTP-C03-GD-12, ABTP-C03-GD-13, ABTP-C03-GD-14, ABTP-C03-GD-15, ABTP-C03-GD-16, ABTP-C03-GD-17, ABTP-C03-GD-18, ABTP-C03-GD-19, ABTP-C03-GD-20, ABTP-C03-GD-21, ABTP-C03-GD-22, ABTP-C03-GD-23, ABTP-C03-GD-24, ABTP-C03-GD-25, ABTP-C03-GD-26, ABTP-C03-GD-27, ABTP-C03-GD-28, ABTP-C03-GD-29, ABTP-C03-GD-30, ABTP-C03-GD-31_
  - _After: ABTP-C03-T1, ABTP-C03-T2, ABTP-C03-T3_
- [ ] 5. ABTP-C03-T5 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-025, ABTP-REQ-F-026, ABTP-REQ-F-027, ABTP-REQ-F-028, ABTP-REQ-F-029, ABTP-REQ-F-030, ABTP-REQ-F-031_
  - _After: ABTP-C03-T1, ABTP-C03-T2, ABTP-C03-T3_
