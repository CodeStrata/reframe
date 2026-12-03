# Implementation plan: Confirm and apply an online update or delete (TTRDM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 50 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] 1. TTRDM-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): TRANSACTION_TYPE (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSDB2RPY, CSDB2RWY, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-043, TTRDM-REQ-F-044, TTRDM-REQ-F-045, TTRDM-REQ-F-046, TTRDM-REQ-F-047, TTRDM-REQ-F-048, TTRDM-REQ-F-049, TTRDM-REQ-F-050, TTRDM-REQ-F-051_
- [ ] 2. TTRDM-C05-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-043, TTRDM-REQ-F-044, TTRDM-REQ-F-049, TTRDM-REQ-F-050_
  - _Rules: TTRDM-BR-053, TTRDM-BR-054, TTRDM-BR-055, TTRDM-BR-059_
  - _After: TTRDM-C05-T1_
- [ ] 3. TTRDM-C05-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-046, TTRDM-REQ-F-047, TTRDM-REQ-F-048, TTRDM-REQ-F-051, TTRDM-REQ-F-045_
  - _Rules: TTRDM-BR-056, TTRDM-BR-057, TTRDM-BR-058, TTRDM-BR-060_
  - _After: TTRDM-C05-T1_
- [ ] 4. TTRDM-C05-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TTRDM-REQ-F-043, TTRDM-REQ-F-044, TTRDM-REQ-F-045, TTRDM-REQ-F-046, TTRDM-REQ-F-047, TTRDM-REQ-F-048, TTRDM-REQ-F-049, TTRDM-REQ-F-050, TTRDM-REQ-F-051_
  - _Rules: TTRDM-BR-053, TTRDM-BR-054, TTRDM-BR-055, TTRDM-BR-056, TTRDM-BR-057, TTRDM-BR-058, TTRDM-BR-059, TTRDM-BR-060_
  - _After: TTRDM-C05-T1, TTRDM-C05-T2, TTRDM-C05-T3_
- [ ] 5. TTRDM-C05-T5 [ui-modernization] Build the screen Transaction types (S-TRANTYPE-LIST)
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-LIST.
  - button "Apply filters": On a filter error the message says what to fix; the current page is re-read only when neither filter was rejected.
  - button "Save"
  - dialog "Delete transaction type?"
  - button "Delete"
  - message "Result": Update: 'Record not found. Deleted by others ?' - reload the list; 'Deadlock. Someone else updating ?' - try again; 'Update failed with' the database code. Delete: 'Please delete associated child records first:' with the database detail - remove the type's categories first; 'Delete failed with message:' with the database detail. The edit or delete stays open so it can be retried.
  - _Requirements: TTRDM-REQ-F-043, TTRDM-REQ-F-044, TTRDM-REQ-F-045, TTRDM-REQ-F-046, TTRDM-REQ-F-047, TTRDM-REQ-F-048, TTRDM-REQ-F-049, TTRDM-REQ-F-050, TTRDM-REQ-F-051_
  - _Rules: TTRDM-BR-053, TTRDM-BR-054, TTRDM-BR-055, TTRDM-BR-056, TTRDM-BR-057, TTRDM-BR-058, TTRDM-BR-059, TTRDM-BR-060_
  - _After: TTRDM-C05-T2, TTRDM-C05-T3, TTRDM-C05-T4_
- [ ] 6. TTRDM-C05-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C05.json: 15 cases, 7 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-043, TTRDM-REQ-F-044, TTRDM-REQ-F-045, TTRDM-REQ-F-046, TTRDM-REQ-F-047, TTRDM-REQ-F-048, TTRDM-REQ-F-049, TTRDM-REQ-F-050, TTRDM-REQ-F-051_
  - _Criteria: TTRDM-C05-AC-01, TTRDM-C05-AC-02, TTRDM-C05-AC-03, TTRDM-C05-AC-04, TTRDM-C05-AC-05, TTRDM-C05-AC-06, TTRDM-C05-AC-07, TTRDM-C05-AC-08, TTRDM-C05-AC-09_
  - _Golden cases: TTRDM-C05-GD-01, TTRDM-C05-GD-02, TTRDM-C05-GD-03, TTRDM-C05-GD-04, TTRDM-C05-GD-05, TTRDM-C05-GD-06, TTRDM-C05-GD-07, TTRDM-C05-GD-08, TTRDM-C05-GD-09, TTRDM-C05-GD-10, TTRDM-C05-GD-11, TTRDM-C05-GD-12, TTRDM-C05-GD-13, TTRDM-C05-GD-14, TTRDM-C05-GD-15_
  - _After: TTRDM-C05-T1, TTRDM-C05-T2, TTRDM-C05-T3, TTRDM-C05-T4, TTRDM-C05-T5_
