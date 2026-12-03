# Tasks: Set up the keyed user security file for sign-on (USPM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 143 of 144, money, security and audit. Money, security or audit, so last: it touches personal data, security, record updates; high risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] USPM-C10-T1 [business-rules] Implement the business rules. Requirements: USPM-REQ-F-073, USPM-REQ-F-074. Rules: USPM-BR-078, USPM-BR-079.
  - Keep each business rule exactly as specified.
- [ ] USPM-C10-T2 [api] Build the service. Requirements: USPM-REQ-N-001. Rules: USPM-BR-077. After: USPM-C10-T1.
  - USPM-BR-077: Seed the user store from a versioned seed data set (migration or fixture) that is rebuilt from scratch on each run and applied all-or-nothing, so a failed load leaves no partial set.
- [ ] USPM-C10-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: USPM-REQ-N-001, USPM-REQ-F-073, USPM-REQ-F-074. Criteria: USPM-C10-AC-01, USPM-C10-AC-02, USPM-C10-AC-03, USPM-C10-AC-04. Golden cases: USPM-C10-GD-01, USPM-C10-GD-02, USPM-C10-GD-03. After: USPM-C10-T1, USPM-C10-T2.
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C10.json: 3 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] USPM-C10-T4 [compliance] Review the handling of personal data, security. Requirements: USPM-REQ-N-001, USPM-REQ-F-073, USPM-REQ-F-074. After: USPM-C10-T1, USPM-C10-T2.
  - Check storage, logs, screens and audit against the rules.
