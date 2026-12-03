# Tasks: Transaction report for a period (TIRC-C17)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 139 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, reporting only; high risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] TIRC-C17-T1 [business-rules] Implement the business rules. Requirements: TIRC-REQ-F-158, TIRC-REQ-F-159, TIRC-REQ-F-160. Rules: TIRC-BR-154, TIRC-BR-155, TIRC-BR-156, TIRC-BR-157.
  - Keep each business rule exactly as specified.
- [ ] TIRC-C17-T2 [business-rules] Implement error handling and messages. Requirements: TIRC-REQ-F-162, TIRC-REQ-F-163. Rules: TIRC-BR-155, TIRC-BR-159, TIRC-BR-160.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] TIRC-C17-T3 [api] Build the scheduled job. Requirements: TIRC-REQ-F-157, TIRC-REQ-F-161. Rules: TIRC-BR-153, TIRC-BR-158. After: TIRC-C17-T1, TIRC-C17-T2.
  - TIRC-BR-153: The first step of the report run takes a full point-in-time export of the transaction store into a new, versioned transaction backup in the full transaction record layout. This is the same snapshot the standalone backup job takes, and it can share that job's implementation.
  - TIRC-BR-158: The report step reads the card-ordered transactions for the period. For each one it looks up the card cross-reference by card number and the transaction type and category descriptions by their codes, and it takes the report period from the stored report dates. It writes a new version of the report as printable lines 133 characters wide.
- [ ] TIRC-C17-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: TIRC-REQ-F-157, TIRC-REQ-F-158, TIRC-REQ-F-159, TIRC-REQ-F-160, TIRC-REQ-F-161, TIRC-REQ-F-162, TIRC-REQ-F-163. Criteria: TIRC-C17-AC-01, TIRC-C17-AC-02, TIRC-C17-AC-03, TIRC-C17-AC-04, TIRC-C17-AC-05, TIRC-C17-AC-06, TIRC-C17-AC-07, TIRC-C17-AC-08, TIRC-C17-AC-09, TIRC-C17-AC-10, TIRC-C17-AC-11. Golden cases: TIRC-C17-GD-01, TIRC-C17-GD-02, TIRC-C17-GD-03, TIRC-C17-GD-04, TIRC-C17-GD-05, TIRC-C17-GD-06, TIRC-C17-GD-07, TIRC-C17-GD-08, TIRC-C17-GD-09, TIRC-C17-GD-10, TIRC-C17-GD-11, TIRC-C17-GD-12, TIRC-C17-GD-13, TIRC-C17-GD-14, TIRC-C17-GD-15. After: TIRC-C17-T1, TIRC-C17-T2, TIRC-C17-T3.
  - 11 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C17.json: 15 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] TIRC-C17-T5 [compliance] Review the handling of card data, money. Requirements: TIRC-REQ-F-157, TIRC-REQ-F-158, TIRC-REQ-F-159, TIRC-REQ-F-160, TIRC-REQ-F-161, TIRC-REQ-F-162, TIRC-REQ-F-163. After: TIRC-C17-T1, TIRC-C17-T2, TIRC-C17-T3.
  - Check storage, logs, screens and audit against the rules.
