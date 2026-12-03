# Implementation plan: Post daily transactions (ABTP-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 78 of 144, money, security and audit. Money, security or audit, so last: it touches audit, card data, money, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. ABTP-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA01Y, CVTRA05Y, CVTRA06Y (see data-contracts.md).
  - _Requirements: ABTP-REQ-F-032, ABTP-REQ-F-033, ABTP-REQ-F-034, ABTP-REQ-F-035, ABTP-REQ-F-036, ABTP-REQ-F-037, ABTP-REQ-F-038, ABTP-REQ-F-039, ABTP-REQ-F-040, ABTP-REQ-F-041, ABTP-REQ-F-042, ABTP-REQ-F-043, ABTP-REQ-F-044, ABTP-REQ-F-045, ABTP-REQ-F-046, ABTP-REQ-F-047, ABTP-REQ-F-048, ABTP-REQ-F-049_
- [ ] 2. ABTP-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-033, ABTP-REQ-F-034, ABTP-REQ-F-036, ABTP-REQ-F-037, ABTP-REQ-F-040, ABTP-REQ-F-041, ABTP-REQ-F-043, ABTP-REQ-F-045, ABTP-REQ-F-046_
  - _Rules: ABTP-BR-041, ABTP-BR-042, ABTP-BR-043, ABTP-BR-045, ABTP-BR-046, ABTP-BR-049, ABTP-BR-050, ABTP-BR-052, ABTP-BR-054, ABTP-BR-055_
  - _After: ABTP-C04-T1_
- [ ] 3. ABTP-C04-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-038, ABTP-REQ-F-039, ABTP-REQ-F-042, ABTP-REQ-F-047, ABTP-REQ-F-049, ABTP-REQ-F-048_
  - _Rules: ABTP-BR-047, ABTP-BR-048, ABTP-BR-051, ABTP-BR-056, ABTP-BR-057, ABTP-BR-058_
  - _After: ABTP-C04-T1_
- [ ] 4. ABTP-C04-T4 [api] Build the scheduled job
  - ABTP-BR-040: A nightly scheduled job that goes through the day's transaction feed in order, adds one to a processed counter for each transaction, validates it, and finishes at the end of the feed.
  - ABTP-BR-042: Posting is one unit of work in a fixed order: category balance, then account, then posted transaction. The new application should make the three updates succeed or fail together.
  - ABTP-BR-044: A keyed lookup of the category balance by account id (from the card cross-reference), transaction type and transaction category, creating the balance when it does not exist.
  - ABTP-BR-053: Take the processing timestamp from the system clock and format it as YYYY-MM-DD-HH.MM.SS followed by the hundredths of a second and '0000'. Store it as a timestamp, and use this text form only where a consumer needs it.
  - _Requirements: ABTP-REQ-F-032, ABTP-REQ-F-035, ABTP-REQ-F-044_
  - _Rules: ABTP-BR-040, ABTP-BR-044, ABTP-BR-053_
  - _After: ABTP-C04-T1, ABTP-C04-T2, ABTP-C04-T3_
- [ ] 5. ABTP-C04-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 26 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C04.json: 24 cases, 13 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-032, ABTP-REQ-F-033, ABTP-REQ-F-034, ABTP-REQ-F-035, ABTP-REQ-F-036, ABTP-REQ-F-037, ABTP-REQ-F-038, ABTP-REQ-F-039, ABTP-REQ-F-040, ABTP-REQ-F-041, ABTP-REQ-F-042, ABTP-REQ-F-043, ABTP-REQ-F-044, ABTP-REQ-F-045, ABTP-REQ-F-046, ABTP-REQ-F-047, ABTP-REQ-F-048, ABTP-REQ-F-049_
  - _Criteria: ABTP-C04-AC-01, ABTP-C04-AC-02, ABTP-C04-AC-03, ABTP-C04-AC-04, ABTP-C04-AC-05, ABTP-C04-AC-06, ABTP-C04-AC-07, ABTP-C04-AC-08, ABTP-C04-AC-09, ABTP-C04-AC-10, ABTP-C04-AC-11, ABTP-C04-AC-12, ABTP-C04-AC-13, ABTP-C04-AC-14, ABTP-C04-AC-15, ABTP-C04-AC-16, ABTP-C04-AC-17, ABTP-C04-AC-18, ABTP-C04-AC-19, ABTP-C04-AC-20, ABTP-C04-AC-21, ABTP-C04-AC-22, ABTP-C04-AC-23, ABTP-C04-AC-24, ABTP-C04-AC-25, ABTP-C04-AC-26_
  - _Golden cases: ABTP-C04-GD-01, ABTP-C04-GD-02, ABTP-C04-GD-03, ABTP-C04-GD-04, ABTP-C04-GD-05, ABTP-C04-GD-06, ABTP-C04-GD-07, ABTP-C04-GD-08, ABTP-C04-GD-09, ABTP-C04-GD-10, ABTP-C04-GD-11, ABTP-C04-GD-12, ABTP-C04-GD-13, ABTP-C04-GD-14, ABTP-C04-GD-15, ABTP-C04-GD-16, ABTP-C04-GD-17, ABTP-C04-GD-18, ABTP-C04-GD-19, ABTP-C04-GD-20, ABTP-C04-GD-21, ABTP-C04-GD-22, ABTP-C04-GD-23, ABTP-C04-GD-24_
  - _After: ABTP-C04-T1, ABTP-C04-T2, ABTP-C04-T3, ABTP-C04-T4_
- [ ] 6. ABTP-C04-T6 [compliance] Review the handling of audit, card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-032, ABTP-REQ-F-033, ABTP-REQ-F-034, ABTP-REQ-F-035, ABTP-REQ-F-036, ABTP-REQ-F-037, ABTP-REQ-F-038, ABTP-REQ-F-039, ABTP-REQ-F-040, ABTP-REQ-F-041, ABTP-REQ-F-042, ABTP-REQ-F-043, ABTP-REQ-F-044, ABTP-REQ-F-045, ABTP-REQ-F-046, ABTP-REQ-F-047, ABTP-REQ-F-048, ABTP-REQ-F-049_
  - _After: ABTP-C04-T1, ABTP-C04-T2, ABTP-C04-T3, ABTP-C04-T4_
