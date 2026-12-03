# Tasks: Navigate the maintenance screen with function keys (TTRDM-C16)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 11 of 144, read-only. Read-only, so first: it touches nothing on the list; low risk. Follows Confirm and submit the report job: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] TTRDM-C16-T1 [data] Model the data the capability reads and writes. Requirements: TTRDM-REQ-F-124, TTRDM-REQ-F-125, TTRDM-REQ-F-126, TTRDM-REQ-F-127, TTRDM-REQ-F-128, TTRDM-REQ-F-129, TTRDM-REQ-F-130.
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
- [ ] TTRDM-C16-T2 [business-rules] Implement the business rules. Requirements: TTRDM-REQ-F-125, TTRDM-REQ-F-126, TTRDM-REQ-F-129, TTRDM-REQ-F-130. Rules: TTRDM-BR-153, TTRDM-BR-154, TTRDM-BR-157, TTRDM-BR-158. After: TTRDM-C16-T1.
  - Keep each business rule exactly as specified.
- [ ] TTRDM-C16-T3 [api] Build the services behind the screens. Requirements: TTRDM-REQ-F-125, TTRDM-REQ-F-126, TTRDM-REQ-F-129, TTRDM-REQ-F-130. Rules: TTRDM-BR-153, TTRDM-BR-154, TTRDM-BR-157, TTRDM-BR-158. After: TTRDM-C16-T1, TTRDM-C16-T2.
  - Expose the rules as the service the screens call.
- [ ] TTRDM-C16-T4 [ui-modernization] Build the screen Transaction type details (S-TRANTYPE-DETAIL). Requirements: TTRDM-REQ-F-125, TTRDM-REQ-F-126, TTRDM-REQ-F-127, TTRDM-REQ-F-128, TTRDM-REQ-F-129, TTRDM-REQ-F-130, TTRDM-REQ-F-124. Rules: TTRDM-BR-152, TTRDM-BR-153, TTRDM-BR-154, TTRDM-BR-155, TTRDM-BR-156, TTRDM-BR-157, TTRDM-BR-158. After: TTRDM-C16-T2, TTRDM-C16-T3.
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-DETAIL.
  - button "Save": Offered only when there is a change to save, so 'Invalid key pressed' cannot arise.
  - button "Cancel"
  - message "Result": Save: 'Could not lock record for update' - Changes unsuccessful, try again; 'Error updating: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'; 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'. Delete: 'Please delete associated child records first:SQLCODE' with the detail - remove the type's categories first; 'Delete failed with message:SQLCODE :' with the detail - Changes unsuccessful.
- [ ] TTRDM-C16-T5 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL). Requirements: TTRDM-REQ-F-124. Rules: TTRDM-BR-152. After: TTRDM-C16-T2, TTRDM-C16-T3.
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Admin menu"
- [ ] TTRDM-C16-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: TTRDM-REQ-F-124, TTRDM-REQ-F-125, TTRDM-REQ-F-126, TTRDM-REQ-F-127, TTRDM-REQ-F-128, TTRDM-REQ-F-129, TTRDM-REQ-F-130. Criteria: TTRDM-C16-AC-01, TTRDM-C16-AC-02, TTRDM-C16-AC-03, TTRDM-C16-AC-04, TTRDM-C16-AC-05, TTRDM-C16-AC-06, TTRDM-C16-AC-07. Golden cases: TTRDM-C16-GD-01, TTRDM-C16-GD-02, TTRDM-C16-GD-03, TTRDM-C16-GD-04, TTRDM-C16-GD-05, TTRDM-C16-GD-06, TTRDM-C16-GD-07, TTRDM-C16-GD-08, TTRDM-C16-GD-09, TTRDM-C16-GD-10, TTRDM-C16-GD-11, TTRDM-C16-GD-12, TTRDM-C16-GD-13, TTRDM-C16-GD-14, TTRDM-C16-GD-15, TTRDM-C16-GD-16, TTRDM-C16-GD-17. After: TTRDM-C16-T1, TTRDM-C16-T2, TTRDM-C16-T3, TTRDM-C16-T4, TTRDM-C16-T5.
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C16.json: 17 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
