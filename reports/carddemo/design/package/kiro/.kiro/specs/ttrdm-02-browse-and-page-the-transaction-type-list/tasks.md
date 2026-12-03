# Implementation plan: Browse and page the transaction type list (TTRDM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 6 of 144, read-only. Read-only, so first: it touches reporting only; low risk. Follows Confirm and submit the report job: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.

- [ ] 1. TTRDM-C02-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): TRANSACTION_TYPE (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSDB2RPY, CSDB2RWY, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-010, TTRDM-REQ-F-011, TTRDM-REQ-F-012, TTRDM-REQ-F-013, TTRDM-REQ-F-014, TTRDM-REQ-F-015, TTRDM-REQ-F-016, TTRDM-REQ-F-017, TTRDM-REQ-F-018, TTRDM-REQ-F-019, TTRDM-REQ-F-020, TTRDM-REQ-F-021, TTRDM-REQ-F-022_
- [ ] 2. TTRDM-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-011, TTRDM-REQ-F-014_
  - _Rules: TTRDM-BR-012, TTRDM-BR-013, TTRDM-BR-017_
  - _After: TTRDM-C02-T1_
- [ ] 3. TTRDM-C02-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-022, TTRDM-REQ-F-010, TTRDM-REQ-F-016_
  - _Rules: TTRDM-BR-011, TTRDM-BR-020, TTRDM-BR-026_
  - _After: TTRDM-C02-T1_
- [ ] 4. TTRDM-C02-T4 [api] Build the services behind the screens
  - TTRDM-BR-014: The list endpoint receives the whole submitted page (seven rows of action, code and description plus both filters) together with the saved list state, and runs its validations in a fixed order: row actions, description filter, type-code filter, then a match count for the filters.
  - TTRDM-BR-015: Input mapping for each of the seven rows: capture action, type code and description; trim the description and normalise '*' or blank to 'not entered' before any validation.
  - TTRDM-BR-016: Same normalisation as the row mapping: a shared helper that returns 'not supplied' for '*' or all spaces and the trimmed text otherwise, so list and maintenance screens agree.
  - TTRDM-BR-025: Keep a 'last page already shown' flag in the operator's list session state; clear it on every request that is not a page-forward (unrecognised keys count as Enter) and set it only when page-forward hits the end.
  - _Requirements: TTRDM-REQ-F-012, TTRDM-REQ-F-013, TTRDM-REQ-F-021_
  - _Rules: TTRDM-BR-014, TTRDM-BR-015, TTRDM-BR-016, TTRDM-BR-025_
  - _After: TTRDM-C02-T1, TTRDM-C02-T2, TTRDM-C02-T3_
- [ ] 5. TTRDM-C02-T5 [ui-modernization] Build the screen Transaction types (S-TRANTYPE-LIST)
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-LIST.
  - button "Apply filters": On a filter error the message says what to fix; the current page is re-read only when neither filter was rejected.
  - button "Clear filters"
  - message "No matching transaction types": When the filters match nothing: 'No Records found for these filter conditions' (filter fields marked, focus on the first) - change or clear the filters; when nothing matches on the first page: 'No records found for this search condition.'; when the count cannot be read: 'Error reading TRANSACTION_TYPE table' with the database code.
  - table "Transaction types"
  - button "Edit": Row actions replace typed U/D codes, so an invalid code ('Action code selected is invalid') or several actions ('Please select only 1 action') cannot be entered; starting an action on another row cancels the pending one.
  - text "New description": Required: 'Transaction Desc must be supplied.'; letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.'; must differ from the stored description ignoring case and surrounding spaces: 'No change detected with respect to database values.' Shown under the field; first failing check only.
  - _Requirements: TTRDM-REQ-F-010, TTRDM-REQ-F-011, TTRDM-REQ-F-012, TTRDM-REQ-F-013, TTRDM-REQ-F-014, TTRDM-REQ-F-015, TTRDM-REQ-F-016, TTRDM-REQ-F-017, TTRDM-REQ-F-018, TTRDM-REQ-F-019, TTRDM-REQ-F-020, TTRDM-REQ-F-021, TTRDM-REQ-F-022_
  - _Rules: TTRDM-BR-011, TTRDM-BR-012, TTRDM-BR-013, TTRDM-BR-014, TTRDM-BR-015, TTRDM-BR-016, TTRDM-BR-017, TTRDM-BR-018, TTRDM-BR-019, TTRDM-BR-020, TTRDM-BR-021, TTRDM-BR-022, TTRDM-BR-023, TTRDM-BR-024, TTRDM-BR-025, TTRDM-BR-026_
  - _After: TTRDM-C02-T2, TTRDM-C02-T3, TTRDM-C02-T4_
- [ ] 6. TTRDM-C02-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Transaction types"
  - _Requirements: TTRDM-REQ-F-011_
  - _Rules: TTRDM-BR-012, TTRDM-BR-013_
  - _After: TTRDM-C02-T2, TTRDM-C02-T3, TTRDM-C02-T4_
- [ ] 7. TTRDM-C02-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 15 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C02.json: 14 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-010, TTRDM-REQ-F-011, TTRDM-REQ-F-012, TTRDM-REQ-F-013, TTRDM-REQ-F-014, TTRDM-REQ-F-015, TTRDM-REQ-F-016, TTRDM-REQ-F-017, TTRDM-REQ-F-018, TTRDM-REQ-F-019, TTRDM-REQ-F-020, TTRDM-REQ-F-021, TTRDM-REQ-F-022_
  - _Criteria: TTRDM-C02-AC-01, TTRDM-C02-AC-02, TTRDM-C02-AC-03, TTRDM-C02-AC-04, TTRDM-C02-AC-05, TTRDM-C02-AC-06, TTRDM-C02-AC-07, TTRDM-C02-AC-08, TTRDM-C02-AC-09, TTRDM-C02-AC-10, TTRDM-C02-AC-11, TTRDM-C02-AC-12, TTRDM-C02-AC-13, TTRDM-C02-AC-14, TTRDM-C02-AC-15_
  - _Golden cases: TTRDM-C02-GD-01, TTRDM-C02-GD-02, TTRDM-C02-GD-03, TTRDM-C02-GD-04, TTRDM-C02-GD-05, TTRDM-C02-GD-06, TTRDM-C02-GD-07, TTRDM-C02-GD-08, TTRDM-C02-GD-09, TTRDM-C02-GD-10, TTRDM-C02-GD-11, TTRDM-C02-GD-12, TTRDM-C02-GD-13, TTRDM-C02-GD-14_
  - _After: TTRDM-C02-T1, TTRDM-C02-T2, TTRDM-C02-T3, TTRDM-C02-T4, TTRDM-C02-T5, TTRDM-C02-T6_
