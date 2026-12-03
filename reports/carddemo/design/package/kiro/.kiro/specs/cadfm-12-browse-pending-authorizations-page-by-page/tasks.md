# Implementation plan: Browse pending authorizations page by page (CADFM-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 106 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. CADFM-C12-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CVACT02Y.
  - _Requirements: CADFM-REQ-F-088, CADFM-REQ-F-089, CADFM-REQ-F-090, CADFM-REQ-F-091, CADFM-REQ-F-092, CADFM-REQ-F-093, CADFM-REQ-F-094, CADFM-REQ-F-095, CADFM-REQ-F-096, CADFM-REQ-F-097_
- [ ] 2. CADFM-C12-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CADFM-REQ-F-088, CADFM-REQ-F-089, CADFM-REQ-F-091_
  - _Rules: CADFM-BR-088, CADFM-BR-089, CADFM-BR-091, CADFM-BR-092_
  - _After: CADFM-C12-T1_
- [ ] 3. CADFM-C12-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CADFM-REQ-F-090_
  - _Rules: CADFM-BR-090_
  - _After: CADFM-C12-T1_
- [ ] 4. CADFM-C12-T4 [api] Build the services behind the screens
  - CADFM-BR-094: Keyset pagination backward: keep the first authorization key of each page shown so paging back re-queries from that key, newest first, for up to five rows.
  - CADFM-BR-097: Keyset pagination forward: query the five authorizations after the last key shown (plus one to know whether a further page exists); with no last key, start from the beginning.
  - _Requirements: CADFM-REQ-F-095_
  - _Rules: CADFM-BR-097_
  - _After: CADFM-C12-T1, CADFM-C12-T2, CADFM-C12-T3_
- [ ] 5. CADFM-C12-T5 [ui-modernization] Build the screen Pending authorizations (S-AUTH-LIST)
  - To the prototype: ui-reference/index.html#/S-AUTH-LIST.
  - table "Pending authorizations"
  - button "Previous page": On the first page the button is disabled and announces 'You are already at the top of the page...'
  - button "Next page": On the last page the button is disabled and announces 'You are already at the bottom of the page...'
  - _Requirements: CADFM-REQ-F-088, CADFM-REQ-F-089, CADFM-REQ-F-090, CADFM-REQ-F-091, CADFM-REQ-F-092, CADFM-REQ-F-093, CADFM-REQ-F-094, CADFM-REQ-F-095, CADFM-REQ-F-096, CADFM-REQ-F-097_
  - _Rules: CADFM-BR-088, CADFM-BR-089, CADFM-BR-090, CADFM-BR-091, CADFM-BR-092, CADFM-BR-093, CADFM-BR-094, CADFM-BR-095, CADFM-BR-096, CADFM-BR-097, CADFM-BR-098, CADFM-BR-099_
  - _After: CADFM-C12-T2, CADFM-C12-T3, CADFM-C12-T4_
- [ ] 6. CADFM-C12-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C12.json: 10 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CADFM-REQ-F-088, CADFM-REQ-F-089, CADFM-REQ-F-090, CADFM-REQ-F-091, CADFM-REQ-F-092, CADFM-REQ-F-093, CADFM-REQ-F-094, CADFM-REQ-F-095, CADFM-REQ-F-096, CADFM-REQ-F-097_
  - _Criteria: CADFM-C12-AC-01, CADFM-C12-AC-02, CADFM-C12-AC-03, CADFM-C12-AC-04, CADFM-C12-AC-05, CADFM-C12-AC-06, CADFM-C12-AC-07, CADFM-C12-AC-08, CADFM-C12-AC-09, CADFM-C12-AC-10_
  - _Golden cases: CADFM-C12-GD-01, CADFM-C12-GD-02, CADFM-C12-GD-03, CADFM-C12-GD-04, CADFM-C12-GD-05, CADFM-C12-GD-06, CADFM-C12-GD-07, CADFM-C12-GD-08, CADFM-C12-GD-09, CADFM-C12-GD-10_
  - _After: CADFM-C12-T1, CADFM-C12-T2, CADFM-C12-T3, CADFM-C12-T4, CADFM-C12-T5_
- [ ] 7. CADFM-C12-T7 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CADFM-REQ-F-088, CADFM-REQ-F-089, CADFM-REQ-F-090, CADFM-REQ-F-091, CADFM-REQ-F-092, CADFM-REQ-F-093, CADFM-REQ-F-094, CADFM-REQ-F-095, CADFM-REQ-F-096, CADFM-REQ-F-097_
  - _After: CADFM-C12-T1, CADFM-C12-T2, CADFM-C12-T3, CADFM-C12-T4, CADFM-C12-T5_
