# Implementation plan: Filter the transaction type list (TTRDM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 7 of 144, read-only. Read-only, so first: it touches reporting only; low risk. Follows Confirm and submit the report job: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.

- [ ] 1. TTRDM-C03-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): TRANSACTION_TYPE (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSDB2RPY, CSDB2RWY, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-023, TTRDM-REQ-F-024, TTRDM-REQ-F-025, TTRDM-REQ-F-026, TTRDM-REQ-F-027, TTRDM-REQ-F-028, TTRDM-REQ-F-029, TTRDM-REQ-F-030, TTRDM-REQ-F-031, TTRDM-REQ-F-032_
- [ ] 2. TTRDM-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-023, TTRDM-REQ-F-024, TTRDM-REQ-F-025, TTRDM-REQ-F-026, TTRDM-REQ-F-027, TTRDM-REQ-F-028, TTRDM-REQ-F-029, TTRDM-REQ-F-031, TTRDM-REQ-F-032_
  - _Rules: TTRDM-BR-027, TTRDM-BR-028, TTRDM-BR-029, TTRDM-BR-030, TTRDM-BR-031, TTRDM-BR-032, TTRDM-BR-033, TTRDM-BR-034, TTRDM-BR-035, TTRDM-BR-037, TTRDM-BR-038_
  - _After: TTRDM-C03-T1_
- [ ] 3. TTRDM-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-030_
  - _Rules: TTRDM-BR-036_
  - _After: TTRDM-C03-T1_
- [ ] 4. TTRDM-C03-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TTRDM-REQ-F-023, TTRDM-REQ-F-024, TTRDM-REQ-F-025, TTRDM-REQ-F-026, TTRDM-REQ-F-027, TTRDM-REQ-F-028, TTRDM-REQ-F-029, TTRDM-REQ-F-030, TTRDM-REQ-F-031, TTRDM-REQ-F-032_
  - _Rules: TTRDM-BR-027, TTRDM-BR-028, TTRDM-BR-029, TTRDM-BR-030, TTRDM-BR-031, TTRDM-BR-032, TTRDM-BR-033, TTRDM-BR-034, TTRDM-BR-035, TTRDM-BR-036, TTRDM-BR-037, TTRDM-BR-038_
  - _After: TTRDM-C03-T1, TTRDM-C03-T2, TTRDM-C03-T3_
- [ ] 5. TTRDM-C03-T5 [ui-modernization] Build the screen Transaction types (S-TRANTYPE-LIST)
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-LIST.
  - text "Type code": If supplied, must be a 2-digit number: 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER' (shown under the field, field marked in error and focus moved to it; row actions disabled until fixed).
  - search "Description contains"
  - button "Apply filters": On a filter error the message says what to fix; the current page is re-read only when neither filter was rejected.
  - message "No matching transaction types": When the filters match nothing: 'No Records found for these filter conditions' (filter fields marked, focus on the first) - change or clear the filters; when nothing matches on the first page: 'No records found for this search condition.'; when the count cannot be read: 'Error reading TRANSACTION_TYPE table' with the database code.
  - _Requirements: TTRDM-REQ-F-023, TTRDM-REQ-F-024, TTRDM-REQ-F-025, TTRDM-REQ-F-026, TTRDM-REQ-F-027, TTRDM-REQ-F-028, TTRDM-REQ-F-029, TTRDM-REQ-F-030, TTRDM-REQ-F-031, TTRDM-REQ-F-032_
  - _Rules: TTRDM-BR-027, TTRDM-BR-028, TTRDM-BR-029, TTRDM-BR-030, TTRDM-BR-031, TTRDM-BR-032, TTRDM-BR-033, TTRDM-BR-034, TTRDM-BR-035, TTRDM-BR-036, TTRDM-BR-037, TTRDM-BR-038_
  - _After: TTRDM-C03-T2, TTRDM-C03-T3, TTRDM-C03-T4_
- [ ] 6. TTRDM-C03-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 16 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C03.json: 19 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-023, TTRDM-REQ-F-024, TTRDM-REQ-F-025, TTRDM-REQ-F-026, TTRDM-REQ-F-027, TTRDM-REQ-F-028, TTRDM-REQ-F-029, TTRDM-REQ-F-030, TTRDM-REQ-F-031, TTRDM-REQ-F-032_
  - _Criteria: TTRDM-C03-AC-01, TTRDM-C03-AC-02, TTRDM-C03-AC-03, TTRDM-C03-AC-04, TTRDM-C03-AC-05, TTRDM-C03-AC-06, TTRDM-C03-AC-07, TTRDM-C03-AC-08, TTRDM-C03-AC-09, TTRDM-C03-AC-10, TTRDM-C03-AC-11, TTRDM-C03-AC-12, TTRDM-C03-AC-13, TTRDM-C03-AC-14, TTRDM-C03-AC-15, TTRDM-C03-AC-16_
  - _Golden cases: TTRDM-C03-GD-01, TTRDM-C03-GD-02, TTRDM-C03-GD-03, TTRDM-C03-GD-04, TTRDM-C03-GD-05, TTRDM-C03-GD-06, TTRDM-C03-GD-07, TTRDM-C03-GD-08, TTRDM-C03-GD-09, TTRDM-C03-GD-10, TTRDM-C03-GD-11, TTRDM-C03-GD-12, TTRDM-C03-GD-13, TTRDM-C03-GD-14, TTRDM-C03-GD-15, TTRDM-C03-GD-16, TTRDM-C03-GD-17, TTRDM-C03-GD-18, TTRDM-C03-GD-19_
  - _After: TTRDM-C03-T1, TTRDM-C03-T2, TTRDM-C03-T3, TTRDM-C03-T4, TTRDM-C03-T5_
