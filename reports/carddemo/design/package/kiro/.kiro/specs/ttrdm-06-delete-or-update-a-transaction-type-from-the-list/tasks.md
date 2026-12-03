# Implementation plan: Delete or update a transaction type from the list with F10 confirmation (TTRDM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 51 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] 1. TTRDM-C06-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): TRANSACTION_TYPE (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSDB2RPY, CSDB2RWY, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-052, TTRDM-REQ-F-053, TTRDM-REQ-F-054, TTRDM-REQ-F-055, TTRDM-REQ-F-056, TTRDM-REQ-F-057, TTRDM-REQ-F-058, TTRDM-REQ-F-059, TTRDM-REQ-F-060, TTRDM-REQ-F-061, TTRDM-REQ-F-062_
- [ ] 2. TTRDM-C06-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-052, TTRDM-REQ-F-053, TTRDM-REQ-F-054, TTRDM-REQ-F-055, TTRDM-REQ-F-057, TTRDM-REQ-F-059_
  - _Rules: TTRDM-BR-061, TTRDM-BR-062, TTRDM-BR-063, TTRDM-BR-064, TTRDM-BR-065, TTRDM-BR-067, TTRDM-BR-069_
  - _After: TTRDM-C06-T1_
- [ ] 3. TTRDM-C06-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-056, TTRDM-REQ-F-061, TTRDM-REQ-F-062_
  - _Rules: TTRDM-BR-066, TTRDM-BR-071, TTRDM-BR-072_
  - _After: TTRDM-C06-T1_
- [ ] 4. TTRDM-C06-T4 [api] Build the services behind the screens
  - TTRDM-BR-068: Keep the selected row's position (the topmost marked row) in the operator's list session state and compare it with the previous request's selection; a difference clears any pending delete or update confirmation.
  - _Requirements: TTRDM-REQ-F-058_
  - _Rules: TTRDM-BR-068_
  - _After: TTRDM-C06-T1, TTRDM-C06-T2, TTRDM-C06-T3_
- [ ] 5. TTRDM-C06-T5 [ui-modernization] Build the screen Transaction types (S-TRANTYPE-LIST)
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-LIST.
  - button "Edit": Row actions replace typed U/D codes, so an invalid code ('Action code selected is invalid') or several actions ('Please select only 1 action') cannot be entered; starting an action on another row cancels the pending one.
  - text "New description": Required: 'Transaction Desc must be supplied.'; letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.'; must differ from the stored description ignoring case and surrounding spaces: 'No change detected with respect to database values.' Shown under the field; first failing check only.
  - button "Save"
  - button "Delete"
  - dialog "Delete transaction type?"
  - button "Delete"
  - message "Result": Update: 'Record not found. Deleted by others ?' - reload the list; 'Deadlock. Someone else updating ?' - try again; 'Update failed with' the database code. Delete: 'Please delete associated child records first:' with the database detail - remove the type's categories first; 'Delete failed with message:' with the database detail. The edit or delete stays open so it can be retried.
  - _Requirements: TTRDM-REQ-F-052, TTRDM-REQ-F-053, TTRDM-REQ-F-054, TTRDM-REQ-F-055, TTRDM-REQ-F-056, TTRDM-REQ-F-057, TTRDM-REQ-F-058, TTRDM-REQ-F-059, TTRDM-REQ-F-060, TTRDM-REQ-F-061, TTRDM-REQ-F-062_
  - _Rules: TTRDM-BR-061, TTRDM-BR-062, TTRDM-BR-063, TTRDM-BR-064, TTRDM-BR-065, TTRDM-BR-066, TTRDM-BR-067, TTRDM-BR-068, TTRDM-BR-069, TTRDM-BR-070, TTRDM-BR-071, TTRDM-BR-072_
  - _After: TTRDM-C06-T2, TTRDM-C06-T3, TTRDM-C06-T4_
- [ ] 6. TTRDM-C06-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C06.json: 15 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-052, TTRDM-REQ-F-053, TTRDM-REQ-F-054, TTRDM-REQ-F-055, TTRDM-REQ-F-056, TTRDM-REQ-F-057, TTRDM-REQ-F-058, TTRDM-REQ-F-059, TTRDM-REQ-F-060, TTRDM-REQ-F-061, TTRDM-REQ-F-062_
  - _Criteria: TTRDM-C06-AC-01, TTRDM-C06-AC-02, TTRDM-C06-AC-03, TTRDM-C06-AC-04, TTRDM-C06-AC-05, TTRDM-C06-AC-06, TTRDM-C06-AC-07, TTRDM-C06-AC-08, TTRDM-C06-AC-09, TTRDM-C06-AC-10, TTRDM-C06-AC-11, TTRDM-C06-AC-12, TTRDM-C06-AC-13_
  - _Golden cases: TTRDM-C06-GD-01, TTRDM-C06-GD-02, TTRDM-C06-GD-03, TTRDM-C06-GD-04, TTRDM-C06-GD-05, TTRDM-C06-GD-06, TTRDM-C06-GD-07, TTRDM-C06-GD-08, TTRDM-C06-GD-09, TTRDM-C06-GD-10, TTRDM-C06-GD-11, TTRDM-C06-GD-12, TTRDM-C06-GD-13, TTRDM-C06-GD-14, TTRDM-C06-GD-15_
  - _After: TTRDM-C06-T1, TTRDM-C06-T2, TTRDM-C06-T3, TTRDM-C06-T4, TTRDM-C06-T5_
