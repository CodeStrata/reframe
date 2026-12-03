# Implementation plan: Extract pending authorizations to root and child sequential files (PADBR-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 63 of 144, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Process authorization request messages from the queue: they share CIPAUDTY, CIPAUSMY.

- [ ] 1. PADBR-C03-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, IMSFUNCS, PAUTBPCB.
  - _Requirements: PADBR-REQ-F-013, PADBR-REQ-F-014, PADBR-REQ-F-015, PADBR-REQ-F-016, PADBR-REQ-F-017, PADBR-REQ-F-018, PADBR-REQ-F-019, PADBR-REQ-F-020, PADBR-REQ-F-021, PADBR-REQ-F-022, PADBR-REQ-F-023, PADBR-REQ-F-024_
- [ ] 2. PADBR-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: PADBR-BR-018.
  - _Requirements: PADBR-REQ-F-020, PADBR-REQ-F-019_
  - _Rules: PADBR-BR-018, PADBR-BR-019, PADBR-BR-020_
  - _After: PADBR-C03-T1_
- [ ] 3. PADBR-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: PADBR-REQ-F-016, PADBR-REQ-F-017, PADBR-REQ-F-022, PADBR-REQ-F-023, PADBR-REQ-F-024_
  - _Rules: PADBR-BR-015, PADBR-BR-016, PADBR-BR-022, PADBR-BR-023, PADBR-BR-024_
  - _After: PADBR-C03-T1_
- [ ] 4. PADBR-C03-T4 [api] Build the scheduled job
  - PADBR-BR-012: A scheduled extract job with read-only access to pending authorization summaries and their details that writes two output files, the summary extract and the detail extract.
  - PADBR-BR-013: The summary extract is recreated from scratch on every run (previous one removed first) and holds one fixed-format record per authorization summary, in the format the reload expects.
  - PADBR-BR-014: The detail extract is recreated from scratch on every run and holds one fixed-format record per authorization detail, each prefixed with its parent account number as the key the reload uses to find the summary.
  - PADBR-BR-017: Open both outputs once, stream every summary in database order until the end of the data, then close both outputs; a single sequential pass, no random access needed.
  - PADBR-BR-019: For each summary whose account ID is a valid number, write the summary record and then iterate that summary's child details; summaries without a numeric account ID are skipped with their details.
  - PADBR-BR-021: Each detail record written carries the parent summary's account number followed by the full authorization detail, so the reload can reattach it to its summary by a keyed lookup on account ID.
  - _Requirements: PADBR-REQ-F-013, PADBR-REQ-F-014, PADBR-REQ-F-015, PADBR-REQ-F-018, PADBR-REQ-F-021_
  - _Rules: PADBR-BR-012, PADBR-BR-013, PADBR-BR-014, PADBR-BR-017, PADBR-BR-021_
  - _After: PADBR-C03-T1, PADBR-C03-T2, PADBR-C03-T3_
- [ ] 5. PADBR-C03-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 16 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/PADBR-C03.json: 11 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: PADBR-REQ-F-013, PADBR-REQ-F-014, PADBR-REQ-F-015, PADBR-REQ-F-016, PADBR-REQ-F-017, PADBR-REQ-F-018, PADBR-REQ-F-019, PADBR-REQ-F-020, PADBR-REQ-F-021, PADBR-REQ-F-022, PADBR-REQ-F-023, PADBR-REQ-F-024_
  - _Criteria: PADBR-C03-AC-01, PADBR-C03-AC-02, PADBR-C03-AC-03, PADBR-C03-AC-04, PADBR-C03-AC-05, PADBR-C03-AC-06, PADBR-C03-AC-07, PADBR-C03-AC-08, PADBR-C03-AC-09, PADBR-C03-AC-10, PADBR-C03-AC-11, PADBR-C03-AC-12, PADBR-C03-AC-13, PADBR-C03-AC-14, PADBR-C03-AC-15, PADBR-C03-AC-16_
  - _Golden cases: PADBR-C03-GD-01, PADBR-C03-GD-02, PADBR-C03-GD-03, PADBR-C03-GD-04, PADBR-C03-GD-05, PADBR-C03-GD-06, PADBR-C03-GD-07, PADBR-C03-GD-08, PADBR-C03-GD-09, PADBR-C03-GD-10, PADBR-C03-GD-11_
  - _After: PADBR-C03-T1, PADBR-C03-T2, PADBR-C03-T3, PADBR-C03-T4_
- [ ] 6. PADBR-C03-T6 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: PADBR-REQ-F-013, PADBR-REQ-F-014, PADBR-REQ-F-015, PADBR-REQ-F-016, PADBR-REQ-F-017, PADBR-REQ-F-018, PADBR-REQ-F-019, PADBR-REQ-F-020, PADBR-REQ-F-021, PADBR-REQ-F-022, PADBR-REQ-F-023, PADBR-REQ-F-024_
  - _After: PADBR-C03-T1, PADBR-C03-T2, PADBR-C03-T3, PADBR-C03-T4_
