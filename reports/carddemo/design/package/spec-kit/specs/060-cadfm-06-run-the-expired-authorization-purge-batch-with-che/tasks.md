# Tasks: Run the expired authorization purge batch with checkpoints (CADFM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 61 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Process authorization request messages from the queue: they share CIPAUDTY, CIPAUSMY.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CADFM-C06-T1 [data] Model the data the capability reads and writes. Requirements: CADFM-REQ-F-034, CADFM-REQ-F-035, CADFM-REQ-F-036, CADFM-REQ-F-037, CADFM-REQ-F-038, CADFM-REQ-F-039, CADFM-REQ-F-040, CADFM-REQ-F-041.
  - Stored records (file records, tables or entities): CIPAUSMY (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY.
- [ ] CADFM-C06-T2 [business-rules] Implement the business rules. Requirements: CADFM-REQ-F-035, CADFM-REQ-F-040, CADFM-REQ-F-041. Rules: CADFM-BR-034, CADFM-BR-039. After: CADFM-C06-T1.
  - Keep each business rule exactly as specified.
- [ ] CADFM-C06-T3 [business-rules] Implement error handling and messages. Requirements: CADFM-REQ-F-037. Rules: CADFM-BR-036. After: CADFM-C06-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CADFM-C06-T4 [api] Build the scheduled job. Requirements: CADFM-REQ-F-034, CADFM-REQ-F-036, CADFM-REQ-F-038, CADFM-REQ-F-039. Rules: CADFM-BR-033, CADFM-BR-035, CADFM-BR-037, CADFM-BR-038. After: CADFM-C06-T1, CADFM-C06-T2, CADFM-C06-T3.
  - CADFM-BR-033: A scheduled batch job in the new platform's job scheduler that runs the purge with read and delete access to the pending authorization store only.
  - CADFM-BR-035: Iterate account summaries in key order and, for each, its authorization details; decide on the summary only after all its details are assessed, then consider a checkpoint before the next account.
  - CADFM-BR-037: Job parameters for checkpoint frequency and progress-display frequency, defaulting to 5 and 10 when missing, blank or zero.
  - CADFM-BR-038: Commit the purge's deletions and persist a restart position (last account processed) whenever more accounts than the checkpoint frequency have been processed since the last commit, and once at the end, so a rerun resumes from that position.
- [ ] CADFM-C06-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CADFM-REQ-F-034, CADFM-REQ-F-035, CADFM-REQ-F-036, CADFM-REQ-F-037, CADFM-REQ-F-038, CADFM-REQ-F-039, CADFM-REQ-F-040, CADFM-REQ-F-041. Criteria: CADFM-C06-AC-01, CADFM-C06-AC-02, CADFM-C06-AC-03, CADFM-C06-AC-04, CADFM-C06-AC-05, CADFM-C06-AC-06, CADFM-C06-AC-07, CADFM-C06-AC-08, CADFM-C06-AC-09, CADFM-C06-AC-10, CADFM-C06-AC-11, CADFM-C06-AC-12. Golden cases: CADFM-C06-GD-01, CADFM-C06-GD-02. After: CADFM-C06-T1, CADFM-C06-T2, CADFM-C06-T3, CADFM-C06-T4.
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C06.json: 2 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
