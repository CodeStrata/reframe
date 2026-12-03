# Implementation plan: Edit and validate a transaction type description (TTRDM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 52 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.

- [ ] 1. TTRDM-C08-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-070, TTRDM-REQ-F-071, TTRDM-REQ-F-072, TTRDM-REQ-F-073, TTRDM-REQ-F-074, TTRDM-REQ-F-075, TTRDM-REQ-F-076, TTRDM-REQ-F-077, TTRDM-REQ-F-078, TTRDM-REQ-F-079, TTRDM-REQ-F-080, TTRDM-REQ-N-003_
- [ ] 2. TTRDM-C08-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: TTRDM-BR-099, TTRDM-BR-100.
  - _Requirements: TTRDM-REQ-F-070, TTRDM-REQ-F-071, TTRDM-REQ-F-072, TTRDM-REQ-F-073, TTRDM-REQ-F-074, TTRDM-REQ-F-075, TTRDM-REQ-F-076, TTRDM-REQ-F-078, TTRDM-REQ-F-079, TTRDM-REQ-N-003_
  - _Rules: TTRDM-BR-083, TTRDM-BR-084, TTRDM-BR-085, TTRDM-BR-086, TTRDM-BR-087, TTRDM-BR-088, TTRDM-BR-089, TTRDM-BR-090, TTRDM-BR-091, TTRDM-BR-092, TTRDM-BR-095, TTRDM-BR-096, TTRDM-BR-099, TTRDM-BR-100_
  - _After: TTRDM-C08-T1_
- [ ] 3. TTRDM-C08-T3 [api] Build the services behind the screens
  - TTRDM-BR-093: The maintenance screen is a state machine; for any permitted key without a dedicated handler (not exit, first entry, F4, F5 or F12) the request handler maps the submitted code and description, validates them, computes the next state and renders the screen.
  - TTRDM-BR-094: Route requests by (key, current state); the default route always runs input mapping and validation before deciding the next step.
  - TTRDM-BR-097: When the state is 'not found' and the same code is resent with any key other than F5, reuse the previously captured entries from session state instead of remapping the screen, and repeat the keyed lookup.
  - _Requirements: TTRDM-REQ-F-077_
  - _Rules: TTRDM-BR-093, TTRDM-BR-094_
  - _After: TTRDM-C08-T1, TTRDM-C08-T2_
- [ ] 4. TTRDM-C08-T4 [ui-modernization] Build the screen Transaction type details (S-TRANTYPE-DETAIL)
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-DETAIL.
  - text "Transaction type code": Required: 'Tran Type code must be supplied.'; digits only: 'Tran Type code must be numeric.'; not zero: 'Tran Type code must not be zero.' Shown under the field with the field marked in error; only the first failing check is shown.
  - button "Find"
  - text "Description": Required: 'Transaction Desc must be supplied.'; letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.'; must differ from the stored value ignoring case and surrounding spaces, else 'No change detected with respect to database values.'. Shown under the field; nothing is saved until fixed.
  - button "Save": Offered only when there is a change to save, so 'Invalid key pressed' cannot arise.
  - button "Cancel"
  - _Requirements: TTRDM-REQ-F-070, TTRDM-REQ-F-071, TTRDM-REQ-F-072, TTRDM-REQ-F-073, TTRDM-REQ-F-074, TTRDM-REQ-F-075, TTRDM-REQ-F-076, TTRDM-REQ-F-077, TTRDM-REQ-F-078, TTRDM-REQ-F-079, TTRDM-REQ-F-080, TTRDM-REQ-N-003_
  - _Rules: TTRDM-BR-083, TTRDM-BR-084, TTRDM-BR-085, TTRDM-BR-086, TTRDM-BR-087, TTRDM-BR-088, TTRDM-BR-089, TTRDM-BR-090, TTRDM-BR-091, TTRDM-BR-092, TTRDM-BR-093, TTRDM-BR-094, TTRDM-BR-095, TTRDM-BR-096, TTRDM-BR-097, TTRDM-BR-098, TTRDM-BR-099, TTRDM-BR-100_
  - _After: TTRDM-C08-T2, TTRDM-C08-T3_
- [ ] 5. TTRDM-C08-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 21 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C08.json: 18 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-070, TTRDM-REQ-F-071, TTRDM-REQ-F-072, TTRDM-REQ-F-073, TTRDM-REQ-F-074, TTRDM-REQ-F-075, TTRDM-REQ-F-076, TTRDM-REQ-F-077, TTRDM-REQ-F-078, TTRDM-REQ-F-079, TTRDM-REQ-F-080, TTRDM-REQ-N-003_
  - _Criteria: TTRDM-C08-AC-01, TTRDM-C08-AC-02, TTRDM-C08-AC-03, TTRDM-C08-AC-04, TTRDM-C08-AC-05, TTRDM-C08-AC-06, TTRDM-C08-AC-07, TTRDM-C08-AC-08, TTRDM-C08-AC-09, TTRDM-C08-AC-10, TTRDM-C08-AC-11, TTRDM-C08-AC-12, TTRDM-C08-AC-13, TTRDM-C08-AC-14, TTRDM-C08-AC-15, TTRDM-C08-AC-16, TTRDM-C08-AC-17, TTRDM-C08-AC-18, TTRDM-C08-AC-19, TTRDM-C08-AC-20, TTRDM-C08-AC-21_
  - _Golden cases: TTRDM-C08-GD-01, TTRDM-C08-GD-02, TTRDM-C08-GD-03, TTRDM-C08-GD-04, TTRDM-C08-GD-05, TTRDM-C08-GD-06, TTRDM-C08-GD-07, TTRDM-C08-GD-08, TTRDM-C08-GD-09, TTRDM-C08-GD-10, TTRDM-C08-GD-11, TTRDM-C08-GD-12, TTRDM-C08-GD-13, TTRDM-C08-GD-14, TTRDM-C08-GD-15, TTRDM-C08-GD-16, TTRDM-C08-GD-17, TTRDM-C08-GD-18_
  - _After: TTRDM-C08-T1, TTRDM-C08-T2, TTRDM-C08-T3, TTRDM-C08-T4_
