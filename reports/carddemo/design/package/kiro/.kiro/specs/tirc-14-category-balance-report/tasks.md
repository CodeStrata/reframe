# Implementation plan: Category balance report (TIRC-C14)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 136 of 144, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk.

- [ ] 1. TIRC-C14-T1 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TIRC-REQ-F-148, TIRC-REQ-F-149, TIRC-REQ-F-150_
  - _Rules: TIRC-BR-147, TIRC-BR-148_
- [ ] 2. TIRC-C14-T2 [api] Build the scheduled job
  - TIRC-BR-146: Before reporting, the job removes the previous category balance report. It then takes a point-in-time snapshot of all category balance records and keeps it as a new version beside the earlier snapshots. The report is built from that snapshot, not from the live balances.
  - _Requirements: TIRC-REQ-F-147_
  - _Rules: TIRC-BR-146_
  - _After: TIRC-C14-T1_
- [ ] 3. TIRC-C14-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C14.json: 1 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-147, TIRC-REQ-F-148, TIRC-REQ-F-149, TIRC-REQ-F-150_
  - _Criteria: TIRC-C14-AC-01, TIRC-C14-AC-02, TIRC-C14-AC-03, TIRC-C14-AC-04, TIRC-C14-AC-05, TIRC-C14-AC-06_
  - _Golden cases: TIRC-C14-GD-01_
  - _After: TIRC-C14-T1, TIRC-C14-T2_
- [ ] 4. TIRC-C14-T4 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: TIRC-REQ-F-147, TIRC-REQ-F-148, TIRC-REQ-F-149, TIRC-REQ-F-150_
  - _After: TIRC-C14-T1, TIRC-C14-T2_
