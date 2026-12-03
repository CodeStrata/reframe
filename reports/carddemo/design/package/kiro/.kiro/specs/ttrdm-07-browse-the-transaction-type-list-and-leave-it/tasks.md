# Implementation plan: Browse the transaction type list and leave it (TTRDM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 8 of 144, read-only. Read-only, so first: it touches reporting only; low risk. Follows Confirm and submit the report job: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.

- [ ] 1. TTRDM-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): TRANSACTION_TYPE (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSDB2RPY, CSDB2RWY, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-063, TTRDM-REQ-F-064, TTRDM-REQ-F-065, TTRDM-REQ-F-066, TTRDM-REQ-F-067, TTRDM-REQ-N-002, TTRDM-REQ-F-068, TTRDM-REQ-F-069_
- [ ] 2. TTRDM-C07-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-065, TTRDM-REQ-F-066, TTRDM-REQ-F-067, TTRDM-REQ-N-002_
  - _Rules: TTRDM-BR-077, TTRDM-BR-078, TTRDM-BR-079, TTRDM-BR-080_
  - _After: TTRDM-C07-T1_
- [ ] 3. TTRDM-C07-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TTRDM-REQ-F-065, TTRDM-REQ-F-066, TTRDM-REQ-F-067, TTRDM-REQ-N-002_
  - _Rules: TTRDM-BR-077, TTRDM-BR-078, TTRDM-BR-079, TTRDM-BR-080_
  - _After: TTRDM-C07-T1, TTRDM-C07-T2_
- [ ] 4. TTRDM-C07-T4 [ui-modernization] Build the screen Transaction types (S-TRANTYPE-LIST)
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-LIST.
  - message "No matching transaction types": When the filters match nothing: 'No Records found for these filter conditions' (filter fields marked, focus on the first) - change or clear the filters; when nothing matches on the first page: 'No records found for this search condition.'; when the count cannot be read: 'Error reading TRANSACTION_TYPE table' with the database code.
  - button "Add transaction type"
  - table "Transaction types"
  - message "Result": Update: 'Record not found. Deleted by others ?' - reload the list; 'Deadlock. Someone else updating ?' - try again; 'Update failed with' the database code. Delete: 'Please delete associated child records first:' with the database detail - remove the type's categories first; 'Delete failed with message:' with the database detail. The edit or delete stays open so it can be retried.
  - _Requirements: TTRDM-REQ-F-063, TTRDM-REQ-F-064, TTRDM-REQ-F-065, TTRDM-REQ-F-066, TTRDM-REQ-F-067, TTRDM-REQ-N-002, TTRDM-REQ-F-069, TTRDM-REQ-F-068_
  - _Rules: TTRDM-BR-073, TTRDM-BR-074, TTRDM-BR-075, TTRDM-BR-076, TTRDM-BR-077, TTRDM-BR-078, TTRDM-BR-079, TTRDM-BR-080, TTRDM-BR-081, TTRDM-BR-082_
  - _After: TTRDM-C07-T2, TTRDM-C07-T3_
- [ ] 5. TTRDM-C07-T5 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Admin menu"
  - _Requirements: TTRDM-REQ-F-068_
  - _Rules: TTRDM-BR-081_
  - _After: TTRDM-C07-T2, TTRDM-C07-T3_
- [ ] 6. TTRDM-C07-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C07.json: 11 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-063, TTRDM-REQ-F-064, TTRDM-REQ-F-065, TTRDM-REQ-F-066, TTRDM-REQ-F-067, TTRDM-REQ-N-002, TTRDM-REQ-F-068, TTRDM-REQ-F-069_
  - _Criteria: TTRDM-C07-AC-01, TTRDM-C07-AC-02, TTRDM-C07-AC-03, TTRDM-C07-AC-04, TTRDM-C07-AC-05_
  - _Golden cases: TTRDM-C07-GD-01, TTRDM-C07-GD-02, TTRDM-C07-GD-03, TTRDM-C07-GD-04, TTRDM-C07-GD-05, TTRDM-C07-GD-06, TTRDM-C07-GD-07, TTRDM-C07-GD-08, TTRDM-C07-GD-09, TTRDM-C07-GD-10, TTRDM-C07-GD-11_
  - _After: TTRDM-C07-T1, TTRDM-C07-T2, TTRDM-C07-T3, TTRDM-C07-T4, TTRDM-C07-T5_
