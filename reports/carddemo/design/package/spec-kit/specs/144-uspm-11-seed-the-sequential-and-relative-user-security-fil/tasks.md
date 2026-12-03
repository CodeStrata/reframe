# Tasks: Seed the sequential and relative user security files (USPM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 144 of 144, money, security and audit. Money, security or audit, so last: it touches personal data, security, record updates; high risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] USPM-C11-T1 [business-rules] Implement the business rules. Requirements: USPM-REQ-F-075, USPM-REQ-F-076, USPM-REQ-F-077. Rules: USPM-BR-080, USPM-BR-081, USPM-BR-082.
  - Keep each business rule exactly as specified.
- [ ] USPM-C11-T2 [api] Build the scheduled job. Requirements: USPM-REQ-N-002, USPM-REQ-N-003. Rules: USPM-BR-083, USPM-BR-084. After: USPM-C11-T1.
  - USPM-BR-083: A seed step that empties the relative-record user store and loads every seed user into it, run regardless of earlier steps' outcome; if the modern design needs no separate store, it becomes a no-op on the single user store.
  - USPM-BR-084: A seed step that empties the entry-sequenced user store and loads every seed user into it in seed order, run regardless of earlier steps' outcome; if the modern design needs no separate store, it becomes a no-op on the single user store.
- [ ] USPM-C11-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: USPM-REQ-F-075, USPM-REQ-F-076, USPM-REQ-F-077, USPM-REQ-N-002, USPM-REQ-N-003. Criteria: USPM-C11-AC-01, USPM-C11-AC-02, USPM-C11-AC-03, USPM-C11-AC-04, USPM-C11-AC-05, USPM-C11-AC-06. Golden cases: USPM-C11-GD-01, USPM-C11-GD-02, USPM-C11-GD-03. After: USPM-C11-T1, USPM-C11-T2.
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C11.json: 3 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] USPM-C11-T4 [compliance] Review the handling of personal data, security. Requirements: USPM-REQ-F-075, USPM-REQ-F-076, USPM-REQ-F-077, USPM-REQ-N-002, USPM-REQ-N-003. After: USPM-C11-T1, USPM-C11-T2.
  - Check storage, logs, screens and audit against the rules.
