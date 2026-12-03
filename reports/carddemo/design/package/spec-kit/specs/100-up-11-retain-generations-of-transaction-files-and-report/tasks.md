# Tasks: Retain generations of transaction files and reports (UP-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 19 of 144, read-only. Read-only, so first: it touches nothing on the list; low risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] UP-C11-T1 [business-rules] Implement the business rules. Requirements: UP-REQ-F-047, UP-REQ-F-048, UP-REQ-F-049, UP-REQ-F-050, UP-REQ-F-051, UP-REQ-F-052. Rules: UP-BR-047, UP-BR-048, UP-BR-049, UP-BR-050, UP-BR-051, UP-BR-052.
  - Keep each business rule exactly as specified.
- [ ] UP-C11-T2 [api] Build the scheduled job. Requirements: UP-REQ-F-053. Rules: UP-BR-053. After: UP-C11-T1.
  - UP-BR-053: Store transaction reports as versioned objects (for example, dated files in object storage) under a retention policy that keeps the 10 most recent and removes older ones automatically. This conflicts with the 5-report limit of the CardDemo setup, so the retention count must be confirmed with the owner.
- [ ] UP-C11-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: UP-REQ-F-047, UP-REQ-F-048, UP-REQ-F-049, UP-REQ-F-050, UP-REQ-F-051, UP-REQ-F-052, UP-REQ-F-053. Criteria: UP-C11-AC-01, UP-C11-AC-02, UP-C11-AC-03, UP-C11-AC-04, UP-C11-AC-05, UP-C11-AC-06, UP-C11-AC-07, UP-C11-AC-08. Golden cases: UP-C11-GD-01, UP-C11-GD-02, UP-C11-GD-03, UP-C11-GD-04, UP-C11-GD-05, UP-C11-GD-06, UP-C11-GD-07. After: UP-C11-T1, UP-C11-T2.
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C11.json: 7 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
