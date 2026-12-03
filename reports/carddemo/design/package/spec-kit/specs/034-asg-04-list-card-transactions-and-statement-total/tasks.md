# Tasks: List card transactions and statement total (ASG-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds ASG-C01 Prepare card transactions for statements**, which only move or prepare data for this capability: their business needs are built here.

**Order of replacement:** 95 of 144, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk. Follows Export account master extracts: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] ASG-C04-T1 [data] Model the data the capability reads and writes. Requirements: ASG-REQ-F-020, ASG-REQ-F-021, ASG-REQ-F-022, ASG-REQ-F-023, ASG-REQ-F-024.
  - Working records it passes or builds: COSTM01, CUSTREC, CVACT01Y, CVACT03Y.
- [ ] ASG-C04-T2 [business-rules] Implement the business rules. Requirements: ASG-REQ-F-020. Rules: ASG-BR-020, ASG-BR-021. After: ASG-C04-T1.
  - Keep each business rule exactly as specified.
- [ ] ASG-C04-T3 [business-rules] Implement error handling and messages. Requirements: ASG-REQ-F-021, ASG-REQ-F-022, ASG-REQ-F-024. Rules: ASG-BR-021, ASG-BR-022, ASG-BR-023, ASG-BR-025. After: ASG-C04-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] ASG-C04-T4 [api] Build the scheduled job. Requirements: ASG-REQ-F-023. Rules: ASG-BR-024. After: ASG-C04-T1, ASG-C04-T2, ASG-C04-T3.
  - ASG-BR-024: Look up each card's transactions by card number, for example with a keyed or indexed lookup, or by merging the ordered card list with the ordered transactions. A card with no transactions must give an empty list, not an error. No sequential search with an early stop is needed.
- [ ] ASG-C04-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: ASG-REQ-F-020, ASG-REQ-F-021, ASG-REQ-F-022, ASG-REQ-F-023, ASG-REQ-F-024. Criteria: ASG-C04-AC-01, ASG-C04-AC-02, ASG-C04-AC-03, ASG-C04-AC-04, ASG-C04-AC-05, ASG-C04-AC-06, ASG-C04-AC-07. Golden cases: ASG-C04-GD-01, ASG-C04-GD-02, ASG-C04-GD-03. After: ASG-C04-T1, ASG-C04-T2, ASG-C04-T3, ASG-C04-T4.
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ASG-C04.json: 3 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] ASG-C04-T6 [compliance] Review the handling of money. Requirements: ASG-REQ-F-020, ASG-REQ-F-021, ASG-REQ-F-022, ASG-REQ-F-023, ASG-REQ-F-024. After: ASG-C04-T1, ASG-C04-T2, ASG-C04-T3, ASG-C04-T4.
  - Check storage, logs, screens and audit against the rules.
