# Tasks: Delete a transaction type (TTRDM-C15)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 56 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] TTRDM-C15-T1 [data] Model the data the capability reads and writes. Requirements: TTRDM-REQ-F-119, TTRDM-REQ-F-120, TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123.
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
- [ ] TTRDM-C15-T2 [business-rules] Implement the business rules. Requirements: TTRDM-REQ-F-119, TTRDM-REQ-F-120, TTRDM-REQ-F-121. Rules: TTRDM-BR-147, TTRDM-BR-148, TTRDM-BR-149. After: TTRDM-C15-T1.
  - Keep each business rule exactly as specified.
- [ ] TTRDM-C15-T3 [business-rules] Implement error handling and messages. Requirements: TTRDM-REQ-F-122, TTRDM-REQ-F-123. Rules: TTRDM-BR-150, TTRDM-BR-151. After: TTRDM-C15-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] TTRDM-C15-T4 [api] Build the services behind the screens. Requirements: TTRDM-REQ-F-119, TTRDM-REQ-F-120, TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123. Rules: TTRDM-BR-147, TTRDM-BR-148, TTRDM-BR-149, TTRDM-BR-150, TTRDM-BR-151. After: TTRDM-C15-T1, TTRDM-C15-T2, TTRDM-C15-T3.
  - Expose the rules as the service the screens call.
- [ ] TTRDM-C15-T5 [ui-modernization] Build the screen Transaction type details (S-TRANTYPE-DETAIL). Requirements: TTRDM-REQ-F-119, TTRDM-REQ-F-120, TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123. Rules: TTRDM-BR-147, TTRDM-BR-148, TTRDM-BR-149, TTRDM-BR-150, TTRDM-BR-151. After: TTRDM-C15-T2, TTRDM-C15-T3, TTRDM-C15-T4.
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-DETAIL.
  - button "Delete"
  - dialog "Delete transaction type?"
  - button "Delete"
  - message "Result": Save: 'Could not lock record for update' - Changes unsuccessful, try again; 'Error updating: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'; 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'. Delete: 'Please delete associated child records first:SQLCODE' with the detail - remove the type's categories first; 'Delete failed with message:SQLCODE :' with the detail - Changes unsuccessful.
- [ ] TTRDM-C15-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: TTRDM-REQ-F-119, TTRDM-REQ-F-120, TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123. Criteria: TTRDM-C15-AC-01, TTRDM-C15-AC-02, TTRDM-C15-AC-03, TTRDM-C15-AC-04, TTRDM-C15-AC-05. Golden cases: TTRDM-C15-GD-01, TTRDM-C15-GD-02, TTRDM-C15-GD-03, TTRDM-C15-GD-04, TTRDM-C15-GD-05, TTRDM-C15-GD-06. After: TTRDM-C15-T1, TTRDM-C15-T2, TTRDM-C15-T3, TTRDM-C15-T4, TTRDM-C15-T5.
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C15.json: 6 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
