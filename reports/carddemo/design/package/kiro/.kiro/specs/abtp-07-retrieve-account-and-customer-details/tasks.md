# Implementation plan: Retrieve account and customer details (ABTP-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 80 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. ABTP-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-060, ABTP-REQ-F-061, ABTP-REQ-F-062, ABTP-REQ-F-063, ABTP-REQ-F-064, ABTP-REQ-F-065, ABTP-REQ-F-066, ABTP-REQ-F-067, ABTP-REQ-F-068, ABTP-REQ-F-069, ABTP-REQ-F-070, ABTP-REQ-F-071_
- [ ] 2. ABTP-C07-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-060, ABTP-REQ-F-061, ABTP-REQ-F-062, ABTP-REQ-F-067_
  - _Rules: ABTP-BR-074, ABTP-BR-075, ABTP-BR-076, ABTP-BR-081_
  - _After: ABTP-C07-T1_
- [ ] 3. ABTP-C07-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-063, ABTP-REQ-F-064, ABTP-REQ-F-068, ABTP-REQ-F-069, ABTP-REQ-F-070, ABTP-REQ-F-071_
  - _Rules: ABTP-BR-077, ABTP-BR-078, ABTP-BR-082, ABTP-BR-083, ABTP-BR-084, ABTP-BR-085_
  - _After: ABTP-C07-T1_
- [ ] 4. ABTP-C07-T4 [api] Build the services behind the screens
  - ABTP-BR-079: Keep the fetched account and customer as an unchangeable snapshot in the user's session (account id, customer id, names, status, card number and all values), with dates held as real dates. The snapshot is the baseline for showing changes and for the concurrent-change check at save.
  - ABTP-BR-080: A keyed lookup of the account by account id. Record whether it was found, so the screen and later steps know which details are available.
  - _Requirements: ABTP-REQ-F-065, ABTP-REQ-F-066_
  - _Rules: ABTP-BR-079, ABTP-BR-080_
  - _After: ABTP-C07-T1, ABTP-C07-T2, ABTP-C07-T3_
- [ ] 5. ABTP-C07-T5 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - button "Load account"
  - message "Lookup result": The account must exist in the card cross-reference and the account master.
  - _Requirements: ABTP-REQ-F-060, ABTP-REQ-F-061, ABTP-REQ-F-062, ABTP-REQ-F-063, ABTP-REQ-F-064, ABTP-REQ-F-067_
  - _Rules: ABTP-BR-074, ABTP-BR-075, ABTP-BR-076, ABTP-BR-077, ABTP-BR-078, ABTP-BR-081_
  - _After: ABTP-C07-T2, ABTP-C07-T3, ABTP-C07-T4_
- [ ] 6. ABTP-C07-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C07.json: 13 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-060, ABTP-REQ-F-061, ABTP-REQ-F-062, ABTP-REQ-F-063, ABTP-REQ-F-064, ABTP-REQ-F-065, ABTP-REQ-F-066, ABTP-REQ-F-067, ABTP-REQ-F-068, ABTP-REQ-F-069, ABTP-REQ-F-070, ABTP-REQ-F-071_
  - _Criteria: ABTP-C07-AC-01, ABTP-C07-AC-02, ABTP-C07-AC-03, ABTP-C07-AC-04, ABTP-C07-AC-05, ABTP-C07-AC-06, ABTP-C07-AC-07, ABTP-C07-AC-08, ABTP-C07-AC-09, ABTP-C07-AC-10, ABTP-C07-AC-11, ABTP-C07-AC-12, ABTP-C07-AC-13_
  - _Golden cases: ABTP-C07-GD-01, ABTP-C07-GD-02, ABTP-C07-GD-03, ABTP-C07-GD-04, ABTP-C07-GD-05, ABTP-C07-GD-06, ABTP-C07-GD-07, ABTP-C07-GD-08, ABTP-C07-GD-09, ABTP-C07-GD-10, ABTP-C07-GD-11, ABTP-C07-GD-12, ABTP-C07-GD-13_
  - _After: ABTP-C07-T1, ABTP-C07-T2, ABTP-C07-T3, ABTP-C07-T4, ABTP-C07-T5_
- [ ] 7. ABTP-C07-T7 [compliance] Review the handling of card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-060, ABTP-REQ-F-061, ABTP-REQ-F-062, ABTP-REQ-F-063, ABTP-REQ-F-064, ABTP-REQ-F-065, ABTP-REQ-F-066, ABTP-REQ-F-067, ABTP-REQ-F-068, ABTP-REQ-F-069, ABTP-REQ-F-070, ABTP-REQ-F-071_
  - _After: ABTP-C07-T1, ABTP-C07-T2, ABTP-C07-T3, ABTP-C07-T4, ABTP-C07-T5_
