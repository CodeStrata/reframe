# Implementation plan: Unload pending authorization summaries and details to GSAM files (PADBR-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 62 of 144, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Process authorization request messages from the queue: they share CIPAUDTY, CIPAUSMY.

- [ ] 1. PADBR-C02-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, IMSFUNCS, PADFLPCB, PASFLPCB, PAUTBPCB.
  - _Requirements: PADBR-REQ-F-005, PADBR-REQ-N-001, PADBR-REQ-F-006, PADBR-REQ-F-007, PADBR-REQ-F-008, PADBR-REQ-F-009, PADBR-REQ-F-010, PADBR-REQ-F-011, PADBR-REQ-F-012_
- [ ] 2. PADBR-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: PADBR-BR-006, PADBR-BR-011.
  - _Requirements: PADBR-REQ-F-008, PADBR-REQ-F-009, PADBR-REQ-F-007, PADBR-REQ-F-012_
  - _Rules: PADBR-BR-006, PADBR-BR-007, PADBR-BR-008, PADBR-BR-011_
  - _After: PADBR-C02-T1_
- [ ] 3. PADBR-C02-T3 [api] Build the scheduled job
  - PADBR-BR-003: A scheduled batch job that runs the summary-and-detail backup against the pending authorization store; no run-time parameters are needed.
  - PADBR-BR-004: Read the pending authorization summaries and details with non-blocking, read-only access (for example a consistent snapshot read), so that online authorization processing and other jobs keep working during the backup.
  - PADBR-BR-005: Two output targets, a summary file and a detail file, that already exist before the run, are written only by this job while it runs, and are retained (not cleaned up) whatever the outcome.
  - PADBR-BR-009: For each summary that is backed up, iterate its child authorization details in stored order and write each one to the detail file right after its summary, so the details stay grouped under their parent.
  - PADBR-BR-010: When a summary has no more details, end that summary's detail loop, log 'CHILD SEG FLAG GE : ' with the end-of-details flag, and move on to the next summary.
  - _Requirements: PADBR-REQ-F-005, PADBR-REQ-N-001, PADBR-REQ-F-006, PADBR-REQ-F-010, PADBR-REQ-F-011_
  - _Rules: PADBR-BR-003, PADBR-BR-004, PADBR-BR-005, PADBR-BR-009, PADBR-BR-010_
  - _After: PADBR-C02-T1, PADBR-C02-T2_
- [ ] 4. PADBR-C02-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/PADBR-C02.json: 7 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: PADBR-REQ-F-005, PADBR-REQ-N-001, PADBR-REQ-F-006, PADBR-REQ-F-007, PADBR-REQ-F-008, PADBR-REQ-F-009, PADBR-REQ-F-010, PADBR-REQ-F-011, PADBR-REQ-F-012_
  - _Criteria: PADBR-C02-AC-01, PADBR-C02-AC-02, PADBR-C02-AC-03, PADBR-C02-AC-04, PADBR-C02-AC-05, PADBR-C02-AC-06, PADBR-C02-AC-07, PADBR-C02-AC-08, PADBR-C02-AC-09, PADBR-C02-AC-10_
  - _Golden cases: PADBR-C02-GD-01, PADBR-C02-GD-02, PADBR-C02-GD-03, PADBR-C02-GD-04, PADBR-C02-GD-05, PADBR-C02-GD-06, PADBR-C02-GD-07_
  - _After: PADBR-C02-T1, PADBR-C02-T2, PADBR-C02-T3_
- [ ] 5. PADBR-C02-T5 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: PADBR-REQ-F-005, PADBR-REQ-N-001, PADBR-REQ-F-006, PADBR-REQ-F-007, PADBR-REQ-F-008, PADBR-REQ-F-009, PADBR-REQ-F-010, PADBR-REQ-F-011, PADBR-REQ-F-012_
  - _After: PADBR-C02-T1, PADBR-C02-T2, PADBR-C02-T3_
