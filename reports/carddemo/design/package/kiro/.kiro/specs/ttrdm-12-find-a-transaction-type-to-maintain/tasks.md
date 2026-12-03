# Implementation plan: Find a transaction type to maintain (TTRDM-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 10 of 144, read-only. Read-only, so first: it touches nothing on the list; low risk. Follows Confirm and submit the report job: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.

- [ ] 1. TTRDM-C12-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-095, TTRDM-REQ-F-096, TTRDM-REQ-F-097, TTRDM-REQ-F-098, TTRDM-REQ-F-099, TTRDM-REQ-F-100, TTRDM-REQ-F-101, TTRDM-REQ-F-102, TTRDM-REQ-F-103, TTRDM-REQ-F-104, TTRDM-REQ-F-105, TTRDM-REQ-F-106_
- [ ] 2. TTRDM-C12-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-098, TTRDM-REQ-F-099, TTRDM-REQ-F-100, TTRDM-REQ-F-101, TTRDM-REQ-F-103, TTRDM-REQ-F-105_
  - _Rules: TTRDM-BR-124, TTRDM-BR-125, TTRDM-BR-126, TTRDM-BR-127, TTRDM-BR-129, TTRDM-BR-131_
  - _After: TTRDM-C12-T1_
- [ ] 3. TTRDM-C12-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-106, TTRDM-REQ-F-095, TTRDM-REQ-F-096, TTRDM-REQ-F-102_
  - _Rules: TTRDM-BR-121, TTRDM-BR-122, TTRDM-BR-128, TTRDM-BR-132_
  - _After: TTRDM-C12-T1_
- [ ] 4. TTRDM-C12-T4 [api] Build the services behind the screens
  - TTRDM-BR-123: Input normalisation for the code field: trim the entry and map '*' or blank to 'not supplied' before validation (same helper as the list's description field).
  - TTRDM-BR-130: Hold the fetched code and description in the editing session as the original values (blank when not found); later change detection and the delete use these originals rather than the screen values, and can serve as an optimistic-concurrency check.
  - _Requirements: TTRDM-REQ-F-097, TTRDM-REQ-F-104_
  - _Rules: TTRDM-BR-123, TTRDM-BR-130_
  - _After: TTRDM-C12-T1, TTRDM-C12-T2, TTRDM-C12-T3_
- [ ] 5. TTRDM-C12-T5 [ui-modernization] Build the screen Transaction type details (S-TRANTYPE-DETAIL)
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-DETAIL.
  - form "Find a transaction type"
  - text "Transaction type code": Required: 'Tran Type code must be supplied.'; digits only: 'Tran Type code must be numeric.'; not zero: 'Tran Type code must not be zero.' Shown under the field with the field marked in error; only the first failing check is shown.
  - button "Find"
  - message "Not on file": 'No record found for this key in database' - add it or change the code; if the table cannot be read: 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with the code and text.
  - _Requirements: TTRDM-REQ-F-095, TTRDM-REQ-F-096, TTRDM-REQ-F-097, TTRDM-REQ-F-098, TTRDM-REQ-F-099, TTRDM-REQ-F-100, TTRDM-REQ-F-101, TTRDM-REQ-F-102, TTRDM-REQ-F-103, TTRDM-REQ-F-104, TTRDM-REQ-F-105, TTRDM-REQ-F-106_
  - _Rules: TTRDM-BR-121, TTRDM-BR-122, TTRDM-BR-123, TTRDM-BR-124, TTRDM-BR-125, TTRDM-BR-126, TTRDM-BR-127, TTRDM-BR-128, TTRDM-BR-129, TTRDM-BR-130, TTRDM-BR-131, TTRDM-BR-132_
  - _After: TTRDM-C12-T2, TTRDM-C12-T3, TTRDM-C12-T4_
- [ ] 6. TTRDM-C12-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Find or add a transaction type"
  - _Requirements: TTRDM-REQ-F-095_
  - _Rules: TTRDM-BR-121_
  - _After: TTRDM-C12-T2, TTRDM-C12-T3, TTRDM-C12-T4_
- [ ] 7. TTRDM-C12-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 16 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C12.json: 9 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-095, TTRDM-REQ-F-096, TTRDM-REQ-F-097, TTRDM-REQ-F-098, TTRDM-REQ-F-099, TTRDM-REQ-F-100, TTRDM-REQ-F-101, TTRDM-REQ-F-102, TTRDM-REQ-F-103, TTRDM-REQ-F-104, TTRDM-REQ-F-105, TTRDM-REQ-F-106_
  - _Criteria: TTRDM-C12-AC-01, TTRDM-C12-AC-02, TTRDM-C12-AC-03, TTRDM-C12-AC-04, TTRDM-C12-AC-05, TTRDM-C12-AC-06, TTRDM-C12-AC-07, TTRDM-C12-AC-08, TTRDM-C12-AC-09, TTRDM-C12-AC-10, TTRDM-C12-AC-11, TTRDM-C12-AC-12, TTRDM-C12-AC-13, TTRDM-C12-AC-14, TTRDM-C12-AC-15, TTRDM-C12-AC-16_
  - _Golden cases: TTRDM-C12-GD-01, TTRDM-C12-GD-02, TTRDM-C12-GD-03, TTRDM-C12-GD-04, TTRDM-C12-GD-05, TTRDM-C12-GD-06, TTRDM-C12-GD-07, TTRDM-C12-GD-08, TTRDM-C12-GD-09_
  - _After: TTRDM-C12-T1, TTRDM-C12-T2, TTRDM-C12-T3, TTRDM-C12-T4, TTRDM-C12-T5, TTRDM-C12-T6_
