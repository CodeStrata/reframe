# Implementation plan: Convert dates between YYYYMMDD and YYYY-MM-DD (UP-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 17 of 144, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] 1. UP-C08-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: UP-REQ-F-037, UP-REQ-F-038, UP-REQ-F-039, UP-REQ-F-040, UP-REQ-F-041_
  - _Rules: UP-BR-037, UP-BR-038, UP-BR-039, UP-BR-040, UP-BR-041_
- [ ] 2. UP-C08-T2 [api] Build the scheduled job
  - UP-BR-043: The account extract formats the reissue date as YYYYMMDD when writing each record. In the new application this is a shared date-formatting function the extract calls, not a separate program call.
  - _Requirements: UP-REQ-F-043, UP-REQ-F-042_
  - _Rules: UP-BR-043_
  - _After: UP-C08-T1_
- [ ] 3. UP-C08-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C08.json: 6 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: UP-REQ-F-037, UP-REQ-F-038, UP-REQ-F-039, UP-REQ-F-040, UP-REQ-F-041, UP-REQ-F-042, UP-REQ-F-043_
  - _Criteria: UP-C08-AC-01, UP-C08-AC-02, UP-C08-AC-03, UP-C08-AC-04, UP-C08-AC-05, UP-C08-AC-06, UP-C08-AC-07_
  - _Golden cases: UP-C08-GD-01, UP-C08-GD-02, UP-C08-GD-03, UP-C08-GD-04, UP-C08-GD-05, UP-C08-GD-06_
  - _After: UP-C08-T1, UP-C08-T2_
