# Tasks: Add a new transaction type (TTRDM-C14)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 55 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] TTRDM-C14-T1 [data] Model the data the capability reads and writes. Requirements: TTRDM-REQ-F-116, TTRDM-REQ-F-117, TTRDM-REQ-F-118.
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
- [ ] TTRDM-C14-T2 [business-rules] Implement the business rules. Requirements: TTRDM-REQ-F-116, TTRDM-REQ-F-117. Rules: TTRDM-BR-143, TTRDM-BR-144, TTRDM-BR-145. After: TTRDM-C14-T1.
  - Keep each business rule exactly as specified.
- [ ] TTRDM-C14-T3 [business-rules] Implement error handling and messages. Requirements: TTRDM-REQ-F-118. Rules: TTRDM-BR-146. After: TTRDM-C14-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] TTRDM-C14-T4 [api] Build the services behind the screens. Requirements: TTRDM-REQ-F-116, TTRDM-REQ-F-117, TTRDM-REQ-F-118. Rules: TTRDM-BR-143, TTRDM-BR-144, TTRDM-BR-145, TTRDM-BR-146. After: TTRDM-C14-T1, TTRDM-C14-T2, TTRDM-C14-T3.
  - Expose the rules as the service the screens call.
- [ ] TTRDM-C14-T5 [ui-modernization] Build the screen Transaction type details (S-TRANTYPE-DETAIL). Requirements: TTRDM-REQ-F-116, TTRDM-REQ-F-117, TTRDM-REQ-F-118. Rules: TTRDM-BR-143, TTRDM-BR-144, TTRDM-BR-145, TTRDM-BR-146. After: TTRDM-C14-T2, TTRDM-C14-T3, TTRDM-C14-T4.
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-DETAIL.
  - button "Add this transaction type"
  - button "Save": Offered only when there is a change to save, so 'Invalid key pressed' cannot arise.
  - message "Result": Save: 'Could not lock record for update' - Changes unsuccessful, try again; 'Error updating: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'; 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'. Delete: 'Please delete associated child records first:SQLCODE' with the detail - remove the type's categories first; 'Delete failed with message:SQLCODE :' with the detail - Changes unsuccessful.
- [ ] TTRDM-C14-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: TTRDM-REQ-F-116, TTRDM-REQ-F-117, TTRDM-REQ-F-118. Criteria: TTRDM-C14-AC-01, TTRDM-C14-AC-02, TTRDM-C14-AC-03, TTRDM-C14-AC-04. Golden cases: TTRDM-C14-GD-01, TTRDM-C14-GD-02. After: TTRDM-C14-T1, TTRDM-C14-T2, TTRDM-C14-T3, TTRDM-C14-T4, TTRDM-C14-T5.
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C14.json: 2 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
