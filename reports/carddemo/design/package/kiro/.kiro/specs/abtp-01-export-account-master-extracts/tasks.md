# Implementation plan: Export account master extracts (ABTP-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 75 of 144, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk.

- [ ] 1. ABTP-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y (see data-contracts.md).
  - Working records it passes or builds: CODATECN.
  - _Requirements: ABTP-REQ-F-001, ABTP-REQ-F-002, ABTP-REQ-F-003, ABTP-REQ-F-004, ABTP-REQ-F-005, ABTP-REQ-F-006, ABTP-REQ-F-007, ABTP-REQ-F-008, ABTP-REQ-F-009_
- [ ] 2. ABTP-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: ABTP-BR-007.
  - _Requirements: ABTP-REQ-F-004, ABTP-REQ-F-005, ABTP-REQ-F-006_
  - _Rules: ABTP-BR-004, ABTP-BR-005, ABTP-BR-006, ABTP-BR-007_
  - _After: ABTP-C01-T1_
- [ ] 3. ABTP-C01-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-008, ABTP-REQ-F-009_
  - _Rules: ABTP-BR-009, ABTP-BR-010_
  - _After: ABTP-C01-T1_
- [ ] 4. ABTP-C01-T4 [api] Build the scheduled job
  - ABTP-BR-001: A scheduled export that reads every account in turn and writes, for each account, one full account extract row, one cycle-balance row and two short rows (id and status; id, balance, credit limit and reissue year) for downstream consumers. The downstream format contract decides the record shapes.
  - ABTP-BR-002: Map each successfully read account straight to the status extract (id, active status) and the balance extract (id, current balance, credit limit, reissue year). The only transformation is taking the year from the reissue date.
  - ABTP-BR-003: A field-for-field mapping from the account record to the full extract row. Values are copied unchanged, so the mapping can be checked by comparing the source with the extract.
  - ABTP-BR-008: The export iterates over the whole account master and finishes normally when no accounts remain, closing its source. No end-of-file status handling is needed beyond the end of the iteration.
  - _Requirements: ABTP-REQ-F-001, ABTP-REQ-F-002, ABTP-REQ-F-003, ABTP-REQ-F-007_
  - _Rules: ABTP-BR-001, ABTP-BR-002, ABTP-BR-003, ABTP-BR-008_
  - _After: ABTP-C01-T1, ABTP-C01-T2, ABTP-C01-T3_
- [ ] 5. ABTP-C01-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 14 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C01.json: 8 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-001, ABTP-REQ-F-002, ABTP-REQ-F-003, ABTP-REQ-F-004, ABTP-REQ-F-005, ABTP-REQ-F-006, ABTP-REQ-F-007, ABTP-REQ-F-008, ABTP-REQ-F-009_
  - _Criteria: ABTP-C01-AC-01, ABTP-C01-AC-02, ABTP-C01-AC-03, ABTP-C01-AC-04, ABTP-C01-AC-05, ABTP-C01-AC-06, ABTP-C01-AC-07, ABTP-C01-AC-08, ABTP-C01-AC-09, ABTP-C01-AC-10, ABTP-C01-AC-11, ABTP-C01-AC-12, ABTP-C01-AC-13, ABTP-C01-AC-14_
  - _Golden cases: ABTP-C01-GD-01, ABTP-C01-GD-02, ABTP-C01-GD-03, ABTP-C01-GD-04, ABTP-C01-GD-05, ABTP-C01-GD-06, ABTP-C01-GD-07, ABTP-C01-GD-08_
  - _After: ABTP-C01-T1, ABTP-C01-T2, ABTP-C01-T3, ABTP-C01-T4_
- [ ] 6. ABTP-C01-T6 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-001, ABTP-REQ-F-002, ABTP-REQ-F-003, ABTP-REQ-F-004, ABTP-REQ-F-005, ABTP-REQ-F-006, ABTP-REQ-F-007, ABTP-REQ-F-008, ABTP-REQ-F-009_
  - _After: ABTP-C01-T1, ABTP-C01-T2, ABTP-C01-T3, ABTP-C01-T4_
