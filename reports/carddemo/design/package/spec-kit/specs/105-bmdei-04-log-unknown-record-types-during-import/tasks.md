# Tasks: Log unknown record types during import (BMDEI-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 110 of 144, money, security and audit. Money, security or audit, so last: it touches audit; high risk. Follows Export account master extracts: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] BMDEI-C04-T1 [data] Model the data the capability reads and writes. Requirements: BMDEI-REQ-F-032, BMDEI-REQ-F-033, BMDEI-REQ-F-034.
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
- [ ] BMDEI-C04-T2 [business-rules] Implement the business rules. Requirements: BMDEI-REQ-F-033. Rules: BMDEI-BR-025. After: BMDEI-C04-T1.
  - Keep each business rule exactly as specified.
- [ ] BMDEI-C04-T3 [business-rules] Implement error handling and messages. Requirements: BMDEI-REQ-F-032, BMDEI-REQ-F-034. Rules: BMDEI-BR-026, BMDEI-BR-037, BMDEI-BR-038. After: BMDEI-C04-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] BMDEI-C04-T4 [api] Build the scheduled job. Requirements: BMDEI-REQ-F-032, BMDEI-REQ-F-033, BMDEI-REQ-F-034. Rules: BMDEI-BR-025, BMDEI-BR-026, BMDEI-BR-037, BMDEI-BR-038. After: BMDEI-C04-T1, BMDEI-C04-T2, BMDEI-C04-T3.
  - BMDEI-BR-026: The import's type dispatch sends any code other than 'C', 'A', 'X', 'T' or 'D' to the unknown-record handler, which writes the error log entry and updates the unknown and error counters.
- [ ] BMDEI-C04-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: BMDEI-REQ-F-032, BMDEI-REQ-F-033, BMDEI-REQ-F-034. Criteria: BMDEI-C04-AC-01, BMDEI-C04-AC-02, BMDEI-C04-AC-03, BMDEI-C04-AC-04, BMDEI-C04-AC-05, BMDEI-C04-AC-06, BMDEI-C04-AC-07, BMDEI-C04-AC-08. Golden cases: BMDEI-C04-GD-01, BMDEI-C04-GD-02, BMDEI-C04-GD-03, BMDEI-C04-GD-04, BMDEI-C04-GD-05. After: BMDEI-C04-T1, BMDEI-C04-T2, BMDEI-C04-T3, BMDEI-C04-T4.
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/BMDEI-C04.json: 5 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] BMDEI-C04-T6 [compliance] Review the handling of audit. Requirements: BMDEI-REQ-F-032, BMDEI-REQ-F-033, BMDEI-REQ-F-034. After: BMDEI-C04-T1, BMDEI-C04-T2, BMDEI-C04-T3, BMDEI-C04-T4.
  - Check storage, logs, screens and audit against the rules.
