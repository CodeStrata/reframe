# Implementation plan: Export the full card portfolio to one migration file (BMDEI-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 108 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data, security; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. BMDEI-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
  - _Requirements: BMDEI-REQ-F-001, BMDEI-REQ-F-002, BMDEI-REQ-F-003, BMDEI-REQ-F-004, BMDEI-REQ-F-005, BMDEI-REQ-F-006, BMDEI-REQ-F-007, BMDEI-REQ-F-008, BMDEI-REQ-F-009, BMDEI-REQ-F-010, BMDEI-REQ-F-011, BMDEI-REQ-F-012, BMDEI-REQ-F-013, BMDEI-REQ-N-001, BMDEI-REQ-F-014_
- [ ] 2. BMDEI-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: BMDEI-REQ-F-005, BMDEI-REQ-F-008, BMDEI-REQ-N-001_
  - _Rules: BMDEI-BR-005, BMDEI-BR-008, BMDEI-BR-014_
  - _After: BMDEI-C01-T1_
- [ ] 3. BMDEI-C01-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: BMDEI-REQ-F-014_
  - _Rules: BMDEI-BR-015_
  - _After: BMDEI-C01-T1_
- [ ] 4. BMDEI-C01-T4 [api] Build the scheduled job
  - BMDEI-BR-001: Read the clock once at job start, format it as 'YYYY-MM-DD HH:MM:SS.00' and pass that value to every record writer. Do not read the clock again for each record.
  - BMDEI-BR-002: Each run writes to a new, empty migration target, either by replacing any earlier file or by writing a new versioned object. Nothing from an earlier run may be appended to or mixed into it.
  - BMDEI-BR-003: A scheduled batch job with read-only access to the customer, account, cross-reference, transaction and card stores. It must not lock out online users while it runs, and it writes its run messages to the job log.
  - BMDEI-BR-004: The job runs in fixed steps (prepare, then customers, accounts, cross-references, transactions, cards) into one output, so record types appear in that order in the file.
  - BMDEI-BR-006: One run-wide counter, starting at 1, held by the job and shared by all record-type writers. It is never reset between record types.
  - BMDEI-BR-007: Each output record carries a common header: the run timestamp taken at start and the next value of the shared sequence counter.
  - BMDEI-BR-009: Read every customer in full and map it to a type 'C' migration record with the listed fields, one output record per customer.
  - BMDEI-BR-010: Read every account in full and map it to a type 'A' migration record with the listed fields, one output record per account.
  - BMDEI-BR-011: Read every card cross-reference in full and map it to a type 'X' migration record (card number, customer id, account id).
  - BMDEI-BR-012: Read every transaction in full and map it to a type 'T' migration record with the listed fields, one output record per transaction.
  - BMDEI-BR-013: Read every card in full and map it to a type 'D' migration record with the common header (run timestamp, sequence, branch '0001', region 'NORTH') and the card fields.
  - _Requirements: BMDEI-REQ-F-001, BMDEI-REQ-F-002, BMDEI-REQ-F-003, BMDEI-REQ-F-004, BMDEI-REQ-F-006, BMDEI-REQ-F-007, BMDEI-REQ-F-009, BMDEI-REQ-F-010, BMDEI-REQ-F-011, BMDEI-REQ-F-012, BMDEI-REQ-F-013_
  - _Rules: BMDEI-BR-001, BMDEI-BR-002, BMDEI-BR-003, BMDEI-BR-004, BMDEI-BR-006, BMDEI-BR-007, BMDEI-BR-009, BMDEI-BR-010, BMDEI-BR-011, BMDEI-BR-012, BMDEI-BR-013_
  - _After: BMDEI-C01-T1, BMDEI-C01-T2, BMDEI-C01-T3_
- [ ] 5. BMDEI-C01-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 19 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/BMDEI-C01.json: 7 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: BMDEI-REQ-F-001, BMDEI-REQ-F-002, BMDEI-REQ-F-003, BMDEI-REQ-F-004, BMDEI-REQ-F-005, BMDEI-REQ-F-006, BMDEI-REQ-F-007, BMDEI-REQ-F-008, BMDEI-REQ-F-009, BMDEI-REQ-F-010, BMDEI-REQ-F-011, BMDEI-REQ-F-012, BMDEI-REQ-F-013, BMDEI-REQ-N-001, BMDEI-REQ-F-014_
  - _Criteria: BMDEI-C01-AC-01, BMDEI-C01-AC-02, BMDEI-C01-AC-03, BMDEI-C01-AC-04, BMDEI-C01-AC-05, BMDEI-C01-AC-06, BMDEI-C01-AC-07, BMDEI-C01-AC-08, BMDEI-C01-AC-09, BMDEI-C01-AC-10, BMDEI-C01-AC-11, BMDEI-C01-AC-12, BMDEI-C01-AC-13, BMDEI-C01-AC-14, BMDEI-C01-AC-15, BMDEI-C01-AC-16, BMDEI-C01-AC-17, BMDEI-C01-AC-18, BMDEI-C01-AC-19_
  - _Golden cases: BMDEI-C01-GD-01, BMDEI-C01-GD-02, BMDEI-C01-GD-03, BMDEI-C01-GD-04, BMDEI-C01-GD-05, BMDEI-C01-GD-06, BMDEI-C01-GD-07_
  - _After: BMDEI-C01-T1, BMDEI-C01-T2, BMDEI-C01-T3, BMDEI-C01-T4_
- [ ] 6. BMDEI-C01-T6 [compliance] Review the handling of card data, money, personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: BMDEI-REQ-F-001, BMDEI-REQ-F-002, BMDEI-REQ-F-003, BMDEI-REQ-F-004, BMDEI-REQ-F-005, BMDEI-REQ-F-006, BMDEI-REQ-F-007, BMDEI-REQ-F-008, BMDEI-REQ-F-009, BMDEI-REQ-F-010, BMDEI-REQ-F-011, BMDEI-REQ-F-012, BMDEI-REQ-F-013, BMDEI-REQ-N-001, BMDEI-REQ-F-014_
  - _After: BMDEI-C01-T1, BMDEI-C01-T2, BMDEI-C01-T3, BMDEI-C01-T4_
