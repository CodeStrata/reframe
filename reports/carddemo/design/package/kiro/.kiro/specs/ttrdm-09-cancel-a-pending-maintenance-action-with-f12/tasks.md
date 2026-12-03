# Implementation plan: Cancel a pending maintenance action with F12 (TTRDM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 53 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.

- [ ] 1. TTRDM-C09-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-081, TTRDM-REQ-F-082, TTRDM-REQ-F-083, TTRDM-REQ-F-084, TTRDM-REQ-N-004_
- [ ] 2. TTRDM-C09-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: TTRDM-BR-107.
  - _Requirements: TTRDM-REQ-F-082, TTRDM-REQ-F-083, TTRDM-REQ-F-084, TTRDM-REQ-N-004_
  - _Rules: TTRDM-BR-102, TTRDM-BR-103, TTRDM-BR-104, TTRDM-BR-105, TTRDM-BR-106, TTRDM-BR-107_
  - _After: TTRDM-C09-T1_
- [ ] 3. TTRDM-C09-T3 [api] Build the services behind the screens
  - TTRDM-BR-101: Give F12 in states 'N', '9' and 'S' its own route that skips input mapping and validation and goes straight to the cancel outcome.
  - _Requirements: TTRDM-REQ-F-081_
  - _Rules: TTRDM-BR-101_
  - _After: TTRDM-C09-T1, TTRDM-C09-T2_
- [ ] 4. TTRDM-C09-T4 [ui-modernization] Build the screen Transaction type details (S-TRANTYPE-DETAIL)
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-DETAIL.
  - button "Cancel"
  - button "Keep"
  - _Requirements: TTRDM-REQ-F-081, TTRDM-REQ-F-082, TTRDM-REQ-F-083, TTRDM-REQ-F-084, TTRDM-REQ-N-004_
  - _Rules: TTRDM-BR-101, TTRDM-BR-102, TTRDM-BR-103, TTRDM-BR-104, TTRDM-BR-105, TTRDM-BR-106, TTRDM-BR-107_
  - _After: TTRDM-C09-T2, TTRDM-C09-T3_
- [ ] 5. TTRDM-C09-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C09.json: 6 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-081, TTRDM-REQ-F-082, TTRDM-REQ-F-083, TTRDM-REQ-F-084, TTRDM-REQ-N-004_
  - _Criteria: TTRDM-C09-AC-01, TTRDM-C09-AC-02, TTRDM-C09-AC-03, TTRDM-C09-AC-04, TTRDM-C09-AC-05_
  - _Golden cases: TTRDM-C09-GD-01, TTRDM-C09-GD-02, TTRDM-C09-GD-03, TTRDM-C09-GD-04, TTRDM-C09-GD-05, TTRDM-C09-GD-06_
  - _After: TTRDM-C09-T1, TTRDM-C09-T2, TTRDM-C09-T3, TTRDM-C09-T4_
