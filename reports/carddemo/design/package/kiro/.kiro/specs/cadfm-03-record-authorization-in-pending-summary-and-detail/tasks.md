# Implementation plan: Record authorization in pending summary and detail (CADFM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 102 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. CADFM-C03-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
  - _Requirements: CADFM-REQ-F-014, CADFM-REQ-F-015, CADFM-REQ-F-016, CADFM-REQ-F-017, CADFM-REQ-F-018, CADFM-REQ-F-019, CADFM-REQ-F-020, CADFM-REQ-F-021, CADFM-REQ-F-022_
- [ ] 2. CADFM-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CADFM-REQ-F-014, CADFM-REQ-F-017, CADFM-REQ-F-018, CADFM-REQ-F-019, CADFM-REQ-F-020, CADFM-REQ-F-021_
  - _Rules: CADFM-BR-012, CADFM-BR-013, CADFM-BR-016, CADFM-BR-017, CADFM-BR-018, CADFM-BR-019, CADFM-BR-020_
  - _After: CADFM-C03-T1_
- [ ] 3. CADFM-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CADFM-REQ-F-016_
  - _Rules: CADFM-BR-013, CADFM-BR-014, CADFM-BR-015_
  - _After: CADFM-C03-T1_
- [ ] 4. CADFM-C03-T4 [api] Build the services behind the screens
  - CADFM-BR-013: Create the account's pending-totals row (keyed by account ID, with customer ID and zeroed totals plus this authorization) in the same transaction as the authorization record; a failed insert raises 'I003' and aborts the request.
  - CADFM-BR-014: Update the existing pending-totals row for the account in place (an upsert shared with the insert case is acceptable); a failed update raises 'I003' and aborts the request. Guard against concurrent updates to the same account's totals.
  - CADFM-BR-021: Store a full authorization timestamp (to the millisecond) on each pending authorization and index it descending per account; the inverted YYDDD/HHMMSS key is only a legacy device for newest-first ordering and need not be reproduced.
  - _Requirements: CADFM-REQ-F-015, CADFM-REQ-F-022_
  - _Rules: CADFM-BR-014, CADFM-BR-021_
  - _After: CADFM-C03-T1, CADFM-C03-T2, CADFM-C03-T3_
- [ ] 5. CADFM-C03-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C03.json: 7 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CADFM-REQ-F-014, CADFM-REQ-F-015, CADFM-REQ-F-016, CADFM-REQ-F-017, CADFM-REQ-F-018, CADFM-REQ-F-019, CADFM-REQ-F-020, CADFM-REQ-F-021, CADFM-REQ-F-022_
  - _Criteria: CADFM-C03-AC-01, CADFM-C03-AC-02, CADFM-C03-AC-03, CADFM-C03-AC-04, CADFM-C03-AC-05, CADFM-C03-AC-06, CADFM-C03-AC-07, CADFM-C03-AC-08, CADFM-C03-AC-09, CADFM-C03-AC-10_
  - _Golden cases: CADFM-C03-GD-01, CADFM-C03-GD-02, CADFM-C03-GD-03, CADFM-C03-GD-04, CADFM-C03-GD-05, CADFM-C03-GD-06, CADFM-C03-GD-07_
  - _After: CADFM-C03-T1, CADFM-C03-T2, CADFM-C03-T3, CADFM-C03-T4_
- [ ] 6. CADFM-C03-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CADFM-REQ-F-014, CADFM-REQ-F-015, CADFM-REQ-F-016, CADFM-REQ-F-017, CADFM-REQ-F-018, CADFM-REQ-F-019, CADFM-REQ-F-020, CADFM-REQ-F-021, CADFM-REQ-F-022_
  - _After: CADFM-C03-T1, CADFM-C03-T2, CADFM-C03-T3, CADFM-C03-T4_
