# Implementation plan: Log unknown record types during import (BMDEI-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 110 of 144, money, security and audit. Money, security or audit, so last: it touches audit; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. BMDEI-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
  - _Requirements: BMDEI-REQ-F-032, BMDEI-REQ-F-033, BMDEI-REQ-F-034_
- [ ] 2. BMDEI-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: BMDEI-REQ-F-033_
  - _Rules: BMDEI-BR-025_
  - _After: BMDEI-C04-T1_
- [ ] 3. BMDEI-C04-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: BMDEI-REQ-F-032, BMDEI-REQ-F-034_
  - _Rules: BMDEI-BR-026, BMDEI-BR-037, BMDEI-BR-038_
  - _After: BMDEI-C04-T1_
- [ ] 4. BMDEI-C04-T4 [api] Build the scheduled job
  - BMDEI-BR-026: The import's type dispatch sends any code other than 'C', 'A', 'X', 'T' or 'D' to the unknown-record handler, which writes the error log entry and updates the unknown and error counters.
  - _Requirements: BMDEI-REQ-F-032, BMDEI-REQ-F-033, BMDEI-REQ-F-034_
  - _Rules: BMDEI-BR-025, BMDEI-BR-026, BMDEI-BR-037, BMDEI-BR-038_
  - _After: BMDEI-C04-T1, BMDEI-C04-T2, BMDEI-C04-T3_
- [ ] 5. BMDEI-C04-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/BMDEI-C04.json: 5 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: BMDEI-REQ-F-032, BMDEI-REQ-F-033, BMDEI-REQ-F-034_
  - _Criteria: BMDEI-C04-AC-01, BMDEI-C04-AC-02, BMDEI-C04-AC-03, BMDEI-C04-AC-04, BMDEI-C04-AC-05, BMDEI-C04-AC-06, BMDEI-C04-AC-07, BMDEI-C04-AC-08_
  - _Golden cases: BMDEI-C04-GD-01, BMDEI-C04-GD-02, BMDEI-C04-GD-03, BMDEI-C04-GD-04, BMDEI-C04-GD-05_
  - _After: BMDEI-C04-T1, BMDEI-C04-T2, BMDEI-C04-T3, BMDEI-C04-T4_
- [ ] 6. BMDEI-C04-T6 [compliance] Review the handling of audit
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: BMDEI-REQ-F-032, BMDEI-REQ-F-033, BMDEI-REQ-F-034_
  - _After: BMDEI-C04-T1, BMDEI-C04-T2, BMDEI-C04-T3, BMDEI-C04-T4_
