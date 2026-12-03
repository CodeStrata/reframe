# Tasks: Run batch interest calculation and daily transaction posting (ABTP-C29)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 133 of 144, money, security and audit. Money, security or audit, so last: it touches money, record updates; high risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] ABTP-C29-T1 [business-rules] Implement the business rules. Requirements: ABTP-REQ-F-248, ABTP-REQ-F-251, ABTP-REQ-F-249. Rules: ABTP-BR-288, ABTP-BR-289, ABTP-BR-291.
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: ABTP-BR-289.
- [ ] ABTP-C29-T2 [api] Build the scheduled job. Requirements: ABTP-REQ-F-247, ABTP-REQ-F-250. Rules: ABTP-BR-287, ABTP-BR-290. After: ABTP-C29-T1.
  - ABTP-BR-287: A monthly scheduled job that takes the processing date as a parameter, currently '2022071800', rather than as a hard-coded value. It reads category balances, card links and disclosure groups and updates accounts in transactions.
  - ABTP-BR-290: A daily scheduled job that reads the day's transaction input and updates transactions, accounts and category balances. Online users keep access while it runs, so the job must use row-level transactional updates rather than exclusive table locks.
- [ ] ABTP-C29-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: ABTP-REQ-F-247, ABTP-REQ-F-248, ABTP-REQ-F-249, ABTP-REQ-F-250, ABTP-REQ-F-251. Criteria: ABTP-C29-AC-01, ABTP-C29-AC-02, ABTP-C29-AC-03, ABTP-C29-AC-04, ABTP-C29-AC-05, ABTP-C29-AC-06, ABTP-C29-AC-07. Golden cases: ABTP-C29-GD-01, ABTP-C29-GD-02, ABTP-C29-GD-03, ABTP-C29-GD-04, ABTP-C29-GD-05. After: ABTP-C29-T1, ABTP-C29-T2.
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C29.json: 5 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] ABTP-C29-T4 [compliance] Review the handling of money. Requirements: ABTP-REQ-F-247, ABTP-REQ-F-248, ABTP-REQ-F-249, ABTP-REQ-F-250, ABTP-REQ-F-251. After: ABTP-C29-T1, ABTP-C29-T2.
  - Check storage, logs, screens and audit against the rules.
