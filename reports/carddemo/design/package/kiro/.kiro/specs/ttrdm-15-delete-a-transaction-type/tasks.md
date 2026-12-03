# Implementation plan: Delete a transaction type (TTRDM-C15)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 56 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.

- [ ] 1. TTRDM-C15-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-119, TTRDM-REQ-F-120, TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123_
- [ ] 2. TTRDM-C15-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-119, TTRDM-REQ-F-120, TTRDM-REQ-F-121_
  - _Rules: TTRDM-BR-147, TTRDM-BR-148, TTRDM-BR-149_
  - _After: TTRDM-C15-T1_
- [ ] 3. TTRDM-C15-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-122, TTRDM-REQ-F-123_
  - _Rules: TTRDM-BR-150, TTRDM-BR-151_
  - _After: TTRDM-C15-T1_
- [ ] 4. TTRDM-C15-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TTRDM-REQ-F-119, TTRDM-REQ-F-120, TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123_
  - _Rules: TTRDM-BR-147, TTRDM-BR-148, TTRDM-BR-149, TTRDM-BR-150, TTRDM-BR-151_
  - _After: TTRDM-C15-T1, TTRDM-C15-T2, TTRDM-C15-T3_
- [ ] 5. TTRDM-C15-T5 [ui-modernization] Build the screen Transaction type details (S-TRANTYPE-DETAIL)
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-DETAIL.
  - button "Delete"
  - dialog "Delete transaction type?"
  - button "Delete"
  - message "Result": Save: 'Could not lock record for update' - Changes unsuccessful, try again; 'Error updating: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'; 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'. Delete: 'Please delete associated child records first:SQLCODE' with the detail - remove the type's categories first; 'Delete failed with message:SQLCODE :' with the detail - Changes unsuccessful.
  - _Requirements: TTRDM-REQ-F-119, TTRDM-REQ-F-120, TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123_
  - _Rules: TTRDM-BR-147, TTRDM-BR-148, TTRDM-BR-149, TTRDM-BR-150, TTRDM-BR-151_
  - _After: TTRDM-C15-T2, TTRDM-C15-T3, TTRDM-C15-T4_
- [ ] 6. TTRDM-C15-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C15.json: 6 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-119, TTRDM-REQ-F-120, TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123_
  - _Criteria: TTRDM-C15-AC-01, TTRDM-C15-AC-02, TTRDM-C15-AC-03, TTRDM-C15-AC-04, TTRDM-C15-AC-05_
  - _Golden cases: TTRDM-C15-GD-01, TTRDM-C15-GD-02, TTRDM-C15-GD-03, TTRDM-C15-GD-04, TTRDM-C15-GD-05, TTRDM-C15-GD-06_
  - _After: TTRDM-C15-T1, TTRDM-C15-T2, TTRDM-C15-T3, TTRDM-C15-T4, TTRDM-C15-T5_
