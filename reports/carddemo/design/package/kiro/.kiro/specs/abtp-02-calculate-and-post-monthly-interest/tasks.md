# Implementation plan: Calculate and post monthly interest (ABTP-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 76 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. ABTP-C02-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA01Y, CVTRA02Y, CVTRA05Y (see data-contracts.md).
  - _Requirements: ABTP-REQ-F-010, ABTP-REQ-F-011, ABTP-REQ-F-012, ABTP-REQ-F-013, ABTP-REQ-F-014, ABTP-REQ-F-015, ABTP-REQ-F-016, ABTP-REQ-F-017, ABTP-REQ-F-018, ABTP-REQ-F-019, ABTP-REQ-F-020, ABTP-REQ-F-021, ABTP-REQ-F-022, ABTP-REQ-F-023, ABTP-REQ-F-024_
- [ ] 2. ABTP-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: ABTP-BR-017.
  - _Requirements: ABTP-REQ-F-011, ABTP-REQ-F-012, ABTP-REQ-F-013, ABTP-REQ-F-014, ABTP-REQ-F-015, ABTP-REQ-F-018, ABTP-REQ-F-020, ABTP-REQ-F-021, ABTP-REQ-F-016_
  - _Rules: ABTP-BR-012, ABTP-BR-013, ABTP-BR-014, ABTP-BR-015, ABTP-BR-016, ABTP-BR-017, ABTP-BR-019, ABTP-BR-021, ABTP-BR-022_
  - _After: ABTP-C02-T1_
- [ ] 3. ABTP-C02-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-022, ABTP-REQ-F-023, ABTP-REQ-F-024_
  - _Rules: ABTP-BR-023, ABTP-BR-024, ABTP-BR-025_
  - _After: ABTP-C02-T1_
- [ ] 4. ABTP-C02-T4 [api] Build the scheduled job
  - ABTP-BR-011: A monthly scheduled job that streams category balances ordered by account, transaction type and category, keeps a running count for the run log, and processes each one until none remain. The ordering is what lets interest be totalled per account.
  - ABTP-BR-018: Control-break bookkeeping: the first record of the run opens the first account group, and nothing is posted for a previous account. If the new application groups records by account, it does not need this flag.
  - ABTP-BR-020: On each new account group, start the interest total at 0 and fetch the account record and its card cross-reference by account id (keyed lookups). The interest transactions then carry the card number, and the account can be updated at the end of the group.
  - _Requirements: ABTP-REQ-F-010, ABTP-REQ-F-017, ABTP-REQ-F-019_
  - _Rules: ABTP-BR-011, ABTP-BR-018, ABTP-BR-020_
  - _After: ABTP-C02-T1, ABTP-C02-T2, ABTP-C02-T3_
- [ ] 5. ABTP-C02-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 20 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C02.json: 23 cases, 7 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-010, ABTP-REQ-F-011, ABTP-REQ-F-012, ABTP-REQ-F-013, ABTP-REQ-F-014, ABTP-REQ-F-015, ABTP-REQ-F-016, ABTP-REQ-F-017, ABTP-REQ-F-018, ABTP-REQ-F-019, ABTP-REQ-F-020, ABTP-REQ-F-021, ABTP-REQ-F-022, ABTP-REQ-F-023, ABTP-REQ-F-024_
  - _Criteria: ABTP-C02-AC-01, ABTP-C02-AC-02, ABTP-C02-AC-03, ABTP-C02-AC-04, ABTP-C02-AC-05, ABTP-C02-AC-06, ABTP-C02-AC-07, ABTP-C02-AC-08, ABTP-C02-AC-09, ABTP-C02-AC-10, ABTP-C02-AC-11, ABTP-C02-AC-12, ABTP-C02-AC-13, ABTP-C02-AC-14, ABTP-C02-AC-15, ABTP-C02-AC-16, ABTP-C02-AC-17, ABTP-C02-AC-18, ABTP-C02-AC-19, ABTP-C02-AC-20_
  - _Golden cases: ABTP-C02-GD-01, ABTP-C02-GD-02, ABTP-C02-GD-03, ABTP-C02-GD-04, ABTP-C02-GD-05, ABTP-C02-GD-06, ABTP-C02-GD-07, ABTP-C02-GD-08, ABTP-C02-GD-09, ABTP-C02-GD-10, ABTP-C02-GD-11, ABTP-C02-GD-12, ABTP-C02-GD-13, ABTP-C02-GD-14, ABTP-C02-GD-15, ABTP-C02-GD-16, ABTP-C02-GD-17, ABTP-C02-GD-18, ABTP-C02-GD-19, ABTP-C02-GD-20, ABTP-C02-GD-21, ABTP-C02-GD-22, ABTP-C02-GD-23_
  - _After: ABTP-C02-T1, ABTP-C02-T2, ABTP-C02-T3, ABTP-C02-T4_
- [ ] 6. ABTP-C02-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-010, ABTP-REQ-F-011, ABTP-REQ-F-012, ABTP-REQ-F-013, ABTP-REQ-F-014, ABTP-REQ-F-015, ABTP-REQ-F-016, ABTP-REQ-F-017, ABTP-REQ-F-018, ABTP-REQ-F-019, ABTP-REQ-F-020, ABTP-REQ-F-021, ABTP-REQ-F-022, ABTP-REQ-F-023, ABTP-REQ-F-024_
  - _After: ABTP-C02-T1, ABTP-C02-T2, ABTP-C02-T3, ABTP-C02-T4_
