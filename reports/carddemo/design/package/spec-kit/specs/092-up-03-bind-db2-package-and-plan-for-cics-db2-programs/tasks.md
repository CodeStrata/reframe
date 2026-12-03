# Tasks: Bind DB2 package and plan for CICS-DB2 programs (UP-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 142 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] UP-C03-T1 [business-rules] Implement error handling and messages. Requirements: UP-REQ-F-009. Rules: UP-BR-008.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] UP-C03-T2 [api] Build the scheduled job. Requirements: UP-REQ-F-007, UP-REQ-F-008. Rules: UP-BR-006, UP-BR-007. After: UP-C03-T1.
  - UP-BR-006: A deployment step registers the program's database access (bind or migration of its SQL) in the CARDDEMO collection and schema, replacing the previous registration. It uses cursor-stability isolation with current data and no explain. It runs only when all earlier build steps (precompile, translate, compile, link) succeeded with code 0. Encoding is EBCDIC only while the platform is unchanged.
  - UP-BR-007: A follow-on deployment step refreshes the application-level database access (default plan 'CARDDEMO') over every program registered in the CARDDEMO collection. It replaces the old access but retains existing grants, with cursor-stability isolation and current data. It runs when the package step returned 4 or less, and also when the package step was skipped, because its condition only looks at the package step.
- [ ] UP-C03-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: UP-REQ-F-007, UP-REQ-F-008, UP-REQ-F-009. Criteria: UP-C03-AC-01, UP-C03-AC-02, UP-C03-AC-03, UP-C03-AC-04, UP-C03-AC-05. Golden cases: UP-C03-GD-01, UP-C03-GD-02, UP-C03-GD-03, UP-C03-GD-04. After: UP-C03-T1, UP-C03-T2.
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C03.json: 4 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] UP-C03-T4 [compliance] Review the handling of security. Requirements: UP-REQ-F-007, UP-REQ-F-008, UP-REQ-F-009. After: UP-C03-T1, UP-C03-T2.
  - Check storage, logs, screens and audit against the rules.
