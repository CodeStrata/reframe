# Implementation plan: Abort the import on any file failure (BMDEI-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 48 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share CVACT01Y, CVACT03Y, CVCUS01Y.

- [ ] 1. BMDEI-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
  - _Requirements: BMDEI-REQ-F-035, BMDEI-REQ-F-036, BMDEI-REQ-F-037, BMDEI-REQ-F-038, BMDEI-REQ-F-039, BMDEI-REQ-F-040_
- [ ] 2. BMDEI-C05-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: BMDEI-REQ-F-035, BMDEI-REQ-F-036, BMDEI-REQ-F-037, BMDEI-REQ-F-038, BMDEI-REQ-F-039, BMDEI-REQ-F-040_
  - _Rules: BMDEI-BR-022, BMDEI-BR-039, BMDEI-BR-040, BMDEI-BR-041, BMDEI-BR-042, BMDEI-BR-043, BMDEI-BR-044_
  - _After: BMDEI-C05-T1_
- [ ] 3. BMDEI-C05-T3 [api] Build the scheduled job
  - Build the scheduled job: CBIMPORT in the legacy source.
  - _Requirements: BMDEI-REQ-F-035, BMDEI-REQ-F-036, BMDEI-REQ-F-037, BMDEI-REQ-F-038, BMDEI-REQ-F-039, BMDEI-REQ-F-040_
  - _Rules: BMDEI-BR-022, BMDEI-BR-039, BMDEI-BR-040, BMDEI-BR-041, BMDEI-BR-042, BMDEI-BR-043, BMDEI-BR-044_
  - _After: BMDEI-C05-T1, BMDEI-C05-T2_
- [ ] 4. BMDEI-C05-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/BMDEI-C05.json: 10 cases, 7 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: BMDEI-REQ-F-035, BMDEI-REQ-F-036, BMDEI-REQ-F-037, BMDEI-REQ-F-038, BMDEI-REQ-F-039, BMDEI-REQ-F-040_
  - _Criteria: BMDEI-C05-AC-01, BMDEI-C05-AC-02, BMDEI-C05-AC-03, BMDEI-C05-AC-04, BMDEI-C05-AC-05, BMDEI-C05-AC-06, BMDEI-C05-AC-07, BMDEI-C05-AC-08_
  - _Golden cases: BMDEI-C05-GD-01, BMDEI-C05-GD-02, BMDEI-C05-GD-03, BMDEI-C05-GD-04, BMDEI-C05-GD-05, BMDEI-C05-GD-06, BMDEI-C05-GD-07, BMDEI-C05-GD-08, BMDEI-C05-GD-09, BMDEI-C05-GD-10_
  - _After: BMDEI-C05-T1, BMDEI-C05-T2, BMDEI-C05-T3_
