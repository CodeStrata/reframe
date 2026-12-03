# Tasks

Build the capabilities in the order of replacement below, from their risk and what they touch (P4-12). Each task names its role and the IDs it implements.

## ABTP-C28 Validate a calendar date against a format mask (draft)

**Order of replacement:** 1 of 144, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] ABTP-C28-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: ABTP-BR-278, ABTP-BR-279, ABTP-BR-280, ABTP-BR-281, ABTP-BR-282, ABTP-BR-283, ABTP-BR-284, ABTP-BR-285.
  - _Requirements: ABTP-REQ-F-240, ABTP-REQ-F-241, ABTP-REQ-F-242, ABTP-REQ-F-243, ABTP-REQ-F-244, ABTP-REQ-F-246, ABTP-REQ-F-245_
  - _Rules: ABTP-BR-274, ABTP-BR-275, ABTP-BR-276, ABTP-BR-277, ABTP-BR-278, ABTP-BR-279, ABTP-BR-280, ABTP-BR-281, ABTP-BR-282, ABTP-BR-283, ABTP-BR-284, ABTP-BR-285, ABTP-BR-286_
- [ ] ABTP-C28-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-238_
  - _Rules: ABTP-BR-272_
- [ ] ABTP-C28-T3 [api] Build the services behind the screens
  - ABTP-BR-269: Provide a date-parsing service that takes a date of up to 10 characters and a format mask of up to 10 characters. It converts the date to a day number, starting from 0, and returns a severity and a message number for any problem. Use the platform's date library in place of the IBM date service, and keep the same message numbers.
  - ABTP-BR-270: Build a fresh 80-character result on every call to the date check and return it to the caller. Nothing may carry over from the previous call.
  - ABTP-BR-271: Return a structured result with severity, message number, verdict, tested date and mask. Also provide a formatted text form using the labels 'Mesg Code:', 'TstDate:' and 'Mask used:', for logs and diagnostics.
  - ABTP-BR-273: Give the severity from the date service back to the caller as the call's status code, so that callers can branch on it without parsing the message.
  - _Requirements: ABTP-REQ-F-235, ABTP-REQ-F-236, ABTP-REQ-F-237, ABTP-REQ-F-239_
  - _Rules: ABTP-BR-269, ABTP-BR-270, ABTP-BR-271, ABTP-BR-273_
  - _After: ABTP-C28-T1, ABTP-C28-T2_
- [ ] ABTP-C28-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 22 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C28.json: 24 cases, 17 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-235, ABTP-REQ-F-236, ABTP-REQ-F-237, ABTP-REQ-F-238, ABTP-REQ-F-239, ABTP-REQ-F-240, ABTP-REQ-F-241, ABTP-REQ-F-242, ABTP-REQ-F-243, ABTP-REQ-F-244, ABTP-REQ-F-245, ABTP-REQ-F-246_
  - _Criteria: ABTP-C28-AC-01, ABTP-C28-AC-02, ABTP-C28-AC-03, ABTP-C28-AC-04, ABTP-C28-AC-05, ABTP-C28-AC-06, ABTP-C28-AC-07, ABTP-C28-AC-08, ABTP-C28-AC-09, ABTP-C28-AC-10, ABTP-C28-AC-11, ABTP-C28-AC-12, ABTP-C28-AC-13, ABTP-C28-AC-14, ABTP-C28-AC-15, ABTP-C28-AC-16, ABTP-C28-AC-17, ABTP-C28-AC-18, ABTP-C28-AC-19, ABTP-C28-AC-20, ABTP-C28-AC-21, ABTP-C28-AC-22_
  - _Golden cases: ABTP-C28-GD-01, ABTP-C28-GD-02, ABTP-C28-GD-03, ABTP-C28-GD-04, ABTP-C28-GD-05, ABTP-C28-GD-06, ABTP-C28-GD-07, ABTP-C28-GD-08, ABTP-C28-GD-09, ABTP-C28-GD-10, ABTP-C28-GD-11, ABTP-C28-GD-12, ABTP-C28-GD-13, ABTP-C28-GD-14, ABTP-C28-GD-15, ABTP-C28-GD-16, ABTP-C28-GD-17, ABTP-C28-GD-18, ABTP-C28-GD-19, ABTP-C28-GD-20, ABTP-C28-GD-21, ABTP-C28-GD-22, ABTP-C28-GD-23, ABTP-C28-GD-24_
  - _After: ABTP-C28-T1, ABTP-C28-T2, ABTP-C28-T3_

## ASG-C05 Stop the statement run on file errors (draft)

**Order of replacement:** 2 of 144, read-only. Read-only, so first: it touches reporting only; low risk.

- [ ] ASG-C05-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: COSTM01, CUSTREC, CVACT01Y, CVACT03Y.
  - _Requirements: ASG-REQ-F-025, ASG-REQ-F-026, ASG-REQ-F-027, ASG-REQ-F-028, ASG-REQ-F-029, ASG-REQ-F-030_
- [ ] ASG-C05-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ASG-REQ-F-025, ASG-REQ-F-026, ASG-REQ-F-027, ASG-REQ-F-028, ASG-REQ-F-029, ASG-REQ-F-030_
  - _Rules: ASG-BR-026, ASG-BR-027, ASG-BR-028, ASG-BR-029, ASG-BR-030, ASG-BR-031_
  - _After: ASG-C05-T1_
- [ ] ASG-C05-T3 [api] Build the scheduled job
  - Build the scheduled job: CBSTM03A in the legacy source.
  - _Requirements: ASG-REQ-F-025, ASG-REQ-F-026, ASG-REQ-F-027, ASG-REQ-F-028, ASG-REQ-F-029, ASG-REQ-F-030_
  - _Rules: ASG-BR-026, ASG-BR-027, ASG-BR-028, ASG-BR-029, ASG-BR-030, ASG-BR-031_
  - _After: ASG-C05-T1, ASG-C05-T2_
- [ ] ASG-C05-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ASG-C05.json: 10 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ASG-REQ-F-025, ASG-REQ-F-026, ASG-REQ-F-027, ASG-REQ-F-028, ASG-REQ-F-029, ASG-REQ-F-030_
  - _Criteria: ASG-C05-AC-01, ASG-C05-AC-02, ASG-C05-AC-03, ASG-C05-AC-04, ASG-C05-AC-05, ASG-C05-AC-06, ASG-C05-AC-07_
  - _Golden cases: ASG-C05-GD-01, ASG-C05-GD-02, ASG-C05-GD-03, ASG-C05-GD-04, ASG-C05-GD-05, ASG-C05-GD-06, ASG-C05-GD-07, ASG-C05-GD-08, ASG-C05-GD-09, ASG-C05-GD-10_
  - _After: ASG-C05-T1, ASG-C05-T2, ASG-C05-T3_

## ASG-C07 Publish statements as PDF (draft)

**Order of replacement:** 3 of 144, read-only. Read-only, so first: it touches reporting only; low risk.

- [ ] ASG-C07-T1 [api] Build the scheduled job
  - ASG-BR-039: Convert the plain-text statement document into a PDF, for example with a text-to-PDF library, and store it next to the text output so it can be viewed. Read the text document without locking out other readers.
  - ASG-BR-040: Run PDF publication as a scheduled job that depends on the statement creation job, triggered each time that job has finished. Nothing inside the job itself may skip the conversion.
  - _Requirements: ASG-REQ-F-038, ASG-REQ-F-039_
  - _Rules: ASG-BR-039, ASG-BR-040_
- [ ] ASG-C07-T2 [test-generation] Write a test for every acceptance criterion
  - 3 acceptance criteria, each a test named by its ID.
  - _Requirements: ASG-REQ-F-038, ASG-REQ-F-039_
  - _Criteria: ASG-C07-AC-01, ASG-C07-AC-02, ASG-C07-AC-03_
  - _After: ASG-C07-T1_

## TIRC-C04 Confirm and submit the report job (draft)

**Order of replacement:** 4 of 144, read-only. Read-only, so first: it touches reporting only; low risk.

- [ ] TIRC-C04-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVTRA05Y.
  - _Requirements: TIRC-REQ-F-036, TIRC-REQ-F-037, TIRC-REQ-F-038, TIRC-REQ-F-039, TIRC-REQ-F-040, TIRC-REQ-F-041, TIRC-REQ-F-042, TIRC-REQ-F-043_
- [ ] TIRC-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TIRC-REQ-F-036, TIRC-REQ-F-037, TIRC-REQ-F-038, TIRC-REQ-F-039_
  - _Rules: TIRC-BR-034, TIRC-BR-035, TIRC-BR-036, TIRC-BR-037_
  - _After: TIRC-C04-T1_
- [ ] TIRC-C04-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TIRC-REQ-F-042, TIRC-REQ-F-043_
  - _Rules: TIRC-BR-039, TIRC-BR-040, TIRC-BR-041_
  - _After: TIRC-C04-T1_
- [ ] TIRC-C04-T4 [api] Build the services behind the screens
  - TIRC-BR-038: Submit the report as a parameterised job run of the transaction report (filter by date range, then the daily transaction report), passing the start and end dates as job parameters.
  - TIRC-BR-039: Hand the job request to the batch scheduler or job queue as one message, and report failure to the user if it cannot be enqueued. No line-by-line job text is needed.
  - _Requirements: TIRC-REQ-F-040, TIRC-REQ-F-041_
  - _Rules: TIRC-BR-038, TIRC-BR-039_
  - _After: TIRC-C04-T1, TIRC-C04-T2, TIRC-C04-T3_
- [ ] TIRC-C04-T5 [ui-modernization] Build the screen Transaction reports (S-REPORT-REQUEST)
  - To the prototype: ui-reference/index.html#/S-REPORT-REQUEST.
  - message "Result"
  - dialog "Submit the <period> report for printing?"
  - button "Submit"
  - _Requirements: TIRC-REQ-F-036, TIRC-REQ-F-037, TIRC-REQ-F-038, TIRC-REQ-F-040, TIRC-REQ-F-041, TIRC-REQ-F-042, TIRC-REQ-F-043_
  - _Rules: TIRC-BR-034, TIRC-BR-035, TIRC-BR-036, TIRC-BR-038, TIRC-BR-039, TIRC-BR-040, TIRC-BR-041_
  - _After: TIRC-C04-T2, TIRC-C04-T3, TIRC-C04-T4_
- [ ] TIRC-C04-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C04.json: 7 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-036, TIRC-REQ-F-037, TIRC-REQ-F-038, TIRC-REQ-F-039, TIRC-REQ-F-040, TIRC-REQ-F-041, TIRC-REQ-F-042, TIRC-REQ-F-043_
  - _Criteria: TIRC-C04-AC-01, TIRC-C04-AC-02, TIRC-C04-AC-03, TIRC-C04-AC-04, TIRC-C04-AC-05, TIRC-C04-AC-06, TIRC-C04-AC-07, TIRC-C04-AC-08_
  - _Golden cases: TIRC-C04-GD-01, TIRC-C04-GD-02, TIRC-C04-GD-03, TIRC-C04-GD-04, TIRC-C04-GD-05, TIRC-C04-GD-06, TIRC-C04-GD-07_
  - _After: TIRC-C04-T1, TIRC-C04-T2, TIRC-C04-T3, TIRC-C04-T4, TIRC-C04-T5_

## CCRM-C04 Return to the main menu (draft)

**Order of replacement:** 5 of 144, read-only. Read-only, so first: it touches nothing on the list; low risk. Follows Confirm and submit the report job: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.

- [ ] CCRM-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
  - _Requirements: CCRM-REQ-F-042, CCRM-REQ-F-043_
- [ ] CCRM-C04-T2 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CCRM-REQ-F-042, CCRM-REQ-F-043_
  - _Rules: CCRM-BR-046, CCRM-BR-047_
  - _After: CCRM-C04-T1_
- [ ] CCRM-C04-T3 [test-generation] Write a test for every acceptance criterion
  - 0 acceptance criteria, each a test named by its ID.
  - _Requirements: CCRM-REQ-F-042, CCRM-REQ-F-043_
  - _After: CCRM-C04-T1, CCRM-C04-T2_

## TTRDM-C02 Browse and page the transaction type list (draft)

**Order of replacement:** 6 of 144, read-only. Read-only, so first: it touches reporting only; low risk. Follows Confirm and submit the report job: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.

- [ ] TTRDM-C02-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): TRANSACTION_TYPE (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSDB2RPY, CSDB2RWY, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-010, TTRDM-REQ-F-011, TTRDM-REQ-F-012, TTRDM-REQ-F-013, TTRDM-REQ-F-014, TTRDM-REQ-F-015, TTRDM-REQ-F-016, TTRDM-REQ-F-017, TTRDM-REQ-F-018, TTRDM-REQ-F-019, TTRDM-REQ-F-020, TTRDM-REQ-F-021, TTRDM-REQ-F-022_
- [ ] TTRDM-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-011, TTRDM-REQ-F-014_
  - _Rules: TTRDM-BR-012, TTRDM-BR-013, TTRDM-BR-017_
  - _After: TTRDM-C02-T1_
- [ ] TTRDM-C02-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-022, TTRDM-REQ-F-010, TTRDM-REQ-F-016_
  - _Rules: TTRDM-BR-011, TTRDM-BR-020, TTRDM-BR-026_
  - _After: TTRDM-C02-T1_
- [ ] TTRDM-C02-T4 [api] Build the services behind the screens
  - TTRDM-BR-014: The list endpoint receives the whole submitted page (seven rows of action, code and description plus both filters) together with the saved list state, and runs its validations in a fixed order: row actions, description filter, type-code filter, then a match count for the filters.
  - TTRDM-BR-015: Input mapping for each of the seven rows: capture action, type code and description; trim the description and normalise '*' or blank to 'not entered' before any validation.
  - TTRDM-BR-016: Same normalisation as the row mapping: a shared helper that returns 'not supplied' for '*' or all spaces and the trimmed text otherwise, so list and maintenance screens agree.
  - TTRDM-BR-025: Keep a 'last page already shown' flag in the operator's list session state; clear it on every request that is not a page-forward (unrecognised keys count as Enter) and set it only when page-forward hits the end.
  - _Requirements: TTRDM-REQ-F-012, TTRDM-REQ-F-013, TTRDM-REQ-F-021_
  - _Rules: TTRDM-BR-014, TTRDM-BR-015, TTRDM-BR-016, TTRDM-BR-025_
  - _After: TTRDM-C02-T1, TTRDM-C02-T2, TTRDM-C02-T3_
- [ ] TTRDM-C02-T5 [ui-modernization] Build the screen Transaction types (S-TRANTYPE-LIST)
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
- [ ] TTRDM-C02-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Transaction types"
  - _Requirements: TTRDM-REQ-F-011_
  - _Rules: TTRDM-BR-012, TTRDM-BR-013_
  - _After: TTRDM-C02-T2, TTRDM-C02-T3, TTRDM-C02-T4_
- [ ] TTRDM-C02-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 15 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C02.json: 14 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-010, TTRDM-REQ-F-011, TTRDM-REQ-F-012, TTRDM-REQ-F-013, TTRDM-REQ-F-014, TTRDM-REQ-F-015, TTRDM-REQ-F-016, TTRDM-REQ-F-017, TTRDM-REQ-F-018, TTRDM-REQ-F-019, TTRDM-REQ-F-020, TTRDM-REQ-F-021, TTRDM-REQ-F-022_
  - _Criteria: TTRDM-C02-AC-01, TTRDM-C02-AC-02, TTRDM-C02-AC-03, TTRDM-C02-AC-04, TTRDM-C02-AC-05, TTRDM-C02-AC-06, TTRDM-C02-AC-07, TTRDM-C02-AC-08, TTRDM-C02-AC-09, TTRDM-C02-AC-10, TTRDM-C02-AC-11, TTRDM-C02-AC-12, TTRDM-C02-AC-13, TTRDM-C02-AC-14, TTRDM-C02-AC-15_
  - _Golden cases: TTRDM-C02-GD-01, TTRDM-C02-GD-02, TTRDM-C02-GD-03, TTRDM-C02-GD-04, TTRDM-C02-GD-05, TTRDM-C02-GD-06, TTRDM-C02-GD-07, TTRDM-C02-GD-08, TTRDM-C02-GD-09, TTRDM-C02-GD-10, TTRDM-C02-GD-11, TTRDM-C02-GD-12, TTRDM-C02-GD-13, TTRDM-C02-GD-14_
  - _After: TTRDM-C02-T1, TTRDM-C02-T2, TTRDM-C02-T3, TTRDM-C02-T4, TTRDM-C02-T5, TTRDM-C02-T6_

## TTRDM-C03 Filter the transaction type list (draft)

**Order of replacement:** 7 of 144, read-only. Read-only, so first: it touches reporting only; low risk. Follows Confirm and submit the report job: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.

- [ ] TTRDM-C03-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): TRANSACTION_TYPE (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSDB2RPY, CSDB2RWY, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-023, TTRDM-REQ-F-024, TTRDM-REQ-F-025, TTRDM-REQ-F-026, TTRDM-REQ-F-027, TTRDM-REQ-F-028, TTRDM-REQ-F-029, TTRDM-REQ-F-030, TTRDM-REQ-F-031, TTRDM-REQ-F-032_
- [ ] TTRDM-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-023, TTRDM-REQ-F-024, TTRDM-REQ-F-025, TTRDM-REQ-F-026, TTRDM-REQ-F-027, TTRDM-REQ-F-028, TTRDM-REQ-F-029, TTRDM-REQ-F-031, TTRDM-REQ-F-032_
  - _Rules: TTRDM-BR-027, TTRDM-BR-028, TTRDM-BR-029, TTRDM-BR-030, TTRDM-BR-031, TTRDM-BR-032, TTRDM-BR-033, TTRDM-BR-034, TTRDM-BR-035, TTRDM-BR-037, TTRDM-BR-038_
  - _After: TTRDM-C03-T1_
- [ ] TTRDM-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-030_
  - _Rules: TTRDM-BR-036_
  - _After: TTRDM-C03-T1_
- [ ] TTRDM-C03-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TTRDM-REQ-F-023, TTRDM-REQ-F-024, TTRDM-REQ-F-025, TTRDM-REQ-F-026, TTRDM-REQ-F-027, TTRDM-REQ-F-028, TTRDM-REQ-F-029, TTRDM-REQ-F-030, TTRDM-REQ-F-031, TTRDM-REQ-F-032_
  - _Rules: TTRDM-BR-027, TTRDM-BR-028, TTRDM-BR-029, TTRDM-BR-030, TTRDM-BR-031, TTRDM-BR-032, TTRDM-BR-033, TTRDM-BR-034, TTRDM-BR-035, TTRDM-BR-036, TTRDM-BR-037, TTRDM-BR-038_
  - _After: TTRDM-C03-T1, TTRDM-C03-T2, TTRDM-C03-T3_
- [ ] TTRDM-C03-T5 [ui-modernization] Build the screen Transaction types (S-TRANTYPE-LIST)
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-LIST.
  - text "Type code": If supplied, must be a 2-digit number: 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER' (shown under the field, field marked in error and focus moved to it; row actions disabled until fixed).
  - search "Description contains"
  - button "Apply filters": On a filter error the message says what to fix; the current page is re-read only when neither filter was rejected.
  - message "No matching transaction types": When the filters match nothing: 'No Records found for these filter conditions' (filter fields marked, focus on the first) - change or clear the filters; when nothing matches on the first page: 'No records found for this search condition.'; when the count cannot be read: 'Error reading TRANSACTION_TYPE table' with the database code.
  - _Requirements: TTRDM-REQ-F-023, TTRDM-REQ-F-024, TTRDM-REQ-F-025, TTRDM-REQ-F-026, TTRDM-REQ-F-027, TTRDM-REQ-F-028, TTRDM-REQ-F-029, TTRDM-REQ-F-030, TTRDM-REQ-F-031, TTRDM-REQ-F-032_
  - _Rules: TTRDM-BR-027, TTRDM-BR-028, TTRDM-BR-029, TTRDM-BR-030, TTRDM-BR-031, TTRDM-BR-032, TTRDM-BR-033, TTRDM-BR-034, TTRDM-BR-035, TTRDM-BR-036, TTRDM-BR-037, TTRDM-BR-038_
  - _After: TTRDM-C03-T2, TTRDM-C03-T3, TTRDM-C03-T4_
- [ ] TTRDM-C03-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 16 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C03.json: 19 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-023, TTRDM-REQ-F-024, TTRDM-REQ-F-025, TTRDM-REQ-F-026, TTRDM-REQ-F-027, TTRDM-REQ-F-028, TTRDM-REQ-F-029, TTRDM-REQ-F-030, TTRDM-REQ-F-031, TTRDM-REQ-F-032_
  - _Criteria: TTRDM-C03-AC-01, TTRDM-C03-AC-02, TTRDM-C03-AC-03, TTRDM-C03-AC-04, TTRDM-C03-AC-05, TTRDM-C03-AC-06, TTRDM-C03-AC-07, TTRDM-C03-AC-08, TTRDM-C03-AC-09, TTRDM-C03-AC-10, TTRDM-C03-AC-11, TTRDM-C03-AC-12, TTRDM-C03-AC-13, TTRDM-C03-AC-14, TTRDM-C03-AC-15, TTRDM-C03-AC-16_
  - _Golden cases: TTRDM-C03-GD-01, TTRDM-C03-GD-02, TTRDM-C03-GD-03, TTRDM-C03-GD-04, TTRDM-C03-GD-05, TTRDM-C03-GD-06, TTRDM-C03-GD-07, TTRDM-C03-GD-08, TTRDM-C03-GD-09, TTRDM-C03-GD-10, TTRDM-C03-GD-11, TTRDM-C03-GD-12, TTRDM-C03-GD-13, TTRDM-C03-GD-14, TTRDM-C03-GD-15, TTRDM-C03-GD-16, TTRDM-C03-GD-17, TTRDM-C03-GD-18, TTRDM-C03-GD-19_
  - _After: TTRDM-C03-T1, TTRDM-C03-T2, TTRDM-C03-T3, TTRDM-C03-T4, TTRDM-C03-T5_

## TTRDM-C07 Browse the transaction type list and leave it (draft)

**Order of replacement:** 8 of 144, read-only. Read-only, so first: it touches reporting only; low risk. Follows Confirm and submit the report job: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.

- [ ] TTRDM-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): TRANSACTION_TYPE (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSDB2RPY, CSDB2RWY, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-063, TTRDM-REQ-F-064, TTRDM-REQ-F-065, TTRDM-REQ-F-066, TTRDM-REQ-F-067, TTRDM-REQ-N-002, TTRDM-REQ-F-068, TTRDM-REQ-F-069_
- [ ] TTRDM-C07-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-065, TTRDM-REQ-F-066, TTRDM-REQ-F-067, TTRDM-REQ-N-002_
  - _Rules: TTRDM-BR-077, TTRDM-BR-078, TTRDM-BR-079, TTRDM-BR-080_
  - _After: TTRDM-C07-T1_
- [ ] TTRDM-C07-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TTRDM-REQ-F-065, TTRDM-REQ-F-066, TTRDM-REQ-F-067, TTRDM-REQ-N-002_
  - _Rules: TTRDM-BR-077, TTRDM-BR-078, TTRDM-BR-079, TTRDM-BR-080_
  - _After: TTRDM-C07-T1, TTRDM-C07-T2_
- [ ] TTRDM-C07-T4 [ui-modernization] Build the screen Transaction types (S-TRANTYPE-LIST)
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-LIST.
  - message "No matching transaction types": When the filters match nothing: 'No Records found for these filter conditions' (filter fields marked, focus on the first) - change or clear the filters; when nothing matches on the first page: 'No records found for this search condition.'; when the count cannot be read: 'Error reading TRANSACTION_TYPE table' with the database code.
  - button "Add transaction type"
  - table "Transaction types"
  - message "Result": Update: 'Record not found. Deleted by others ?' - reload the list; 'Deadlock. Someone else updating ?' - try again; 'Update failed with' the database code. Delete: 'Please delete associated child records first:' with the database detail - remove the type's categories first; 'Delete failed with message:' with the database detail. The edit or delete stays open so it can be retried.
  - _Requirements: TTRDM-REQ-F-063, TTRDM-REQ-F-064, TTRDM-REQ-F-065, TTRDM-REQ-F-066, TTRDM-REQ-F-067, TTRDM-REQ-N-002, TTRDM-REQ-F-069, TTRDM-REQ-F-068_
  - _Rules: TTRDM-BR-073, TTRDM-BR-074, TTRDM-BR-075, TTRDM-BR-076, TTRDM-BR-077, TTRDM-BR-078, TTRDM-BR-079, TTRDM-BR-080, TTRDM-BR-081, TTRDM-BR-082_
  - _After: TTRDM-C07-T2, TTRDM-C07-T3_
- [ ] TTRDM-C07-T5 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Admin menu"
  - _Requirements: TTRDM-REQ-F-068_
  - _Rules: TTRDM-BR-081_
  - _After: TTRDM-C07-T2, TTRDM-C07-T3_
- [ ] TTRDM-C07-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C07.json: 11 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-063, TTRDM-REQ-F-064, TTRDM-REQ-F-065, TTRDM-REQ-F-066, TTRDM-REQ-F-067, TTRDM-REQ-N-002, TTRDM-REQ-F-068, TTRDM-REQ-F-069_
  - _Criteria: TTRDM-C07-AC-01, TTRDM-C07-AC-02, TTRDM-C07-AC-03, TTRDM-C07-AC-04, TTRDM-C07-AC-05_
  - _Golden cases: TTRDM-C07-GD-01, TTRDM-C07-GD-02, TTRDM-C07-GD-03, TTRDM-C07-GD-04, TTRDM-C07-GD-05, TTRDM-C07-GD-06, TTRDM-C07-GD-07, TTRDM-C07-GD-08, TTRDM-C07-GD-09, TTRDM-C07-GD-10, TTRDM-C07-GD-11_
  - _After: TTRDM-C07-T1, TTRDM-C07-T2, TTRDM-C07-T3, TTRDM-C07-T4, TTRDM-C07-T5_

## TTRDM-C10 Show transaction type values and guidance on the maintenance screen (draft)

**Order of replacement:** 9 of 144, read-only. Read-only, so first: it touches reporting only; low risk. Follows Confirm and submit the report job: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.

- [ ] TTRDM-C10-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-085, TTRDM-REQ-F-086, TTRDM-REQ-F-087, TTRDM-REQ-F-088, TTRDM-REQ-F-089, TTRDM-REQ-F-090, TTRDM-REQ-F-091, TTRDM-REQ-F-092_
- [ ] TTRDM-C10-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-085, TTRDM-REQ-F-086, TTRDM-REQ-F-087, TTRDM-REQ-F-088, TTRDM-REQ-F-089, TTRDM-REQ-F-090, TTRDM-REQ-F-091, TTRDM-REQ-F-092_
  - _Rules: TTRDM-BR-108, TTRDM-BR-109, TTRDM-BR-110, TTRDM-BR-111, TTRDM-BR-112, TTRDM-BR-113, TTRDM-BR-114, TTRDM-BR-115, TTRDM-BR-116, TTRDM-BR-117, TTRDM-BR-118_
  - _After: TTRDM-C10-T1_
- [ ] TTRDM-C10-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TTRDM-REQ-F-085, TTRDM-REQ-F-086, TTRDM-REQ-F-087, TTRDM-REQ-F-088, TTRDM-REQ-F-089, TTRDM-REQ-F-090, TTRDM-REQ-F-091, TTRDM-REQ-F-092_
  - _Rules: TTRDM-BR-108, TTRDM-BR-109, TTRDM-BR-110, TTRDM-BR-111, TTRDM-BR-112, TTRDM-BR-113, TTRDM-BR-114, TTRDM-BR-115, TTRDM-BR-116, TTRDM-BR-117, TTRDM-BR-118_
  - _After: TTRDM-C10-T1, TTRDM-C10-T2_
- [ ] TTRDM-C10-T4 [ui-modernization] Build the screen Transaction type details (S-TRANTYPE-DETAIL)
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-DETAIL.
  - form "Find a transaction type"
  - button "Add this transaction type"
  - text "Description": Required: 'Transaction Desc must be supplied.'; letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.'; must differ from the stored value ignoring case and surrounding spaces, else 'No change detected with respect to database values.'. Shown under the field; nothing is saved until fixed.
  - button "Cancel"
  - message "Result": Save: 'Could not lock record for update' - Changes unsuccessful, try again; 'Error updating: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'; 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'. Delete: 'Please delete associated child records first:SQLCODE' with the detail - remove the type's categories first; 'Delete failed with message:SQLCODE :' with the detail - Changes unsuccessful.
  - _Requirements: TTRDM-REQ-F-085, TTRDM-REQ-F-086, TTRDM-REQ-F-087, TTRDM-REQ-F-088, TTRDM-REQ-F-089, TTRDM-REQ-F-090, TTRDM-REQ-F-091, TTRDM-REQ-F-092_
  - _Rules: TTRDM-BR-108, TTRDM-BR-109, TTRDM-BR-110, TTRDM-BR-111, TTRDM-BR-112, TTRDM-BR-113, TTRDM-BR-114, TTRDM-BR-115, TTRDM-BR-116, TTRDM-BR-117, TTRDM-BR-118_
  - _After: TTRDM-C10-T2, TTRDM-C10-T3_
- [ ] TTRDM-C10-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C10.json: 14 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-085, TTRDM-REQ-F-086, TTRDM-REQ-F-087, TTRDM-REQ-F-088, TTRDM-REQ-F-089, TTRDM-REQ-F-090, TTRDM-REQ-F-091, TTRDM-REQ-F-092_
  - _Criteria: TTRDM-C10-AC-01, TTRDM-C10-AC-02, TTRDM-C10-AC-03, TTRDM-C10-AC-04, TTRDM-C10-AC-05, TTRDM-C10-AC-06, TTRDM-C10-AC-07, TTRDM-C10-AC-08, TTRDM-C10-AC-09, TTRDM-C10-AC-10, TTRDM-C10-AC-11, TTRDM-C10-AC-12_
  - _Golden cases: TTRDM-C10-GD-01, TTRDM-C10-GD-02, TTRDM-C10-GD-03, TTRDM-C10-GD-04, TTRDM-C10-GD-05, TTRDM-C10-GD-06, TTRDM-C10-GD-07, TTRDM-C10-GD-08, TTRDM-C10-GD-09, TTRDM-C10-GD-10, TTRDM-C10-GD-11, TTRDM-C10-GD-12, TTRDM-C10-GD-13, TTRDM-C10-GD-14_
  - _After: TTRDM-C10-T1, TTRDM-C10-T2, TTRDM-C10-T3, TTRDM-C10-T4_

## TTRDM-C12 Find a transaction type to maintain (draft)

**Order of replacement:** 10 of 144, read-only. Read-only, so first: it touches nothing on the list; low risk. Follows Confirm and submit the report job: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.

- [ ] TTRDM-C12-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-095, TTRDM-REQ-F-096, TTRDM-REQ-F-097, TTRDM-REQ-F-098, TTRDM-REQ-F-099, TTRDM-REQ-F-100, TTRDM-REQ-F-101, TTRDM-REQ-F-102, TTRDM-REQ-F-103, TTRDM-REQ-F-104, TTRDM-REQ-F-105, TTRDM-REQ-F-106_
- [ ] TTRDM-C12-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-098, TTRDM-REQ-F-099, TTRDM-REQ-F-100, TTRDM-REQ-F-101, TTRDM-REQ-F-103, TTRDM-REQ-F-105_
  - _Rules: TTRDM-BR-124, TTRDM-BR-125, TTRDM-BR-126, TTRDM-BR-127, TTRDM-BR-129, TTRDM-BR-131_
  - _After: TTRDM-C12-T1_
- [ ] TTRDM-C12-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-106, TTRDM-REQ-F-095, TTRDM-REQ-F-096, TTRDM-REQ-F-102_
  - _Rules: TTRDM-BR-121, TTRDM-BR-122, TTRDM-BR-128, TTRDM-BR-132_
  - _After: TTRDM-C12-T1_
- [ ] TTRDM-C12-T4 [api] Build the services behind the screens
  - TTRDM-BR-123: Input normalisation for the code field: trim the entry and map '*' or blank to 'not supplied' before validation (same helper as the list's description field).
  - TTRDM-BR-130: Hold the fetched code and description in the editing session as the original values (blank when not found); later change detection and the delete use these originals rather than the screen values, and can serve as an optimistic-concurrency check.
  - _Requirements: TTRDM-REQ-F-097, TTRDM-REQ-F-104_
  - _Rules: TTRDM-BR-123, TTRDM-BR-130_
  - _After: TTRDM-C12-T1, TTRDM-C12-T2, TTRDM-C12-T3_
- [ ] TTRDM-C12-T5 [ui-modernization] Build the screen Transaction type details (S-TRANTYPE-DETAIL)
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-DETAIL.
  - form "Find a transaction type"
  - text "Transaction type code": Required: 'Tran Type code must be supplied.'; digits only: 'Tran Type code must be numeric.'; not zero: 'Tran Type code must not be zero.' Shown under the field with the field marked in error; only the first failing check is shown.
  - button "Find"
  - message "Not on file": 'No record found for this key in database' - add it or change the code; if the table cannot be read: 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with the code and text.
  - _Requirements: TTRDM-REQ-F-095, TTRDM-REQ-F-096, TTRDM-REQ-F-097, TTRDM-REQ-F-098, TTRDM-REQ-F-099, TTRDM-REQ-F-100, TTRDM-REQ-F-101, TTRDM-REQ-F-102, TTRDM-REQ-F-103, TTRDM-REQ-F-104, TTRDM-REQ-F-105, TTRDM-REQ-F-106_
  - _Rules: TTRDM-BR-121, TTRDM-BR-122, TTRDM-BR-123, TTRDM-BR-124, TTRDM-BR-125, TTRDM-BR-126, TTRDM-BR-127, TTRDM-BR-128, TTRDM-BR-129, TTRDM-BR-130, TTRDM-BR-131, TTRDM-BR-132_
  - _After: TTRDM-C12-T2, TTRDM-C12-T3, TTRDM-C12-T4_
- [ ] TTRDM-C12-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Find or add a transaction type"
  - _Requirements: TTRDM-REQ-F-095_
  - _Rules: TTRDM-BR-121_
  - _After: TTRDM-C12-T2, TTRDM-C12-T3, TTRDM-C12-T4_
- [ ] TTRDM-C12-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 16 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C12.json: 9 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-095, TTRDM-REQ-F-096, TTRDM-REQ-F-097, TTRDM-REQ-F-098, TTRDM-REQ-F-099, TTRDM-REQ-F-100, TTRDM-REQ-F-101, TTRDM-REQ-F-102, TTRDM-REQ-F-103, TTRDM-REQ-F-104, TTRDM-REQ-F-105, TTRDM-REQ-F-106_
  - _Criteria: TTRDM-C12-AC-01, TTRDM-C12-AC-02, TTRDM-C12-AC-03, TTRDM-C12-AC-04, TTRDM-C12-AC-05, TTRDM-C12-AC-06, TTRDM-C12-AC-07, TTRDM-C12-AC-08, TTRDM-C12-AC-09, TTRDM-C12-AC-10, TTRDM-C12-AC-11, TTRDM-C12-AC-12, TTRDM-C12-AC-13, TTRDM-C12-AC-14, TTRDM-C12-AC-15, TTRDM-C12-AC-16_
  - _Golden cases: TTRDM-C12-GD-01, TTRDM-C12-GD-02, TTRDM-C12-GD-03, TTRDM-C12-GD-04, TTRDM-C12-GD-05, TTRDM-C12-GD-06, TTRDM-C12-GD-07, TTRDM-C12-GD-08, TTRDM-C12-GD-09_
  - _After: TTRDM-C12-T1, TTRDM-C12-T2, TTRDM-C12-T3, TTRDM-C12-T4, TTRDM-C12-T5, TTRDM-C12-T6_

## TTRDM-C16 Navigate the maintenance screen with function keys (draft)

**Order of replacement:** 11 of 144, read-only. Read-only, so first: it touches nothing on the list; low risk. Follows Confirm and submit the report job: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.

- [ ] TTRDM-C16-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-124, TTRDM-REQ-F-125, TTRDM-REQ-F-126, TTRDM-REQ-F-127, TTRDM-REQ-F-128, TTRDM-REQ-F-129, TTRDM-REQ-F-130_
- [ ] TTRDM-C16-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-125, TTRDM-REQ-F-126, TTRDM-REQ-F-129, TTRDM-REQ-F-130_
  - _Rules: TTRDM-BR-153, TTRDM-BR-154, TTRDM-BR-157, TTRDM-BR-158_
  - _After: TTRDM-C16-T1_
- [ ] TTRDM-C16-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TTRDM-REQ-F-125, TTRDM-REQ-F-126, TTRDM-REQ-F-129, TTRDM-REQ-F-130_
  - _Rules: TTRDM-BR-153, TTRDM-BR-154, TTRDM-BR-157, TTRDM-BR-158_
  - _After: TTRDM-C16-T1, TTRDM-C16-T2_
- [ ] TTRDM-C16-T4 [ui-modernization] Build the screen Transaction type details (S-TRANTYPE-DETAIL)
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-DETAIL.
  - button "Save": Offered only when there is a change to save, so 'Invalid key pressed' cannot arise.
  - button "Cancel"
  - message "Result": Save: 'Could not lock record for update' - Changes unsuccessful, try again; 'Error updating: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'; 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'. Delete: 'Please delete associated child records first:SQLCODE' with the detail - remove the type's categories first; 'Delete failed with message:SQLCODE :' with the detail - Changes unsuccessful.
  - _Requirements: TTRDM-REQ-F-125, TTRDM-REQ-F-126, TTRDM-REQ-F-127, TTRDM-REQ-F-128, TTRDM-REQ-F-129, TTRDM-REQ-F-130, TTRDM-REQ-F-124_
  - _Rules: TTRDM-BR-152, TTRDM-BR-153, TTRDM-BR-154, TTRDM-BR-155, TTRDM-BR-156, TTRDM-BR-157, TTRDM-BR-158_
  - _After: TTRDM-C16-T2, TTRDM-C16-T3_
- [ ] TTRDM-C16-T5 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Admin menu"
  - _Requirements: TTRDM-REQ-F-124_
  - _Rules: TTRDM-BR-152_
  - _After: TTRDM-C16-T2, TTRDM-C16-T3_
- [ ] TTRDM-C16-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C16.json: 17 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-124, TTRDM-REQ-F-125, TTRDM-REQ-F-126, TTRDM-REQ-F-127, TTRDM-REQ-F-128, TTRDM-REQ-F-129, TTRDM-REQ-F-130_
  - _Criteria: TTRDM-C16-AC-01, TTRDM-C16-AC-02, TTRDM-C16-AC-03, TTRDM-C16-AC-04, TTRDM-C16-AC-05, TTRDM-C16-AC-06, TTRDM-C16-AC-07_
  - _Golden cases: TTRDM-C16-GD-01, TTRDM-C16-GD-02, TTRDM-C16-GD-03, TTRDM-C16-GD-04, TTRDM-C16-GD-05, TTRDM-C16-GD-06, TTRDM-C16-GD-07, TTRDM-C16-GD-08, TTRDM-C16-GD-09, TTRDM-C16-GD-10, TTRDM-C16-GD-11, TTRDM-C16-GD-12, TTRDM-C16-GD-13, TTRDM-C16-GD-14, TTRDM-C16-GD-15, TTRDM-C16-GD-16, TTRDM-C16-GD-17_
  - _After: TTRDM-C16-T1, TTRDM-C16-T2, TTRDM-C16-T3, TTRDM-C16-T4, TTRDM-C16-T5_

## TIRC-C13 Date check result codes (draft)

**Order of replacement:** 12 of 144, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] TIRC-C13-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: TIRC-BR-139, TIRC-BR-140, TIRC-BR-141, TIRC-BR-142, TIRC-BR-143, TIRC-BR-144, TIRC-BR-145.
  - _Requirements: TIRC-REQ-F-140, TIRC-REQ-F-141, TIRC-REQ-F-142, TIRC-REQ-F-143, TIRC-REQ-F-144, TIRC-REQ-F-145, TIRC-REQ-F-146, TIRC-REQ-N-004_
  - _Rules: TIRC-BR-139, TIRC-BR-140, TIRC-BR-141, TIRC-BR-142, TIRC-BR-143, TIRC-BR-144, TIRC-BR-145_
- [ ] TIRC-C13-T2 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TIRC-REQ-F-140, TIRC-REQ-F-141, TIRC-REQ-F-142, TIRC-REQ-F-143, TIRC-REQ-F-144, TIRC-REQ-F-145, TIRC-REQ-F-146, TIRC-REQ-N-004_
  - _Rules: TIRC-BR-139, TIRC-BR-140, TIRC-BR-141, TIRC-BR-142, TIRC-BR-143, TIRC-BR-144, TIRC-BR-145_
  - _After: TIRC-C13-T1_
- [ ] TIRC-C13-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C13.json: 14 cases, 7 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-140, TIRC-REQ-F-141, TIRC-REQ-F-142, TIRC-REQ-F-143, TIRC-REQ-F-144, TIRC-REQ-F-145, TIRC-REQ-F-146, TIRC-REQ-N-004_
  - _Criteria: TIRC-C13-AC-01, TIRC-C13-AC-02, TIRC-C13-AC-03, TIRC-C13-AC-04, TIRC-C13-AC-05, TIRC-C13-AC-06, TIRC-C13-AC-07_
  - _Golden cases: TIRC-C13-GD-01, TIRC-C13-GD-02, TIRC-C13-GD-03, TIRC-C13-GD-04, TIRC-C13-GD-05, TIRC-C13-GD-06, TIRC-C13-GD-07, TIRC-C13-GD-08, TIRC-C13-GD-09, TIRC-C13-GD-10, TIRC-C13-GD-11, TIRC-C13-GD-12, TIRC-C13-GD-13, TIRC-C13-GD-14_
  - _After: TIRC-C13-T1, TIRC-C13-T2_

## CADFM-C08 Answer system date and time requests (draft)

**Order of replacement:** 13 of 144, read-only. Read-only, so first: it touches reporting only; low risk.

- [ ] CADFM-C08-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CADFM-REQ-F-055, CADFM-REQ-F-058_
  - _Rules: CADFM-BR-053, CADFM-BR-056_
- [ ] CADFM-C08-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CADFM-REQ-F-052, CADFM-REQ-F-054, CADFM-REQ-F-059, CADFM-REQ-F-061, CADFM-REQ-F-062, CADFM-REQ-F-056_
  - _Rules: CADFM-BR-050, CADFM-BR-052, CADFM-BR-054, CADFM-BR-057, CADFM-BR-059, CADFM-BR-060_
- [ ] CADFM-C08-T3 [api] Build the services behind the screens
  - CADFM-BR-048: A message-driven service started when requests arrive: it connects to the error channel, the request channel and 'CARD.DEMO.REPLY.DATE', drains requests one at a time, then disconnects and ends.
  - CADFM-BR-049: The request channel comes from the triggering event (or listener configuration); the reply channel is fixed configuration 'CARD.DEMO.REPLY.DATE'.
  - CADFM-BR-051: Receive with a 5-second timeout; a timeout with no message means the channel is drained and the service ends normally.
  - CADFM-BR-055: Send the reply as a text message in the channel's character set, with the request's message ID and correlation ID, inside the same transaction as consuming the request.
  - CADFM-BR-058: One transaction per request: consume the request and send its reply, then commit before receiving the next.
  - _Requirements: CADFM-REQ-F-050, CADFM-REQ-F-051, CADFM-REQ-F-053, CADFM-REQ-F-057, CADFM-REQ-F-060_
  - _Rules: CADFM-BR-048, CADFM-BR-049, CADFM-BR-051, CADFM-BR-055, CADFM-BR-058_
  - _After: CADFM-C08-T1, CADFM-C08-T2_
- [ ] CADFM-C08-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 14 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C08.json: 9 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CADFM-REQ-F-050, CADFM-REQ-F-051, CADFM-REQ-F-052, CADFM-REQ-F-053, CADFM-REQ-F-054, CADFM-REQ-F-055, CADFM-REQ-F-056, CADFM-REQ-F-057, CADFM-REQ-F-058, CADFM-REQ-F-059, CADFM-REQ-F-060, CADFM-REQ-F-061, CADFM-REQ-F-062_
  - _Criteria: CADFM-C08-AC-01, CADFM-C08-AC-02, CADFM-C08-AC-03, CADFM-C08-AC-04, CADFM-C08-AC-05, CADFM-C08-AC-06, CADFM-C08-AC-07, CADFM-C08-AC-08, CADFM-C08-AC-09, CADFM-C08-AC-10, CADFM-C08-AC-11, CADFM-C08-AC-12, CADFM-C08-AC-13, CADFM-C08-AC-14_
  - _Golden cases: CADFM-C08-GD-01, CADFM-C08-GD-02, CADFM-C08-GD-03, CADFM-C08-GD-04, CADFM-C08-GD-05, CADFM-C08-GD-06, CADFM-C08-GD-07, CADFM-C08-GD-08, CADFM-C08-GD-09_
  - _After: CADFM-C08-T1, CADFM-C08-T2, CADFM-C08-T3_

## SSOU-C05 Back up the FTP test file and submit the follow-on job (draft)

**Order of replacement:** 14 of 144, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] SSOU-C05-T1 [api] Build the scheduled job
  - SSOU-BR-009: A file-copy step that writes every record of the FTP test file into the existing backup location, such as an object-store key or file, without blocking other readers. It reports how many records it copied.
  - SSOU-BR-010: Job chaining in the scheduler or workflow engine: the backup job triggers the named follow-on job definition (INTRDRJ2) as a new, separately tracked run, instead of writing job text to a submission queue.
  - SSOU-BR-011: The trigger for the follow-on job is unconditional: it fires on success or failure of the backup step, for example an 'always' or 'on completion' dependency rather than 'on success'.
  - SSOU-BR-012: A file-copy step in the follow-on job that writes every record of the FTP test backup into the existing second-copy location, without blocking other readers. It reports how many records it copied.
  - _Requirements: SSOU-REQ-F-008, SSOU-REQ-F-009, SSOU-REQ-F-010, SSOU-REQ-F-011_
  - _Rules: SSOU-BR-009, SSOU-BR-010, SSOU-BR-011, SSOU-BR-012_
- [ ] SSOU-C05-T2 [test-generation] Write a test for every acceptance criterion
  - 4 acceptance criteria, each a test named by its ID.
  - _Requirements: SSOU-REQ-F-008, SSOU-REQ-F-009, SSOU-REQ-F-010, SSOU-REQ-F-011_
  - _Criteria: SSOU-C05-AC-01, SSOU-C05-AC-02, SSOU-C05-AC-03, SSOU-C05-AC-04_
  - _After: SSOU-C05-T1_

## UP-C01 Build batch COBOL programs (draft)

**Order of replacement:** 15 of 144, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] UP-C01-T1 [api] Build the scheduled job
  - UP-BR-001: A build pipeline step compiles the named program from version-controlled source together with its shared definitions, keeps the compiler listing as a build artifact named after the program, and hands the intermediate output only to the packaging step.
  - UP-BR-002: The packaging and publishing step runs only when the compile step reports success or warnings only (legacy threshold: return code 8 or lower). It publishes the artifact under the program's name to the runnable artifact store and cleans up intermediate output. On a compile error it publishes nothing and the store stays as it was.
  - _Requirements: UP-REQ-F-001, UP-REQ-F-002, UP-REQ-F-003_
  - _Rules: UP-BR-001, UP-BR-002_
- [ ] UP-C01-T2 [test-generation] Write a test for every acceptance criterion
  - 3 acceptance criteria, each a test named by its ID.
  - _Requirements: UP-REQ-F-001, UP-REQ-F-002, UP-REQ-F-003_
  - _Criteria: UP-C01-AC-01, UP-C01-AC-02, UP-C01-AC-03_
  - _After: UP-C01-T1_

## UP-C02 Build screen maps (draft)

**Order of replacement:** 16 of 144, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] UP-C02-T1 [api] Build the scheduled job
  - UP-BR-003: A build step generates the runnable screen layout from the screen definition source as an intermediate artifact passed to the publishing step. In the new application this is the generation or compilation of the screen or view template from its definition.
  - UP-BR-004: A publishing step stores the generated screen layout in the runnable artifact store under the screen's name, keeps a cross-reference listing, and removes the intermediate artifact.
  - UP-BR-005: A code-generation step produces the screen's field model (a typed view model or DTO) from the same definition. It is stored in the shared definitions area under the screen's name, with its listing kept. No runnable artifact is produced. The generated field model and the published layout must come from the same source version.
  - _Requirements: UP-REQ-F-004, UP-REQ-F-005, UP-REQ-F-006_
  - _Rules: UP-BR-003, UP-BR-004, UP-BR-005_
- [ ] UP-C02-T2 [test-generation] Write a test for every acceptance criterion
  - 3 acceptance criteria, each a test named by its ID.
  - _Requirements: UP-REQ-F-004, UP-REQ-F-005, UP-REQ-F-006_
  - _Criteria: UP-C02-AC-01, UP-C02-AC-02, UP-C02-AC-03_
  - _After: UP-C02-T1_

## UP-C08 Convert dates between YYYYMMDD and YYYY-MM-DD (draft)

**Order of replacement:** 17 of 144, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] UP-C08-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: UP-REQ-F-037, UP-REQ-F-038, UP-REQ-F-039, UP-REQ-F-040, UP-REQ-F-041_
  - _Rules: UP-BR-037, UP-BR-038, UP-BR-039, UP-BR-040, UP-BR-041_
- [ ] UP-C08-T2 [api] Build the scheduled job
  - UP-BR-043: The account extract formats the reissue date as YYYYMMDD when writing each record. In the new application this is a shared date-formatting function the extract calls, not a separate program call.
  - _Requirements: UP-REQ-F-043, UP-REQ-F-042_
  - _Rules: UP-BR-043_
  - _After: UP-C08-T1_
- [ ] UP-C08-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C08.json: 6 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: UP-REQ-F-037, UP-REQ-F-038, UP-REQ-F-039, UP-REQ-F-040, UP-REQ-F-041, UP-REQ-F-042, UP-REQ-F-043_
  - _Criteria: UP-C08-AC-01, UP-C08-AC-02, UP-C08-AC-03, UP-C08-AC-04, UP-C08-AC-05, UP-C08-AC-06, UP-C08-AC-07_
  - _Golden cases: UP-C08-GD-01, UP-C08-GD-02, UP-C08-GD-03, UP-C08-GD-04, UP-C08-GD-05, UP-C08-GD-06_
  - _After: UP-C08-T1, UP-C08-T2_

## UP-C09 Pause processing for a set interval (draft)

**Order of replacement:** 18 of 144, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] UP-C09-T1 [api] Build the scheduled job
  - UP-BR-044: A wait step in the job scheduler (or a delay task) that reads its duration, an 8-digit value in hundredths of a second, from the job's parameters, waits that long, and completes with exit code 0.
  - UP-BR-045: A shared delay function that callers invoke with a duration in hundredths of a second. It suspends the caller for that interval and returns success (code 0). A non-blocking timer or scheduler delay is acceptable when the caller is asynchronous.
  - _Requirements: UP-REQ-F-044, UP-REQ-F-045_
  - _Rules: UP-BR-044, UP-BR-045_
- [ ] UP-C09-T2 [test-generation] Write a test for every acceptance criterion
  - 2 acceptance criteria, each a test named by its ID.
  - _Requirements: UP-REQ-F-044, UP-REQ-F-045_
  - _Criteria: UP-C09-AC-01, UP-C09-AC-02_
  - _After: UP-C09-T1_

## UP-C11 Retain generations of transaction files and reports (draft)

**Order of replacement:** 19 of 144, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] UP-C11-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: UP-REQ-F-047, UP-REQ-F-048, UP-REQ-F-049, UP-REQ-F-050, UP-REQ-F-051, UP-REQ-F-052_
  - _Rules: UP-BR-047, UP-BR-048, UP-BR-049, UP-BR-050, UP-BR-051, UP-BR-052_
- [ ] UP-C11-T2 [api] Build the scheduled job
  - UP-BR-053: Store transaction reports as versioned objects (for example, dated files in object storage) under a retention policy that keeps the 10 most recent and removes older ones automatically. This conflicts with the 5-report limit of the CardDemo setup, so the retention count must be confirmed with the owner.
  - _Requirements: UP-REQ-F-053_
  - _Rules: UP-BR-053_
  - _After: UP-C11-T1_
- [ ] UP-C11-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C11.json: 7 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: UP-REQ-F-047, UP-REQ-F-048, UP-REQ-F-049, UP-REQ-F-050, UP-REQ-F-051, UP-REQ-F-052, UP-REQ-F-053_
  - _Criteria: UP-C11-AC-01, UP-C11-AC-02, UP-C11-AC-03, UP-C11-AC-04, UP-C11-AC-05, UP-C11-AC-06, UP-C11-AC-07, UP-C11-AC-08_
  - _Golden cases: UP-C11-GD-01, UP-C11-GD-02, UP-C11-GD-03, UP-C11-GD-04, UP-C11-GD-05, UP-C11-GD-06, UP-C11-GD-07_
  - _After: UP-C11-T1, UP-C11-T2_

## UP-C12 Read transactions by processed timestamp (draft)

**Order of replacement:** 20 of 144, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] UP-C12-T1 [api] Build the service
  - UP-BR-054: A secondary index on the transaction table over the processed timestamp, built over all existing rows when it is created.
  - UP-BR-055: The index key is the 26-character processed timestamp (a timestamp column). It is non-unique and maintained automatically by the database on every insert, update and delete, so no separate rebuild job is needed.
  - UP-BR-056: Programs read transactions through the timestamp index with an ordered query (ORDER BY processed timestamp) or a repository method. No separate access-path object is needed.
  - _Requirements: UP-REQ-F-054, UP-REQ-F-055, UP-REQ-F-056_
  - _Rules: UP-BR-054, UP-BR-055, UP-BR-056_
- [ ] UP-C12-T2 [test-generation] Write a test for every acceptance criterion
  - 4 acceptance criteria, each a test named by its ID.
  - _Requirements: UP-REQ-F-054, UP-REQ-F-055, UP-REQ-F-056_
  - _Criteria: UP-C12-AC-01, UP-C12-AC-02, UP-C12-AC-03, UP-C12-AC-04_
  - _After: UP-C12-T1_

## ABTP-C05 Validate customer date of birth (draft)

**Order of replacement:** 21 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk.

- [ ] ABTP-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-050_
- [ ] ABTP-C05-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-050_
  - _Rules: ABTP-BR-059, ABTP-BR-060_
  - _After: ABTP-C05-T1_
- [ ] ABTP-C05-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: ABTP-REQ-F-050_
  - _Rules: ABTP-BR-059, ABTP-BR-060_
  - _After: ABTP-C05-T1, ABTP-C05-T2_
- [ ] ABTP-C05-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - date "Date of birth": The same calendar-date checks as Open date, with messages naming Date of Birth (e.g. 'Date of Birth : Year must be supplied.', 'Date of Birth:Not a leap year.Cannot have 29 days in this month.'). Must be earlier than today, otherwise day, month and year are flagged: the date cannot be in the future.
  - _Requirements: ABTP-REQ-F-050_
  - _Rules: ABTP-BR-059, ABTP-BR-060_
  - _After: ABTP-C05-T2, ABTP-C05-T3_
- [ ] ABTP-C05-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 2 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C05.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-050_
  - _Criteria: ABTP-C05-AC-01, ABTP-C05-AC-02_
  - _Golden cases: ABTP-C05-GD-01, ABTP-C05-GD-02_
  - _After: ABTP-C05-T1, ABTP-C05-T2, ABTP-C05-T3, ABTP-C05-T4_
- [ ] ABTP-C05-T6 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-050_
  - _After: ABTP-C05-T1, ABTP-C05-T2, ABTP-C05-T3, ABTP-C05-T4_

## ABTP-C09 Capture proposed changes to account and customer fields (draft)

**Order of replacement:** 22 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-EDIT.

- [ ] ABTP-C09-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-078, ABTP-REQ-F-079, ABTP-REQ-F-080, ABTP-REQ-F-081, ABTP-REQ-F-082, ABTP-REQ-F-083, ABTP-REQ-F-084, ABTP-REQ-F-085_
- [ ] ABTP-C09-T2 [api] Build the services behind the screens
  - ABTP-BR-092: Edit-form binding for address line 2: blank or '*' binds to 'no change' (null), and anything else binds to the proposed value.
  - ABTP-BR-093: Edit-form binding for address line 1: blank or '*' binds to 'no change', and anything else binds to the proposed value.
  - ABTP-BR-094: Edit-form binding for the city, which is stored as the customer's address line 3: blank or '*' means no change.
  - ABTP-BR-095: Edit-form binding for the country code: blank or '*' means no change, and anything else is the proposed country code.
  - ABTP-BR-096: Edit-form binding for the ZIP code: blank or '*' means no change, and anything else is the proposed ZIP.
  - ABTP-BR-097: Edit-form binding for the state code: blank or '*' means no change, and anything else is the proposed state.
  - ABTP-BR-098: Edit-form binding for the area code, prefix and line number of both phones, one part at a time: blank or '*' means that part is not supplied.
  - ABTP-BR-099: Edit-form binding for the year, month and day parts of the expiry date: blank or '*' means that part is not supplied.
  - ABTP-BR-100: Edit-form binding for the year, month and day parts of the card reissue date: blank or '*' means that part is not supplied.
  - ABTP-BR-101: Edit-form binding for the year, month and day parts of the open date: blank or '*' means that part is not supplied.
  - ABTP-BR-102: Edit-form binding for the three SSN parts: blank or '*' means that part is not supplied. Keep SSN handling within the application's controls for sensitive data.
  - ABTP-BR-103: Edit-form binding for the first, middle and last name: blank or '*' means no change.
  - ABTP-BR-104: Edit-form binding for the government-issued id: blank or '*' means no change.
  - ABTP-BR-105: The same blank-or-'*' binding applies to both the government-issued id and the EFT account id. One shared input normaliser can serve all of these fields.
  - ABTP-BR-106: Edit-form binding for the EFT account id: blank or '*' means no change.
  - ABTP-BR-107: Edit-form binding for the primary card holder flag: blank or '*' means no change.
  - ABTP-BR-108: Edit-form binding for the account group: blank or '*' means no change.
  - _Requirements: ABTP-REQ-F-078, ABTP-REQ-F-079, ABTP-REQ-F-080, ABTP-REQ-F-081, ABTP-REQ-F-082, ABTP-REQ-F-083, ABTP-REQ-F-084, ABTP-REQ-F-085_
  - _Rules: ABTP-BR-092, ABTP-BR-093, ABTP-BR-094, ABTP-BR-095, ABTP-BR-096, ABTP-BR-097, ABTP-BR-098, ABTP-BR-099, ABTP-BR-100, ABTP-BR-101, ABTP-BR-102, ABTP-BR-103, ABTP-BR-104, ABTP-BR-105, ABTP-BR-106, ABTP-BR-107, ABTP-BR-108_
  - _After: ABTP-C09-T1_
- [ ] ABTP-C09-T3 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - text "Account group"
  - text "SSN": Each part required, numeric and not zero ('SSN must be supplied.', 'SSN must be all numeric.', 'SSN must not be zero.'); the first 3 digits cannot be 000, 666 or 900-999: 'SSN: should not be 000, 666, or between 900 and 999'.
  - text "First name": Required: 'First Name must be supplied.' Letters and spaces only: 'First Name can have alphabets only.'
  - text "Address line 1": Required: 'Address Line 1 must be supplied.'
  - text "Address line 2 (optional)"
  - select "State": Required: 'State must be supplied.' Letters only: 'State can have alphabets only.' Must be a US state or territory code: 'State: is not a valid state code'.
  - text "Phone 1 (optional)": Optional: accepted blank when area code and prefix are empty. Otherwise each part is checked: 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero'. The part in error is highlighted.
  - text "Phone 2 (optional)": The same checks as Phone 1, with messages naming Phone Number 2 (e.g. 'Phone Number 2: Area code must be supplied.').
  - text "Government-issued ID"
  - text "EFT account ID": Required: 'EFT Account Id must be supplied.' Digits only: 'EFT Account Id must be all numeric.' Not zero: 'EFT Account Id must not be zero.'
  - button "Review changes"
  - _Requirements: ABTP-REQ-F-078, ABTP-REQ-F-079, ABTP-REQ-F-080, ABTP-REQ-F-081, ABTP-REQ-F-082, ABTP-REQ-F-083, ABTP-REQ-F-084, ABTP-REQ-F-085_
  - _Rules: ABTP-BR-092, ABTP-BR-093, ABTP-BR-094, ABTP-BR-095, ABTP-BR-096, ABTP-BR-097, ABTP-BR-098, ABTP-BR-099, ABTP-BR-100, ABTP-BR-101, ABTP-BR-102, ABTP-BR-103, ABTP-BR-104, ABTP-BR-105, ABTP-BR-106, ABTP-BR-107, ABTP-BR-108_
  - _After: ABTP-C09-T2_
- [ ] ABTP-C09-T4 [test-generation] Write a test for every acceptance criterion
  - 22 acceptance criteria, each a test named by its ID.
  - _Requirements: ABTP-REQ-F-078, ABTP-REQ-F-079, ABTP-REQ-F-080, ABTP-REQ-F-081, ABTP-REQ-F-082, ABTP-REQ-F-083, ABTP-REQ-F-084, ABTP-REQ-F-085_
  - _Criteria: ABTP-C09-AC-01, ABTP-C09-AC-02, ABTP-C09-AC-03, ABTP-C09-AC-04, ABTP-C09-AC-05, ABTP-C09-AC-06, ABTP-C09-AC-07, ABTP-C09-AC-08, ABTP-C09-AC-09, ABTP-C09-AC-10, ABTP-C09-AC-11, ABTP-C09-AC-12, ABTP-C09-AC-13, ABTP-C09-AC-14, ABTP-C09-AC-15, ABTP-C09-AC-16, ABTP-C09-AC-17, ABTP-C09-AC-18, ABTP-C09-AC-19, ABTP-C09-AC-20, ABTP-C09-AC-21, ABTP-C09-AC-22_
  - _After: ABTP-C09-T1, ABTP-C09-T2, ABTP-C09-T3_
- [ ] ABTP-C09-T5 [compliance] Review the handling of card data, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-078, ABTP-REQ-F-079, ABTP-REQ-F-080, ABTP-REQ-F-081, ABTP-REQ-F-082, ABTP-REQ-F-083, ABTP-REQ-F-084, ABTP-REQ-F-085_
  - _After: ABTP-C09-T1, ABTP-C09-T2, ABTP-C09-T3_

## ABTP-C10 Validate proposed account and customer changes (draft)

**Order of replacement:** 23 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-EDIT.

- [ ] ABTP-C10-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-086, ABTP-REQ-F-087, ABTP-REQ-F-088, ABTP-REQ-F-089, ABTP-REQ-F-090, ABTP-REQ-F-091, ABTP-REQ-F-092, ABTP-REQ-F-093, ABTP-REQ-F-094, ABTP-REQ-F-095_
- [ ] ABTP-C10-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-086, ABTP-REQ-F-087, ABTP-REQ-F-088, ABTP-REQ-F-089, ABTP-REQ-F-090, ABTP-REQ-F-091, ABTP-REQ-F-092, ABTP-REQ-F-093, ABTP-REQ-F-094, ABTP-REQ-F-095_
  - _Rules: ABTP-BR-109, ABTP-BR-110, ABTP-BR-111, ABTP-BR-112, ABTP-BR-113, ABTP-BR-114, ABTP-BR-115, ABTP-BR-116, ABTP-BR-117, ABTP-BR-118, ABTP-BR-119_
  - _After: ABTP-C10-T1_
- [ ] ABTP-C10-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: ABTP-REQ-F-086, ABTP-REQ-F-087, ABTP-REQ-F-088, ABTP-REQ-F-089, ABTP-REQ-F-090, ABTP-REQ-F-091, ABTP-REQ-F-092, ABTP-REQ-F-093, ABTP-REQ-F-094, ABTP-REQ-F-095_
  - _Rules: ABTP-BR-109, ABTP-BR-110, ABTP-BR-111, ABTP-BR-112, ABTP-BR-113, ABTP-BR-114, ABTP-BR-115, ABTP-BR-116, ABTP-BR-117, ABTP-BR-118, ABTP-BR-119_
  - _After: ABTP-C10-T1, ABTP-C10-T2_
- [ ] ABTP-C10-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - message "Fix these fields"
  - text "SSN": Each part required, numeric and not zero ('SSN must be supplied.', 'SSN must be all numeric.', 'SSN must not be zero.'); the first 3 digits cannot be 000, 666 or 900-999: 'SSN: should not be 000, 666, or between 900 and 999'.
  - date "Date of birth": The same calendar-date checks as Open date, with messages naming Date of Birth (e.g. 'Date of Birth : Year must be supplied.', 'Date of Birth:Not a leap year.Cannot have 29 days in this month.'). Must be earlier than today, otherwise day, month and year are flagged: the date cannot be in the future.
  - text "First name": Required: 'First Name must be supplied.' Letters and spaces only: 'First Name can have alphabets only.'
  - select "State": Required: 'State must be supplied.' Letters only: 'State can have alphabets only.' Must be a US state or territory code: 'State: is not a valid state code'.
  - text "Phone 1 (optional)": Optional: accepted blank when area code and prefix are empty. Otherwise each part is checked: 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero'. The part in error is highlighted.
  - button "Review changes"
  - _Requirements: ABTP-REQ-F-086, ABTP-REQ-F-087, ABTP-REQ-F-089, ABTP-REQ-F-090, ABTP-REQ-F-091, ABTP-REQ-F-092_
  - _Rules: ABTP-BR-109, ABTP-BR-110, ABTP-BR-112, ABTP-BR-113, ABTP-BR-114, ABTP-BR-115, ABTP-BR-116_
  - _After: ABTP-C10-T2, ABTP-C10-T3_
- [ ] ABTP-C10-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C10.json: 16 cases, 13 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-086, ABTP-REQ-F-087, ABTP-REQ-F-088, ABTP-REQ-F-089, ABTP-REQ-F-090, ABTP-REQ-F-091, ABTP-REQ-F-092, ABTP-REQ-F-093, ABTP-REQ-F-094, ABTP-REQ-F-095_
  - _Criteria: ABTP-C10-AC-01, ABTP-C10-AC-02, ABTP-C10-AC-03, ABTP-C10-AC-04, ABTP-C10-AC-05, ABTP-C10-AC-06, ABTP-C10-AC-07, ABTP-C10-AC-08, ABTP-C10-AC-09, ABTP-C10-AC-10, ABTP-C10-AC-11, ABTP-C10-AC-12, ABTP-C10-AC-13_
  - _Golden cases: ABTP-C10-GD-01, ABTP-C10-GD-02, ABTP-C10-GD-03, ABTP-C10-GD-04, ABTP-C10-GD-05, ABTP-C10-GD-06, ABTP-C10-GD-07, ABTP-C10-GD-08, ABTP-C10-GD-09, ABTP-C10-GD-10, ABTP-C10-GD-11, ABTP-C10-GD-12, ABTP-C10-GD-13, ABTP-C10-GD-14, ABTP-C10-GD-15, ABTP-C10-GD-16_
  - _After: ABTP-C10-T1, ABTP-C10-T2, ABTP-C10-T3, ABTP-C10-T4_
- [ ] ABTP-C10-T6 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-086, ABTP-REQ-F-087, ABTP-REQ-F-088, ABTP-REQ-F-089, ABTP-REQ-F-090, ABTP-REQ-F-091, ABTP-REQ-F-092, ABTP-REQ-F-093, ABTP-REQ-F-094, ABTP-REQ-F-095_
  - _After: ABTP-C10-T1, ABTP-C10-T2, ABTP-C10-T3, ABTP-C10-T4_

## ABTP-C14 Validate account and customer dates (draft)

**Order of replacement:** 24 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-EDIT.

- [ ] ABTP-C14-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-111, ABTP-REQ-F-112, ABTP-REQ-F-113, ABTP-REQ-F-114, ABTP-REQ-F-115, ABTP-REQ-F-116, ABTP-REQ-F-117, ABTP-REQ-F-118, ABTP-REQ-F-119, ABTP-REQ-F-120, ABTP-REQ-F-121, ABTP-REQ-F-122, ABTP-REQ-F-123, ABTP-REQ-F-124, ABTP-REQ-F-125, ABTP-REQ-F-126_
- [ ] ABTP-C14-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-111, ABTP-REQ-F-112, ABTP-REQ-F-113, ABTP-REQ-F-114, ABTP-REQ-F-115, ABTP-REQ-F-116, ABTP-REQ-F-117, ABTP-REQ-F-118, ABTP-REQ-F-119, ABTP-REQ-F-120, ABTP-REQ-F-121, ABTP-REQ-F-122, ABTP-REQ-F-123, ABTP-REQ-F-124_
  - _Rules: ABTP-BR-135, ABTP-BR-136, ABTP-BR-137, ABTP-BR-138, ABTP-BR-139, ABTP-BR-140, ABTP-BR-141, ABTP-BR-142, ABTP-BR-143, ABTP-BR-144, ABTP-BR-145, ABTP-BR-146, ABTP-BR-147, ABTP-BR-148_
  - _After: ABTP-C14-T1_
- [ ] ABTP-C14-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-125, ABTP-REQ-F-126_
  - _Rules: ABTP-BR-149, ABTP-BR-150_
  - _After: ABTP-C14-T1_
- [ ] ABTP-C14-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: ABTP-REQ-F-111, ABTP-REQ-F-112, ABTP-REQ-F-113, ABTP-REQ-F-114, ABTP-REQ-F-115, ABTP-REQ-F-116, ABTP-REQ-F-117, ABTP-REQ-F-118, ABTP-REQ-F-119, ABTP-REQ-F-120, ABTP-REQ-F-121, ABTP-REQ-F-122, ABTP-REQ-F-123, ABTP-REQ-F-124, ABTP-REQ-F-125, ABTP-REQ-F-126_
  - _Rules: ABTP-BR-135, ABTP-BR-136, ABTP-BR-137, ABTP-BR-138, ABTP-BR-139, ABTP-BR-140, ABTP-BR-141, ABTP-BR-142, ABTP-BR-143, ABTP-BR-144, ABTP-BR-145, ABTP-BR-146, ABTP-BR-147, ABTP-BR-148, ABTP-BR-149, ABTP-BR-150_
  - _After: ABTP-C14-T1, ABTP-C14-T2, ABTP-C14-T3_
- [ ] ABTP-C14-T5 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - message "Fix these fields"
  - date "Open date": Checked as a calendar date (year, month and day each flagged): 'Open Date : Year must be supplied.', 'Open Date must be 4 digit number.', 'Open Date : Century is not valid.' (year must start 19 or 20), 'Open Date : Month must be supplied.', 'Open Date: Month must be a number between 1 and 12.', 'Open Date : Day must be supplied.', 'Open Date:day must be a number between 1 and 31.', 'Open Date:Cannot have 31 days in this month.', 'Open Date:Cannot have 30 days in this month.', 'Open Date:Not a leap year.Cannot have 29 days in this month.', then confirmed by the date service ('Open Date validation error').
  - date "Expiry date": The same calendar-date checks as Open date, with messages naming Expiry Date (e.g. 'Expiry Date : Year must be supplied.', 'Expiry Date:Not a leap year.Cannot have 29 days in this month.').
  - date "Reissue date": The same calendar-date checks as Open date, with messages naming Reissue Date (e.g. 'Reissue Date : Year must be supplied.', 'Reissue Date:Not a leap year.Cannot have 29 days in this month.').
  - date "Date of birth": The same calendar-date checks as Open date, with messages naming Date of Birth (e.g. 'Date of Birth : Year must be supplied.', 'Date of Birth:Not a leap year.Cannot have 29 days in this month.'). Must be earlier than today, otherwise day, month and year are flagged: the date cannot be in the future.
  - _Requirements: ABTP-REQ-F-111, ABTP-REQ-F-112, ABTP-REQ-F-113, ABTP-REQ-F-126_
  - _Rules: ABTP-BR-135, ABTP-BR-136, ABTP-BR-137, ABTP-BR-150_
  - _After: ABTP-C14-T2, ABTP-C14-T3, ABTP-C14-T4_
- [ ] ABTP-C14-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 17 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C14.json: 16 cases, 14 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-111, ABTP-REQ-F-112, ABTP-REQ-F-113, ABTP-REQ-F-114, ABTP-REQ-F-115, ABTP-REQ-F-116, ABTP-REQ-F-117, ABTP-REQ-F-118, ABTP-REQ-F-119, ABTP-REQ-F-120, ABTP-REQ-F-121, ABTP-REQ-F-122, ABTP-REQ-F-123, ABTP-REQ-F-124, ABTP-REQ-F-125, ABTP-REQ-F-126_
  - _Criteria: ABTP-C14-AC-01, ABTP-C14-AC-02, ABTP-C14-AC-03, ABTP-C14-AC-04, ABTP-C14-AC-05, ABTP-C14-AC-06, ABTP-C14-AC-07, ABTP-C14-AC-08, ABTP-C14-AC-09, ABTP-C14-AC-10, ABTP-C14-AC-11, ABTP-C14-AC-12, ABTP-C14-AC-13, ABTP-C14-AC-14, ABTP-C14-AC-15, ABTP-C14-AC-16, ABTP-C14-AC-17_
  - _Golden cases: ABTP-C14-GD-01, ABTP-C14-GD-02, ABTP-C14-GD-03, ABTP-C14-GD-04, ABTP-C14-GD-05, ABTP-C14-GD-06, ABTP-C14-GD-07, ABTP-C14-GD-08, ABTP-C14-GD-09, ABTP-C14-GD-10, ABTP-C14-GD-11, ABTP-C14-GD-12, ABTP-C14-GD-13, ABTP-C14-GD-14, ABTP-C14-GD-15, ABTP-C14-GD-16_
  - _After: ABTP-C14-T1, ABTP-C14-T2, ABTP-C14-T3, ABTP-C14-T4, ABTP-C14-T5_
- [ ] ABTP-C14-T7 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-111, ABTP-REQ-F-112, ABTP-REQ-F-113, ABTP-REQ-F-114, ABTP-REQ-F-115, ABTP-REQ-F-116, ABTP-REQ-F-117, ABTP-REQ-F-118, ABTP-REQ-F-119, ABTP-REQ-F-120, ABTP-REQ-F-121, ABTP-REQ-F-122, ABTP-REQ-F-123, ABTP-REQ-F-124, ABTP-REQ-F-125, ABTP-REQ-F-126_
  - _After: ABTP-C14-T1, ABTP-C14-T2, ABTP-C14-T3, ABTP-C14-T4, ABTP-C14-T5_

## ABTP-C16 Validate customer names, address and phone numbers (draft)

**Order of replacement:** 25 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-EDIT.

- [ ] ABTP-C16-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-133, ABTP-REQ-F-134, ABTP-REQ-F-135, ABTP-REQ-F-136, ABTP-REQ-F-137, ABTP-REQ-F-138, ABTP-REQ-F-139, ABTP-REQ-F-140, ABTP-REQ-F-141, ABTP-REQ-F-142, ABTP-REQ-F-143, ABTP-REQ-F-144_
- [ ] ABTP-C16-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-133, ABTP-REQ-F-134, ABTP-REQ-F-135, ABTP-REQ-F-136, ABTP-REQ-F-137, ABTP-REQ-F-138, ABTP-REQ-F-139, ABTP-REQ-F-140, ABTP-REQ-F-141, ABTP-REQ-F-142, ABTP-REQ-F-143, ABTP-REQ-F-144_
  - _Rules: ABTP-BR-157, ABTP-BR-158, ABTP-BR-159, ABTP-BR-160, ABTP-BR-161, ABTP-BR-162, ABTP-BR-163, ABTP-BR-164, ABTP-BR-165, ABTP-BR-166, ABTP-BR-167, ABTP-BR-168, ABTP-BR-169_
  - _After: ABTP-C16-T1_
- [ ] ABTP-C16-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: ABTP-REQ-F-133, ABTP-REQ-F-134, ABTP-REQ-F-135, ABTP-REQ-F-136, ABTP-REQ-F-137, ABTP-REQ-F-138, ABTP-REQ-F-139, ABTP-REQ-F-140, ABTP-REQ-F-141, ABTP-REQ-F-142, ABTP-REQ-F-143, ABTP-REQ-F-144_
  - _Rules: ABTP-BR-157, ABTP-BR-158, ABTP-BR-159, ABTP-BR-160, ABTP-BR-161, ABTP-BR-162, ABTP-BR-163, ABTP-BR-164, ABTP-BR-165, ABTP-BR-166, ABTP-BR-167, ABTP-BR-168, ABTP-BR-169_
  - _After: ABTP-C16-T1, ABTP-C16-T2_
- [ ] ABTP-C16-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - text "SSN": Each part required, numeric and not zero ('SSN must be supplied.', 'SSN must be all numeric.', 'SSN must not be zero.'); the first 3 digits cannot be 000, 666 or 900-999: 'SSN: should not be 000, 666, or between 900 and 999'.
  - text "First name": Required: 'First Name must be supplied.' Letters and spaces only: 'First Name can have alphabets only.'
  - text "Middle name (optional)": Optional; letters and spaces only: 'Middle Name can have alphabets only.'
  - text "Last name": Required: 'Last Name must be supplied.' Letters and spaces only: 'Last Name can have alphabets only.'
  - text "Address line 1": Required: 'Address Line 1 must be supplied.'
  - text "City": Required: 'City must be supplied.' Letters and spaces only: 'City can have alphabets only.'
  - select "State": Required: 'State must be supplied.' Letters only: 'State can have alphabets only.' Must be a US state or territory code: 'State: is not a valid state code'.
  - text "ZIP code": Required: 'Zip must be supplied.' Digits only: 'Zip must be all numeric.' Not zero: 'Zip must not be zero.' The state and the first two ZIP digits must agree, else both are flagged: 'Invalid zip code for state'.
  - text "Phone 1 (optional)": Optional: accepted blank when area code and prefix are empty. Otherwise each part is checked: 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero'. The part in error is highlighted.
  - text "Phone 2 (optional)": The same checks as Phone 1, with messages naming Phone Number 2 (e.g. 'Phone Number 2: Area code must be supplied.').
  - _Requirements: ABTP-REQ-F-133, ABTP-REQ-F-134, ABTP-REQ-F-135, ABTP-REQ-F-136, ABTP-REQ-F-137, ABTP-REQ-F-139, ABTP-REQ-F-140, ABTP-REQ-F-141, ABTP-REQ-F-142_
  - _Rules: ABTP-BR-157, ABTP-BR-158, ABTP-BR-159, ABTP-BR-160, ABTP-BR-161, ABTP-BR-163, ABTP-BR-164, ABTP-BR-165, ABTP-BR-166, ABTP-BR-167_
  - _After: ABTP-C16-T2, ABTP-C16-T3_
- [ ] ABTP-C16-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 16 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C16.json: 18 cases, 17 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-133, ABTP-REQ-F-134, ABTP-REQ-F-135, ABTP-REQ-F-136, ABTP-REQ-F-137, ABTP-REQ-F-138, ABTP-REQ-F-139, ABTP-REQ-F-140, ABTP-REQ-F-141, ABTP-REQ-F-142, ABTP-REQ-F-143, ABTP-REQ-F-144_
  - _Criteria: ABTP-C16-AC-01, ABTP-C16-AC-02, ABTP-C16-AC-03, ABTP-C16-AC-04, ABTP-C16-AC-05, ABTP-C16-AC-06, ABTP-C16-AC-07, ABTP-C16-AC-08, ABTP-C16-AC-09, ABTP-C16-AC-10, ABTP-C16-AC-11, ABTP-C16-AC-12, ABTP-C16-AC-13, ABTP-C16-AC-14, ABTP-C16-AC-15, ABTP-C16-AC-16_
  - _Golden cases: ABTP-C16-GD-01, ABTP-C16-GD-02, ABTP-C16-GD-03, ABTP-C16-GD-04, ABTP-C16-GD-05, ABTP-C16-GD-06, ABTP-C16-GD-07, ABTP-C16-GD-08, ABTP-C16-GD-09, ABTP-C16-GD-10, ABTP-C16-GD-11, ABTP-C16-GD-12, ABTP-C16-GD-13, ABTP-C16-GD-14, ABTP-C16-GD-15, ABTP-C16-GD-16, ABTP-C16-GD-17, ABTP-C16-GD-18_
  - _After: ABTP-C16-T1, ABTP-C16-T2, ABTP-C16-T3, ABTP-C16-T4_
- [ ] ABTP-C16-T6 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-133, ABTP-REQ-F-134, ABTP-REQ-F-135, ABTP-REQ-F-136, ABTP-REQ-F-137, ABTP-REQ-F-138, ABTP-REQ-F-139, ABTP-REQ-F-140, ABTP-REQ-F-141, ABTP-REQ-F-142, ABTP-REQ-F-143, ABTP-REQ-F-144_
  - _After: ABTP-C16-T1, ABTP-C16-T2, ABTP-C16-T3, ABTP-C16-T4_

## ABTP-C19 Validate phone numbers on account update (draft)

**Order of replacement:** 26 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-EDIT.

- [ ] ABTP-C19-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-157, ABTP-REQ-F-158, ABTP-REQ-F-159, ABTP-REQ-F-160, ABTP-REQ-F-161, ABTP-REQ-F-162, ABTP-REQ-F-163, ABTP-REQ-F-164, ABTP-REQ-F-165_
- [ ] ABTP-C19-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-157, ABTP-REQ-F-158, ABTP-REQ-F-159, ABTP-REQ-F-160, ABTP-REQ-F-161, ABTP-REQ-F-162, ABTP-REQ-F-163, ABTP-REQ-F-164, ABTP-REQ-F-165_
  - _Rules: ABTP-BR-181, ABTP-BR-182, ABTP-BR-183, ABTP-BR-184, ABTP-BR-185, ABTP-BR-186, ABTP-BR-187, ABTP-BR-188_
  - _After: ABTP-C19-T1_
- [ ] ABTP-C19-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: ABTP-REQ-F-157, ABTP-REQ-F-158, ABTP-REQ-F-159, ABTP-REQ-F-160, ABTP-REQ-F-161, ABTP-REQ-F-162, ABTP-REQ-F-163, ABTP-REQ-F-164, ABTP-REQ-F-165_
  - _Rules: ABTP-BR-181, ABTP-BR-182, ABTP-BR-183, ABTP-BR-184, ABTP-BR-185, ABTP-BR-186, ABTP-BR-187, ABTP-BR-188_
  - _After: ABTP-C19-T1, ABTP-C19-T2_
- [ ] ABTP-C19-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - text "Phone 1 (optional)": Optional: accepted blank when area code and prefix are empty. Otherwise each part is checked: 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero'. The part in error is highlighted.
  - text "Phone 2 (optional)": The same checks as Phone 1, with messages naming Phone Number 2 (e.g. 'Phone Number 2: Area code must be supplied.').
  - _Requirements: ABTP-REQ-F-157, ABTP-REQ-F-158, ABTP-REQ-F-159, ABTP-REQ-F-160, ABTP-REQ-F-161, ABTP-REQ-F-162, ABTP-REQ-F-163, ABTP-REQ-F-164, ABTP-REQ-F-165_
  - _Rules: ABTP-BR-181, ABTP-BR-182, ABTP-BR-183, ABTP-BR-184, ABTP-BR-185, ABTP-BR-186, ABTP-BR-187, ABTP-BR-188_
  - _After: ABTP-C19-T2, ABTP-C19-T3_
- [ ] ABTP-C19-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C19.json: 9 cases, 9 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-157, ABTP-REQ-F-158, ABTP-REQ-F-159, ABTP-REQ-F-160, ABTP-REQ-F-161, ABTP-REQ-F-162, ABTP-REQ-F-163, ABTP-REQ-F-164, ABTP-REQ-F-165_
  - _Criteria: ABTP-C19-AC-01, ABTP-C19-AC-02, ABTP-C19-AC-03, ABTP-C19-AC-04, ABTP-C19-AC-05, ABTP-C19-AC-06, ABTP-C19-AC-07, ABTP-C19-AC-08, ABTP-C19-AC-09_
  - _Golden cases: ABTP-C19-GD-01, ABTP-C19-GD-02, ABTP-C19-GD-03, ABTP-C19-GD-04, ABTP-C19-GD-05, ABTP-C19-GD-06, ABTP-C19-GD-07, ABTP-C19-GD-08, ABTP-C19-GD-09_
  - _After: ABTP-C19-T1, ABTP-C19-T2, ABTP-C19-T3, ABTP-C19-T4_
- [ ] ABTP-C19-T6 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-157, ABTP-REQ-F-158, ABTP-REQ-F-159, ABTP-REQ-F-160, ABTP-REQ-F-161, ABTP-REQ-F-162, ABTP-REQ-F-163, ABTP-REQ-F-164, ABTP-REQ-F-165_
  - _After: ABTP-C19-T1, ABTP-C19-T2, ABTP-C19-T3, ABTP-C19-T4_

## ABTP-C20 Validate account changes before saving (draft)

**Order of replacement:** 27 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-EDIT.

- [ ] ABTP-C20-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-166, ABTP-REQ-F-167, ABTP-REQ-F-168, ABTP-REQ-F-169, ABTP-REQ-F-170, ABTP-REQ-F-171_
- [ ] ABTP-C20-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-166, ABTP-REQ-F-167, ABTP-REQ-F-168, ABTP-REQ-F-169, ABTP-REQ-F-170, ABTP-REQ-F-171_
  - _Rules: ABTP-BR-189, ABTP-BR-190, ABTP-BR-191, ABTP-BR-192, ABTP-BR-193, ABTP-BR-194_
  - _After: ABTP-C20-T1_
- [ ] ABTP-C20-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: ABTP-REQ-F-166, ABTP-REQ-F-167, ABTP-REQ-F-168, ABTP-REQ-F-169, ABTP-REQ-F-170, ABTP-REQ-F-171_
  - _Rules: ABTP-BR-189, ABTP-BR-190, ABTP-BR-191, ABTP-BR-192, ABTP-BR-193, ABTP-BR-194_
  - _After: ABTP-C20-T1, ABTP-C20-T2_
- [ ] ABTP-C20-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - message "Status"
  - message "Fix these fields"
  - text "ZIP code": Required: 'Zip must be supplied.' Digits only: 'Zip must be all numeric.' Not zero: 'Zip must not be zero.' The state and the first two ZIP digits must agree, else both are flagged: 'Invalid zip code for state'.
  - button "Review changes"
  - _Requirements: ABTP-REQ-F-170, ABTP-REQ-F-171_
  - _Rules: ABTP-BR-193, ABTP-BR-194_
  - _After: ABTP-C20-T2, ABTP-C20-T3_
- [ ] ABTP-C20-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C20.json: 9 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-166, ABTP-REQ-F-167, ABTP-REQ-F-168, ABTP-REQ-F-169, ABTP-REQ-F-170, ABTP-REQ-F-171_
  - _Criteria: ABTP-C20-AC-01, ABTP-C20-AC-02, ABTP-C20-AC-03, ABTP-C20-AC-04, ABTP-C20-AC-05, ABTP-C20-AC-06, ABTP-C20-AC-07, ABTP-C20-AC-08_
  - _Golden cases: ABTP-C20-GD-01, ABTP-C20-GD-02, ABTP-C20-GD-03, ABTP-C20-GD-04, ABTP-C20-GD-05, ABTP-C20-GD-06, ABTP-C20-GD-07, ABTP-C20-GD-08, ABTP-C20-GD-09_
  - _After: ABTP-C20-T1, ABTP-C20-T2, ABTP-C20-T3, ABTP-C20-T4_
- [ ] ABTP-C20-T6 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-166, ABTP-REQ-F-167, ABTP-REQ-F-168, ABTP-REQ-F-169, ABTP-REQ-F-170, ABTP-REQ-F-171_
  - _After: ABTP-C20-T1, ABTP-C20-T2, ABTP-C20-T3, ABTP-C20-T4_

## ABTP-C21 Save confirmed account and customer changes (draft)

**Order of replacement:** 28 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data, record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-EDIT.

- [ ] ABTP-C21-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-172, ABTP-REQ-F-173, ABTP-REQ-F-174, ABTP-REQ-F-175, ABTP-REQ-F-176, ABTP-REQ-F-177, ABTP-REQ-F-178, ABTP-REQ-F-179_
- [ ] ABTP-C21-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-172, ABTP-REQ-F-179_
  - _Rules: ABTP-BR-195, ABTP-BR-203_
  - _After: ABTP-C21-T1_
- [ ] ABTP-C21-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-173, ABTP-REQ-F-174, ABTP-REQ-F-175, ABTP-REQ-F-176, ABTP-REQ-F-177, ABTP-REQ-F-178_
  - _Rules: ABTP-BR-196, ABTP-BR-197, ABTP-BR-198, ABTP-BR-199, ABTP-BR-200, ABTP-BR-201, ABTP-BR-202_
  - _After: ABTP-C21-T1_
- [ ] ABTP-C21-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: ABTP-REQ-F-172, ABTP-REQ-F-173, ABTP-REQ-F-174, ABTP-REQ-F-175, ABTP-REQ-F-176, ABTP-REQ-F-177, ABTP-REQ-F-178, ABTP-REQ-F-179_
  - _Rules: ABTP-BR-195, ABTP-BR-196, ABTP-BR-197, ABTP-BR-198, ABTP-BR-199, ABTP-BR-200, ABTP-BR-201, ABTP-BR-202, ABTP-BR-203_
  - _After: ABTP-C21-T1, ABTP-C21-T2, ABTP-C21-T3_
- [ ] ABTP-C21-T5 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - button "Save changes"
  - message "Save result"
  - _Requirements: ABTP-REQ-F-173, ABTP-REQ-F-174, ABTP-REQ-F-175_
  - _Rules: ABTP-BR-196, ABTP-BR-197, ABTP-BR-198, ABTP-BR-199_
  - _After: ABTP-C21-T2, ABTP-C21-T3, ABTP-C21-T4_
- [ ] ABTP-C21-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C21.json: 14 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-172, ABTP-REQ-F-173, ABTP-REQ-F-174, ABTP-REQ-F-175, ABTP-REQ-F-176, ABTP-REQ-F-177, ABTP-REQ-F-178, ABTP-REQ-F-179_
  - _Criteria: ABTP-C21-AC-01, ABTP-C21-AC-02, ABTP-C21-AC-03, ABTP-C21-AC-04, ABTP-C21-AC-05, ABTP-C21-AC-06, ABTP-C21-AC-07, ABTP-C21-AC-08_
  - _Golden cases: ABTP-C21-GD-01, ABTP-C21-GD-02, ABTP-C21-GD-03, ABTP-C21-GD-04, ABTP-C21-GD-05, ABTP-C21-GD-06, ABTP-C21-GD-07, ABTP-C21-GD-08, ABTP-C21-GD-09, ABTP-C21-GD-10, ABTP-C21-GD-11, ABTP-C21-GD-12, ABTP-C21-GD-13, ABTP-C21-GD-14_
  - _After: ABTP-C21-T1, ABTP-C21-T2, ABTP-C21-T3, ABTP-C21-T4, ABTP-C21-T5_
- [ ] ABTP-C21-T7 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-172, ABTP-REQ-F-173, ABTP-REQ-F-174, ABTP-REQ-F-175, ABTP-REQ-F-176, ABTP-REQ-F-177, ABTP-REQ-F-178, ABTP-REQ-F-179_
  - _After: ABTP-C21-T1, ABTP-C21-T2, ABTP-C21-T3, ABTP-C21-T4, ABTP-C21-T5_

## ABTP-C22 Navigate the account update screen (draft)

**Order of replacement:** 29 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-EDIT.

- [ ] ABTP-C22-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-180, ABTP-REQ-F-181, ABTP-REQ-F-182, ABTP-REQ-F-183, ABTP-REQ-F-184, ABTP-REQ-F-185, ABTP-REQ-F-186, ABTP-REQ-F-187_
- [ ] ABTP-C22-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-181, ABTP-REQ-F-183, ABTP-REQ-F-185, ABTP-REQ-F-187_
  - _Rules: ABTP-BR-205, ABTP-BR-207, ABTP-BR-208, ABTP-BR-210, ABTP-BR-211, ABTP-BR-213_
  - _After: ABTP-C22-T1_
- [ ] ABTP-C22-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-180_
  - _Rules: ABTP-BR-204_
  - _After: ABTP-C22-T1_
- [ ] ABTP-C22-T4 [api] Build the services behind the screens
  - ABTP-BR-206: Model the update screen as a request/response state machine: each submission reads the inputs, runs the checks for the current state, computes the next state and renders the screen; first arrival, exit and post-save submissions are handled before this path.
  - ABTP-BR-211: Enable actions by state: Submit and Exit always, Save only in 'validated awaiting confirmation', Reset only after details are fetched; any other action is handled as Submit. Enforce this on the server, not only by hiding buttons.
  - ABTP-BR-212: Exit ends the edit session's open work and navigates to the calling screen recorded in the session, or to the main menu when none is recorded.
  - _Requirements: ABTP-REQ-F-182, ABTP-REQ-F-186_
  - _Rules: ABTP-BR-206, ABTP-BR-212_
  - _After: ABTP-C22-T1, ABTP-C22-T2, ABTP-C22-T3_
- [ ] ABTP-C22-T5 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - text "Account number": Required: 'No input received'. Must be an 11-digit number that is not all zeros: 'Account Number if supplied must be a 11 digit Non-Zero Number'.
  - button "Load account"
  - message "Status"
  - button "Discard changes"
  - dialog "Save these changes?"
  - message "Save result"
  - _Requirements: ABTP-REQ-F-183, ABTP-REQ-F-184_
  - _Rules: ABTP-BR-207, ABTP-BR-208, ABTP-BR-209_
  - _After: ABTP-C22-T2, ABTP-C22-T3, ABTP-C22-T4_
- [ ] ABTP-C22-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - nav "Main navigation"
  - _Requirements: ABTP-REQ-F-186_
  - _Rules: ABTP-BR-212_
  - _After: ABTP-C22-T2, ABTP-C22-T3, ABTP-C22-T4_
- [ ] ABTP-C22-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 11 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C22.json: 14 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-180, ABTP-REQ-F-181, ABTP-REQ-F-182, ABTP-REQ-F-183, ABTP-REQ-F-184, ABTP-REQ-F-185, ABTP-REQ-F-186, ABTP-REQ-F-187_
  - _Criteria: ABTP-C22-AC-01, ABTP-C22-AC-02, ABTP-C22-AC-03, ABTP-C22-AC-04, ABTP-C22-AC-05, ABTP-C22-AC-06, ABTP-C22-AC-07, ABTP-C22-AC-08, ABTP-C22-AC-09, ABTP-C22-AC-10, ABTP-C22-AC-11_
  - _Golden cases: ABTP-C22-GD-01, ABTP-C22-GD-02, ABTP-C22-GD-03, ABTP-C22-GD-04, ABTP-C22-GD-05, ABTP-C22-GD-06, ABTP-C22-GD-07, ABTP-C22-GD-08, ABTP-C22-GD-09, ABTP-C22-GD-10, ABTP-C22-GD-11, ABTP-C22-GD-12, ABTP-C22-GD-13, ABTP-C22-GD-14_
  - _After: ABTP-C22-T1, ABTP-C22-T2, ABTP-C22-T3, ABTP-C22-T4, ABTP-C22-T5, ABTP-C22-T6_
- [ ] ABTP-C22-T8 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-180, ABTP-REQ-F-181, ABTP-REQ-F-182, ABTP-REQ-F-183, ABTP-REQ-F-184, ABTP-REQ-F-185, ABTP-REQ-F-186, ABTP-REQ-F-187_
  - _After: ABTP-C22-T1, ABTP-C22-T2, ABTP-C22-T3, ABTP-C22-T4, ABTP-C22-T5, ABTP-C22-T6_

## ABTP-C23 Look up an account to view (draft)

**Order of replacement:** 30 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y.

- [ ] ABTP-C23-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-188, ABTP-REQ-F-189, ABTP-REQ-F-190, ABTP-REQ-F-191, ABTP-REQ-F-192, ABTP-REQ-F-193, ABTP-REQ-F-194, ABTP-REQ-F-195, ABTP-REQ-F-196, ABTP-REQ-F-197, ABTP-REQ-F-198_
- [ ] ABTP-C23-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: ABTP-BR-217.
  - _Requirements: ABTP-REQ-F-188, ABTP-REQ-F-190, ABTP-REQ-F-191, ABTP-REQ-F-192, ABTP-REQ-F-194, ABTP-REQ-F-195, ABTP-REQ-F-196, ABTP-REQ-F-189_
  - _Rules: ABTP-BR-214, ABTP-BR-215, ABTP-BR-216, ABTP-BR-217, ABTP-BR-218, ABTP-BR-219, ABTP-BR-220, ABTP-BR-222, ABTP-BR-223, ABTP-BR-224_
  - _After: ABTP-C23-T1_
- [ ] ABTP-C23-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-197, ABTP-REQ-F-198_
  - _Rules: ABTP-BR-225, ABTP-BR-226, ABTP-BR-227_
  - _After: ABTP-C23-T1_
- [ ] ABTP-C23-T4 [api] Build the services behind the screens
  - ABTP-BR-221: A keyed lookup of the card cross-reference by account number (a secondary index on account) that returns the customer id and card number used for the customer lookup.
  - _Requirements: ABTP-REQ-F-193_
  - _Rules: ABTP-BR-221_
  - _After: ABTP-C23-T1, ABTP-C23-T2, ABTP-C23-T3_
- [ ] ABTP-C23-T5 [ui-modernization] Build the screen Account (S-ACCOUNT-VIEW)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-VIEW.
  - text "Account number": Required: 'No input received' (the field is marked in error). Must be an 11-digit number that is not all zeros: 'Account Filter must be a non-zero 11 digit number'.
  - button "Find account"
  - message "Lookup result"
  - _Requirements: ABTP-REQ-F-188, ABTP-REQ-F-189, ABTP-REQ-F-190, ABTP-REQ-F-192, ABTP-REQ-F-193, ABTP-REQ-F-194, ABTP-REQ-F-195, ABTP-REQ-F-196_
  - _Rules: ABTP-BR-214, ABTP-BR-215, ABTP-BR-216, ABTP-BR-217, ABTP-BR-218, ABTP-BR-220, ABTP-BR-221, ABTP-BR-222, ABTP-BR-223, ABTP-BR-224_
  - _After: ABTP-C23-T2, ABTP-C23-T3, ABTP-C23-T4_
- [ ] ABTP-C23-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 15 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C23.json: 16 cases, 13 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-188, ABTP-REQ-F-189, ABTP-REQ-F-190, ABTP-REQ-F-191, ABTP-REQ-F-192, ABTP-REQ-F-193, ABTP-REQ-F-194, ABTP-REQ-F-195, ABTP-REQ-F-196, ABTP-REQ-F-197, ABTP-REQ-F-198_
  - _Criteria: ABTP-C23-AC-01, ABTP-C23-AC-02, ABTP-C23-AC-03, ABTP-C23-AC-04, ABTP-C23-AC-05, ABTP-C23-AC-06, ABTP-C23-AC-07, ABTP-C23-AC-08, ABTP-C23-AC-09, ABTP-C23-AC-10, ABTP-C23-AC-11, ABTP-C23-AC-12, ABTP-C23-AC-13, ABTP-C23-AC-14, ABTP-C23-AC-15_
  - _Golden cases: ABTP-C23-GD-01, ABTP-C23-GD-02, ABTP-C23-GD-03, ABTP-C23-GD-04, ABTP-C23-GD-05, ABTP-C23-GD-06, ABTP-C23-GD-07, ABTP-C23-GD-08, ABTP-C23-GD-09, ABTP-C23-GD-10, ABTP-C23-GD-11, ABTP-C23-GD-12, ABTP-C23-GD-13, ABTP-C23-GD-14, ABTP-C23-GD-15, ABTP-C23-GD-16_
  - _After: ABTP-C23-T1, ABTP-C23-T2, ABTP-C23-T3, ABTP-C23-T4, ABTP-C23-T5_
- [ ] ABTP-C23-T7 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-188, ABTP-REQ-F-189, ABTP-REQ-F-190, ABTP-REQ-F-191, ABTP-REQ-F-192, ABTP-REQ-F-193, ABTP-REQ-F-194, ABTP-REQ-F-195, ABTP-REQ-F-196, ABTP-REQ-F-197, ABTP-REQ-F-198_
  - _After: ABTP-C23-T1, ABTP-C23-T2, ABTP-C23-T3, ABTP-C23-T4, ABTP-C23-T5_

## TIRC-C08 Identify the account and card for a new transaction (draft)

**Order of replacement:** 31 of 144, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y, CVACT03Y.

- [ ] TIRC-C08-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y.
  - _Requirements: TIRC-REQ-F-089, TIRC-REQ-F-090, TIRC-REQ-F-091, TIRC-REQ-F-092, TIRC-REQ-F-093, TIRC-REQ-F-094, TIRC-REQ-F-095, TIRC-REQ-F-096_
- [ ] TIRC-C08-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TIRC-REQ-F-089, TIRC-REQ-F-090, TIRC-REQ-F-091, TIRC-REQ-F-092, TIRC-REQ-F-093, TIRC-REQ-F-094, TIRC-REQ-F-095_
  - _Rules: TIRC-BR-088, TIRC-BR-089, TIRC-BR-090, TIRC-BR-091, TIRC-BR-092, TIRC-BR-093, TIRC-BR-094_
  - _After: TIRC-C08-T1_
- [ ] TIRC-C08-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TIRC-REQ-F-096_
  - _Rules: TIRC-BR-095_
  - _After: TIRC-C08-T1_
- [ ] TIRC-C08-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TIRC-REQ-F-089, TIRC-REQ-F-090, TIRC-REQ-F-091, TIRC-REQ-F-092, TIRC-REQ-F-093, TIRC-REQ-F-094, TIRC-REQ-F-095, TIRC-REQ-F-096_
  - _Rules: TIRC-BR-088, TIRC-BR-089, TIRC-BR-090, TIRC-BR-091, TIRC-BR-092, TIRC-BR-093, TIRC-BR-094, TIRC-BR-095_
  - _After: TIRC-C08-T1, TIRC-C08-T2, TIRC-C08-T3_
- [ ] TIRC-C08-T5 [ui-modernization] Build the screen Add transaction (S-TRANSACTION-ADD)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-ADD.
  - text "Account ID": Enter an account ID or a card number: 'Account or Card Number must be entered...'. Digits only: 'Account ID must be Numeric...'. Must exist: 'Account ID NOT found...'
  - text "Card number": Digits only: 'Card Number must be Numeric...'. Must exist: 'Card Number NOT found...'
  - _Requirements: TIRC-REQ-F-089, TIRC-REQ-F-090, TIRC-REQ-F-091, TIRC-REQ-F-092, TIRC-REQ-F-093, TIRC-REQ-F-095_
  - _Rules: TIRC-BR-088, TIRC-BR-089, TIRC-BR-090, TIRC-BR-091, TIRC-BR-092, TIRC-BR-094_
  - _After: TIRC-C08-T2, TIRC-C08-T3, TIRC-C08-T4_
- [ ] TIRC-C08-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C08.json: 17 cases, 13 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-089, TIRC-REQ-F-090, TIRC-REQ-F-091, TIRC-REQ-F-092, TIRC-REQ-F-093, TIRC-REQ-F-094, TIRC-REQ-F-095, TIRC-REQ-F-096_
  - _Criteria: TIRC-C08-AC-01, TIRC-C08-AC-02, TIRC-C08-AC-03, TIRC-C08-AC-04, TIRC-C08-AC-05, TIRC-C08-AC-06, TIRC-C08-AC-07, TIRC-C08-AC-08, TIRC-C08-AC-09, TIRC-C08-AC-10_
  - _Golden cases: TIRC-C08-GD-01, TIRC-C08-GD-02, TIRC-C08-GD-03, TIRC-C08-GD-04, TIRC-C08-GD-05, TIRC-C08-GD-06, TIRC-C08-GD-07, TIRC-C08-GD-08, TIRC-C08-GD-09, TIRC-C08-GD-10, TIRC-C08-GD-11, TIRC-C08-GD-12, TIRC-C08-GD-13, TIRC-C08-GD-14, TIRC-C08-GD-15, TIRC-C08-GD-16, TIRC-C08-GD-17_
  - _After: TIRC-C08-T1, TIRC-C08-T2, TIRC-C08-T3, TIRC-C08-T4, TIRC-C08-T5_
- [ ] TIRC-C08-T7 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: TIRC-REQ-F-089, TIRC-REQ-F-090, TIRC-REQ-F-091, TIRC-REQ-F-092, TIRC-REQ-F-093, TIRC-REQ-F-094, TIRC-REQ-F-095, TIRC-REQ-F-096_
  - _After: TIRC-C08-T1, TIRC-C08-T2, TIRC-C08-T3, TIRC-C08-T4, TIRC-C08-T5_

## CADFM-C04 Process authorization request messages from the queue (draft)

**Order of replacement:** 32 of 144, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Validate customer date of birth: they share CVACT01Y, CVACT03Y, CVCUS01Y.

- [ ] CADFM-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
  - _Requirements: CADFM-REQ-F-023, CADFM-REQ-F-024, CADFM-REQ-F-025_
- [ ] CADFM-C04-T2 [api] Build the services behind the screens
  - CADFM-BR-022: Define the authorization request as a message contract with the 18 named fields in fixed order and a numeric amount; parse and validate it at the channel adapter before the decision.
  - CADFM-BR-023: A message consumer that takes one request per transaction and acknowledges it after commit, with a configurable per-invocation cap (501 today) so remaining messages stay on the request queue.
  - CADFM-BR-024: The consumer polls with a 5-second receive timeout and ends its run when the timeout expires with no message.
  - _Requirements: CADFM-REQ-F-023, CADFM-REQ-F-024, CADFM-REQ-F-025_
  - _Rules: CADFM-BR-022, CADFM-BR-023, CADFM-BR-024_
  - _After: CADFM-C04-T1_
- [ ] CADFM-C04-T3 [test-generation] Write a test for every acceptance criterion
  - 4 acceptance criteria, each a test named by its ID.
  - _Requirements: CADFM-REQ-F-023, CADFM-REQ-F-024, CADFM-REQ-F-025_
  - _Criteria: CADFM-C04-AC-01, CADFM-C04-AC-02, CADFM-C04-AC-03, CADFM-C04-AC-04_
  - _After: CADFM-C04-T1, CADFM-C04-T2_
- [ ] CADFM-C04-T4 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CADFM-REQ-F-023, CADFM-REQ-F-024, CADFM-REQ-F-025_
  - _After: CADFM-C04-T1, CADFM-C04-T2_

## CADFM-C10 Record each authorization as pending (draft)

**Order of replacement:** 33 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk. Follows Validate customer date of birth: they share CVACT01Y, CVACT03Y, CVCUS01Y.

- [ ] CADFM-C10-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
  - _Requirements: CADFM-REQ-F-070, CADFM-REQ-F-071, CADFM-REQ-F-072, CADFM-REQ-N-002, CADFM-REQ-F-073_
- [ ] CADFM-C10-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CADFM-REQ-F-070, CADFM-REQ-F-071, CADFM-REQ-F-072_
  - _Rules: CADFM-BR-068, CADFM-BR-069_
  - _After: CADFM-C10-T1_
- [ ] CADFM-C10-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CADFM-REQ-F-073_
  - _Rules: CADFM-BR-071_
  - _After: CADFM-C10-T1_
- [ ] CADFM-C10-T4 [api] Build the services behind the screens
  - CADFM-BR-070: Store the authorization timestamp to the millisecond and index pending authorizations by account and timestamp descending; the inverted date/time key need not be reproduced.
  - _Requirements: CADFM-REQ-N-002_
  - _Rules: CADFM-BR-070_
  - _After: CADFM-C10-T1, CADFM-C10-T2, CADFM-C10-T3_
- [ ] CADFM-C10-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C10.json: 4 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CADFM-REQ-F-070, CADFM-REQ-F-071, CADFM-REQ-F-072, CADFM-REQ-N-002, CADFM-REQ-F-073_
  - _Criteria: CADFM-C10-AC-01, CADFM-C10-AC-02, CADFM-C10-AC-03, CADFM-C10-AC-04, CADFM-C10-AC-05_
  - _Golden cases: CADFM-C10-GD-01, CADFM-C10-GD-02, CADFM-C10-GD-03, CADFM-C10-GD-04_
  - _After: CADFM-C10-T1, CADFM-C10-T2, CADFM-C10-T3, CADFM-C10-T4_
- [ ] CADFM-C10-T6 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CADFM-REQ-F-070, CADFM-REQ-F-071, CADFM-REQ-F-072, CADFM-REQ-N-002, CADFM-REQ-F-073_
  - _After: CADFM-C10-T1, CADFM-C10-T2, CADFM-C10-T3, CADFM-C10-T4_

## CADFM-C14 Mark or clear fraud on an authorization (draft)

**Order of replacement:** 34 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.

- [ ] CADFM-C14-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.
  - _Requirements: CADFM-REQ-F-114, CADFM-REQ-F-115, CADFM-REQ-F-116, CADFM-REQ-F-117, CADFM-REQ-F-118, CADFM-REQ-F-119, CADFM-REQ-F-120_
- [ ] CADFM-C14-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CADFM-REQ-F-114, CADFM-REQ-F-115, CADFM-REQ-F-116, CADFM-REQ-F-118, CADFM-REQ-F-117_
  - _Rules: CADFM-BR-116, CADFM-BR-117, CADFM-BR-118, CADFM-BR-119_
  - _After: CADFM-C14-T1_
- [ ] CADFM-C14-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CADFM-REQ-F-119, CADFM-REQ-F-120_
  - _Rules: CADFM-BR-120_
  - _After: CADFM-C14-T1_
- [ ] CADFM-C14-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CADFM-REQ-F-114, CADFM-REQ-F-115, CADFM-REQ-F-116, CADFM-REQ-F-117, CADFM-REQ-F-118, CADFM-REQ-F-119, CADFM-REQ-F-120_
  - _Rules: CADFM-BR-116, CADFM-BR-117, CADFM-BR-118, CADFM-BR-119, CADFM-BR-120_
  - _After: CADFM-C14-T1, CADFM-C14-T2, CADFM-C14-T3_
- [ ] CADFM-C14-T5 [ui-modernization] Build the screen Authorization details (S-AUTH-DETAIL)
  - To the prototype: ui-reference/index.html#/S-AUTH-DETAIL.
  - button "Mark as fraud / Remove fraud mark"
  - dialog "Confirm fraud change"
  - message "Fraud change result"
  - _Requirements: CADFM-REQ-F-114, CADFM-REQ-F-115, CADFM-REQ-F-116, CADFM-REQ-F-117, CADFM-REQ-F-118, CADFM-REQ-F-119, CADFM-REQ-F-120_
  - _Rules: CADFM-BR-116, CADFM-BR-117, CADFM-BR-118, CADFM-BR-119, CADFM-BR-120_
  - _After: CADFM-C14-T2, CADFM-C14-T3, CADFM-C14-T4_
- [ ] CADFM-C14-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C14.json: 12 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CADFM-REQ-F-114, CADFM-REQ-F-115, CADFM-REQ-F-116, CADFM-REQ-F-117, CADFM-REQ-F-118, CADFM-REQ-F-119, CADFM-REQ-F-120_
  - _Criteria: CADFM-C14-AC-01, CADFM-C14-AC-02, CADFM-C14-AC-03, CADFM-C14-AC-04, CADFM-C14-AC-05, CADFM-C14-AC-06, CADFM-C14-AC-07, CADFM-C14-AC-08, CADFM-C14-AC-09_
  - _Golden cases: CADFM-C14-GD-01, CADFM-C14-GD-02, CADFM-C14-GD-03, CADFM-C14-GD-04, CADFM-C14-GD-05, CADFM-C14-GD-06, CADFM-C14-GD-07, CADFM-C14-GD-08, CADFM-C14-GD-09, CADFM-C14-GD-10, CADFM-C14-GD-11, CADFM-C14-GD-12_
  - _After: CADFM-C14-T1, CADFM-C14-T2, CADFM-C14-T3, CADFM-C14-T4, CADFM-C14-T5_
- [ ] CADFM-C14-T7 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CADFM-REQ-F-114, CADFM-REQ-F-115, CADFM-REQ-F-116, CADFM-REQ-F-117, CADFM-REQ-F-118, CADFM-REQ-F-119, CADFM-REQ-F-120_
  - _After: CADFM-C14-T1, CADFM-C14-T2, CADFM-C14-T3, CADFM-C14-T4, CADFM-C14-T5_

## CADFM-C15 Step through an account's authorizations (draft)

**Order of replacement:** 35 of 144, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.

- [ ] CADFM-C15-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.
  - _Requirements: CADFM-REQ-F-121, CADFM-REQ-F-122, CADFM-REQ-F-123_
- [ ] CADFM-C15-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CADFM-REQ-F-123_
  - _Rules: CADFM-BR-123_
  - _After: CADFM-C15-T1_
- [ ] CADFM-C15-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CADFM-REQ-F-123_
  - _Rules: CADFM-BR-123_
  - _After: CADFM-C15-T1, CADFM-C15-T2_
- [ ] CADFM-C15-T4 [ui-modernization] Build the screen Authorization details (S-AUTH-DETAIL)
  - To the prototype: ui-reference/index.html#/S-AUTH-DETAIL.
  - message "Status message": Unsupported key (anything other than Refresh, Back, Mark/Remove fraud or Next authorization): the selected authorization is reloaded, the invalid-key message is shown and the screen redisplayed. No account or no authorization selected: details stay blank and nothing is read. Read errors: ' System error while reading Auth Summary: Code:<code>', ' System error while reading Auth Details: Code:<code>', ' System error while reading next Auth: Code:<code>'.
  - button "Next authorization": When there is none: 'Already at the last Authorization...' and the current authorization stays shown
  - _Requirements: CADFM-REQ-F-121, CADFM-REQ-F-122, CADFM-REQ-F-123_
  - _Rules: CADFM-BR-121, CADFM-BR-122, CADFM-BR-123_
  - _After: CADFM-C15-T2, CADFM-C15-T3_
- [ ] CADFM-C15-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 1 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C15.json: 3 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CADFM-REQ-F-121, CADFM-REQ-F-122, CADFM-REQ-F-123_
  - _Criteria: CADFM-C15-AC-01_
  - _Golden cases: CADFM-C15-GD-01, CADFM-C15-GD-02, CADFM-C15-GD-03_
  - _After: CADFM-C15-T1, CADFM-C15-T2, CADFM-C15-T3, CADFM-C15-T4_
- [ ] CADFM-C15-T6 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CADFM-REQ-F-121, CADFM-REQ-F-122, CADFM-REQ-F-123_
  - _After: CADFM-C15-T1, CADFM-C15-T2, CADFM-C15-T3, CADFM-C15-T4_

## CADFM-C16 Mark or unmark an authorization as fraud (draft)

**Order of replacement:** 36 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, personal data, record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.

- [ ] CADFM-C16-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): AUTHFRDS (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.
  - _Requirements: CADFM-REQ-F-124, CADFM-REQ-F-125, CADFM-REQ-F-126, CADFM-REQ-F-127, CADFM-REQ-F-128_
- [ ] CADFM-C16-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CADFM-REQ-F-124, CADFM-REQ-F-125_
  - _Rules: CADFM-BR-124, CADFM-BR-125, CADFM-BR-126_
  - _After: CADFM-C16-T1_
- [ ] CADFM-C16-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CADFM-REQ-F-126, CADFM-REQ-F-127, CADFM-REQ-F-128_
  - _Rules: CADFM-BR-127, CADFM-BR-128, CADFM-BR-129, CADFM-BR-130, CADFM-BR-131, CADFM-BR-132_
  - _After: CADFM-C16-T1_
- [ ] CADFM-C16-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CADFM-REQ-F-124, CADFM-REQ-F-125, CADFM-REQ-F-126, CADFM-REQ-F-127, CADFM-REQ-F-128_
  - _Rules: CADFM-BR-124, CADFM-BR-125, CADFM-BR-126, CADFM-BR-127, CADFM-BR-128, CADFM-BR-129, CADFM-BR-130, CADFM-BR-131, CADFM-BR-132_
  - _After: CADFM-C16-T1, CADFM-C16-T2, CADFM-C16-T3_
- [ ] CADFM-C16-T5 [ui-modernization] Build the screen Authorization details (S-AUTH-DETAIL)
  - To the prototype: ui-reference/index.html#/S-AUTH-DETAIL.
  - button "Mark as fraud / Remove fraud mark"
  - dialog "Confirm fraud change"
  - message "Fraud change result"
  - _Requirements: CADFM-REQ-F-124, CADFM-REQ-F-125, CADFM-REQ-F-126, CADFM-REQ-F-127, CADFM-REQ-F-128_
  - _Rules: CADFM-BR-124, CADFM-BR-125, CADFM-BR-126, CADFM-BR-127, CADFM-BR-128, CADFM-BR-129, CADFM-BR-130, CADFM-BR-131, CADFM-BR-132_
  - _After: CADFM-C16-T2, CADFM-C16-T3, CADFM-C16-T4_
- [ ] CADFM-C16-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C16.json: 9 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CADFM-REQ-F-124, CADFM-REQ-F-125, CADFM-REQ-F-126, CADFM-REQ-F-127, CADFM-REQ-F-128_
  - _Criteria: CADFM-C16-AC-01, CADFM-C16-AC-02, CADFM-C16-AC-03, CADFM-C16-AC-04, CADFM-C16-AC-05, CADFM-C16-AC-06, CADFM-C16-AC-07, CADFM-C16-AC-08_
  - _Golden cases: CADFM-C16-GD-01, CADFM-C16-GD-02, CADFM-C16-GD-03, CADFM-C16-GD-04, CADFM-C16-GD-05, CADFM-C16-GD-06, CADFM-C16-GD-07, CADFM-C16-GD-08, CADFM-C16-GD-09_
  - _After: CADFM-C16-T1, CADFM-C16-T2, CADFM-C16-T3, CADFM-C16-T4, CADFM-C16-T5_
- [ ] CADFM-C16-T7 [compliance] Review the handling of card data, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CADFM-REQ-F-124, CADFM-REQ-F-125, CADFM-REQ-F-126, CADFM-REQ-F-127, CADFM-REQ-F-128_
  - _After: CADFM-C16-T1, CADFM-C16-T2, CADFM-C16-T3, CADFM-C16-T4, CADFM-C16-T5_

## CCRM-C02 Page through the card list (draft)

**Order of replacement:** 37 of 144, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] CCRM-C02-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
  - _Requirements: CCRM-REQ-F-023, CCRM-REQ-F-024, CCRM-REQ-F-025, CCRM-REQ-F-026, CCRM-REQ-F-027, CCRM-REQ-F-028, CCRM-REQ-F-029, CCRM-REQ-F-030, CCRM-REQ-F-031, CCRM-REQ-F-032, CCRM-REQ-F-033, CCRM-REQ-F-034_
- [ ] CCRM-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-024, CCRM-REQ-F-030_
  - _Rules: CCRM-BR-025, CCRM-BR-031_
  - _After: CCRM-C02-T1_
- [ ] CCRM-C02-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-025, CCRM-REQ-F-026, CCRM-REQ-F-027_
  - _Rules: CCRM-BR-026, CCRM-BR-027, CCRM-BR-028_
  - _After: CCRM-C02-T1_
- [ ] CCRM-C02-T4 [api] Build the services behind the screens
  - CCRM-BR-030: Page backward with a keyset query: read cards whose number is below the current page's first card, in descending card number order, applying the filters, until 7 match. Show them in ascending order. Remember the current page's first card as the start of the next page and mark that a next page exists.
  - CCRM-BR-036: Keep a per-session 'last page shown' flag. Every request other than next page sets it to false, so the two-step end-of-list warning starts over.
  - CCRM-BR-037: This is the same reset as the 'last page shown' flag: clear it on every list action except next page. One flag in the browse session serves both rules.
  - _Requirements: CCRM-REQ-F-029, CCRM-REQ-F-034_
  - _Rules: CCRM-BR-030, CCRM-BR-036, CCRM-BR-037_
  - _After: CCRM-C02-T1, CCRM-C02-T2, CCRM-C02-T3_
- [ ] CCRM-C02-T5 [ui-modernization] Build the screen Credit cards (S-CARD-LIST)
  - To the prototype: ui-reference/index.html#/S-CARD-LIST.
  - table "Cards"
  - message "List status"
  - _Requirements: CCRM-REQ-F-023, CCRM-REQ-F-024, CCRM-REQ-F-025, CCRM-REQ-F-026, CCRM-REQ-F-027, CCRM-REQ-F-028, CCRM-REQ-F-029, CCRM-REQ-F-030, CCRM-REQ-F-034, CCRM-REQ-F-031, CCRM-REQ-F-032, CCRM-REQ-F-033_
  - _Rules: CCRM-BR-024, CCRM-BR-025, CCRM-BR-026, CCRM-BR-027, CCRM-BR-028, CCRM-BR-029, CCRM-BR-030, CCRM-BR-031, CCRM-BR-032, CCRM-BR-033, CCRM-BR-034, CCRM-BR-035, CCRM-BR-036, CCRM-BR-037_
  - _After: CCRM-C02-T2, CCRM-C02-T3, CCRM-C02-T4_
- [ ] CCRM-C02-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C02.json: 10 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-023, CCRM-REQ-F-024, CCRM-REQ-F-025, CCRM-REQ-F-026, CCRM-REQ-F-027, CCRM-REQ-F-028, CCRM-REQ-F-029, CCRM-REQ-F-030, CCRM-REQ-F-031, CCRM-REQ-F-032, CCRM-REQ-F-033, CCRM-REQ-F-034_
  - _Criteria: CCRM-C02-AC-01, CCRM-C02-AC-02, CCRM-C02-AC-03, CCRM-C02-AC-04, CCRM-C02-AC-05, CCRM-C02-AC-06, CCRM-C02-AC-07, CCRM-C02-AC-08, CCRM-C02-AC-09_
  - _Golden cases: CCRM-C02-GD-01, CCRM-C02-GD-02, CCRM-C02-GD-03, CCRM-C02-GD-04, CCRM-C02-GD-05, CCRM-C02-GD-06, CCRM-C02-GD-07, CCRM-C02-GD-08, CCRM-C02-GD-09, CCRM-C02-GD-10_
  - _After: CCRM-C02-T1, CCRM-C02-T2, CCRM-C02-T3, CCRM-C02-T4, CCRM-C02-T5_
- [ ] CCRM-C02-T7 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-023, CCRM-REQ-F-024, CCRM-REQ-F-025, CCRM-REQ-F-026, CCRM-REQ-F-027, CCRM-REQ-F-028, CCRM-REQ-F-029, CCRM-REQ-F-030, CCRM-REQ-F-031, CCRM-REQ-F-032, CCRM-REQ-F-033, CCRM-REQ-F-034_
  - _After: CCRM-C02-T1, CCRM-C02-T2, CCRM-C02-T3, CCRM-C02-T4, CCRM-C02-T5_

## CCRM-C03 Select a card to view or update (draft)

**Order of replacement:** 38 of 144, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] CCRM-C03-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
  - _Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037, CCRM-REQ-F-038, CCRM-REQ-F-039, CCRM-REQ-F-040, CCRM-REQ-F-041_
- [ ] CCRM-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037, CCRM-REQ-F-038, CCRM-REQ-F-040_
  - _Rules: CCRM-BR-038, CCRM-BR-039, CCRM-BR-040, CCRM-BR-041, CCRM-BR-042, CCRM-BR-044_
  - _After: CCRM-C03-T1_
- [ ] CCRM-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-039_
  - _Rules: CCRM-BR-043_
  - _After: CCRM-C03-T1_
- [ ] CCRM-C03-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037, CCRM-REQ-F-038, CCRM-REQ-F-039, CCRM-REQ-F-040_
  - _Rules: CCRM-BR-038, CCRM-BR-039, CCRM-BR-040, CCRM-BR-041, CCRM-BR-042, CCRM-BR-043, CCRM-BR-044_
  - _After: CCRM-C03-T1, CCRM-C03-T2, CCRM-C03-T3_
- [ ] CCRM-C03-T5 [ui-modernization] Build the screen Credit cards (S-CARD-LIST)
  - To the prototype: ui-reference/index.html#/S-CARD-LIST.
  - button "Apply filter"
  - message "Filter error"
  - button "View"
  - button "Edit"
  - _Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037, CCRM-REQ-F-038, CCRM-REQ-F-039, CCRM-REQ-F-040, CCRM-REQ-F-041_
  - _Rules: CCRM-BR-038, CCRM-BR-039, CCRM-BR-040, CCRM-BR-041, CCRM-BR-042, CCRM-BR-043, CCRM-BR-044, CCRM-BR-045_
  - _After: CCRM-C03-T2, CCRM-C03-T3, CCRM-C03-T4_
- [ ] CCRM-C03-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C03.json: 13 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037, CCRM-REQ-F-038, CCRM-REQ-F-039, CCRM-REQ-F-040, CCRM-REQ-F-041_
  - _Criteria: CCRM-C03-AC-01, CCRM-C03-AC-02, CCRM-C03-AC-03, CCRM-C03-AC-04, CCRM-C03-AC-05, CCRM-C03-AC-06, CCRM-C03-AC-07, CCRM-C03-AC-08_
  - _Golden cases: CCRM-C03-GD-01, CCRM-C03-GD-02, CCRM-C03-GD-03, CCRM-C03-GD-04, CCRM-C03-GD-05, CCRM-C03-GD-06, CCRM-C03-GD-07, CCRM-C03-GD-08, CCRM-C03-GD-09, CCRM-C03-GD-10, CCRM-C03-GD-11, CCRM-C03-GD-12, CCRM-C03-GD-13_
  - _After: CCRM-C03-T1, CCRM-C03-T2, CCRM-C03-T3, CCRM-C03-T4, CCRM-C03-T5_
- [ ] CCRM-C03-T7 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037, CCRM-REQ-F-038, CCRM-REQ-F-039, CCRM-REQ-F-040, CCRM-REQ-F-041_
  - _After: CCRM-C03-T1, CCRM-C03-T2, CCRM-C03-T3, CCRM-C03-T4, CCRM-C03-T5_

## CCRM-C06 View a card's details (draft)

**Order of replacement:** 39 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] CCRM-C06-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-056, CCRM-REQ-F-057, CCRM-REQ-F-058, CCRM-REQ-F-059, CCRM-REQ-F-060, CCRM-REQ-F-061, CCRM-REQ-F-062, CCRM-REQ-F-063, CCRM-REQ-F-064, CCRM-REQ-N-002, CCRM-REQ-F-065, CCRM-REQ-N-003_
- [ ] CCRM-C06-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-056, CCRM-REQ-F-060, CCRM-REQ-F-062_
  - _Rules: CCRM-BR-061, CCRM-BR-065, CCRM-BR-067_
  - _After: CCRM-C06-T1_
- [ ] CCRM-C06-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-063, CCRM-REQ-F-057, CCRM-REQ-F-061_
  - _Rules: CCRM-BR-062, CCRM-BR-066, CCRM-BR-068_
  - _After: CCRM-C06-T1_
- [ ] CCRM-C06-T4 [api] Build the services behind the screens
  - CCRM-BR-064: The detail screen offers only two actions: search (Enter) and exit (PF3/PF15). Map any other key or action the client sends to search rather than rejecting it.
  - CCRM-BR-070: Keep a per-session inquiry state that records whether the detail screen has already been shown. Each response marks it 'already shown', so the next request is handled as a re-entry, not a first entry. A request with no such state, and not an exit, ends with 'UNEXPECTED DATA SCENARIO'.
  - CCRM-BR-072: On exit, pass a navigation context to the destination screen: the origin is the card detail inquiry, the user type is regular user ('U'), and the destination must treat the request as a fresh entry.
  - _Requirements: CCRM-REQ-F-059, CCRM-REQ-N-002, CCRM-REQ-N-003_
  - _Rules: CCRM-BR-064, CCRM-BR-070, CCRM-BR-072_
  - _After: CCRM-C06-T1, CCRM-C06-T2, CCRM-C06-T3_
- [ ] CCRM-C06-T5 [ui-modernization] Build the screen Card details (S-CARD-DETAIL)
  - To the prototype: ui-reference/index.html#/S-CARD-DETAIL.
  - page "Card details"
  - form "Find a card"
  - button "Find card": Both blank, '*' or zero: 'No input received' and no lookup; enter the account number and card number. Card not on file: 'Did not find cards for this search condition', both fields marked invalid; check both numbers.
  - message "Status message"
  - link "Back to card list"
  - _Requirements: CCRM-REQ-F-056, CCRM-REQ-F-057, CCRM-REQ-F-058, CCRM-REQ-F-060, CCRM-REQ-F-061, CCRM-REQ-F-062, CCRM-REQ-F-063, CCRM-REQ-F-064, CCRM-REQ-F-065, CCRM-REQ-N-003_
  - _Rules: CCRM-BR-061, CCRM-BR-062, CCRM-BR-063, CCRM-BR-065, CCRM-BR-066, CCRM-BR-067, CCRM-BR-068, CCRM-BR-069, CCRM-BR-071, CCRM-BR-072_
  - _After: CCRM-C06-T2, CCRM-C06-T3, CCRM-C06-T4_
- [ ] CCRM-C06-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Look up a card"
  - _Requirements: CCRM-REQ-F-057_
  - _Rules: CCRM-BR-062_
  - _After: CCRM-C06-T2, CCRM-C06-T3, CCRM-C06-T4_
- [ ] CCRM-C06-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C06.json: 15 cases, 9 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-056, CCRM-REQ-F-057, CCRM-REQ-F-058, CCRM-REQ-F-059, CCRM-REQ-F-060, CCRM-REQ-F-061, CCRM-REQ-F-062, CCRM-REQ-F-063, CCRM-REQ-F-064, CCRM-REQ-N-002, CCRM-REQ-F-065, CCRM-REQ-N-003_
  - _Criteria: CCRM-C06-AC-01, CCRM-C06-AC-02, CCRM-C06-AC-03, CCRM-C06-AC-04, CCRM-C06-AC-05, CCRM-C06-AC-06, CCRM-C06-AC-07, CCRM-C06-AC-08, CCRM-C06-AC-09, CCRM-C06-AC-10_
  - _Golden cases: CCRM-C06-GD-01, CCRM-C06-GD-02, CCRM-C06-GD-03, CCRM-C06-GD-04, CCRM-C06-GD-05, CCRM-C06-GD-06, CCRM-C06-GD-07, CCRM-C06-GD-08, CCRM-C06-GD-09, CCRM-C06-GD-10, CCRM-C06-GD-11, CCRM-C06-GD-12, CCRM-C06-GD-13, CCRM-C06-GD-14, CCRM-C06-GD-15_
  - _After: CCRM-C06-T1, CCRM-C06-T2, CCRM-C06-T3, CCRM-C06-T4, CCRM-C06-T5, CCRM-C06-T6_
- [ ] CCRM-C06-T8 [compliance] Review the handling of card data, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-056, CCRM-REQ-F-057, CCRM-REQ-F-058, CCRM-REQ-F-059, CCRM-REQ-F-060, CCRM-REQ-F-061, CCRM-REQ-F-062, CCRM-REQ-F-063, CCRM-REQ-F-064, CCRM-REQ-N-002, CCRM-REQ-F-065, CCRM-REQ-N-003_
  - _After: CCRM-C06-T1, CCRM-C06-T2, CCRM-C06-T3, CCRM-C06-T4, CCRM-C06-T5, CCRM-C06-T6_

## CCRM-C07 Find a card to update (draft)

**Order of replacement:** 40 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] CCRM-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-066, CCRM-REQ-F-067, CCRM-REQ-F-068, CCRM-REQ-F-069, CCRM-REQ-F-070, CCRM-REQ-F-071, CCRM-REQ-F-072, CCRM-REQ-F-073, CCRM-REQ-F-074, CCRM-REQ-F-075, CCRM-REQ-F-076, CCRM-REQ-F-077, CCRM-REQ-F-078, CCRM-REQ-F-079_
- [ ] CCRM-C07-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-069, CCRM-REQ-F-071, CCRM-REQ-F-072, CCRM-REQ-F-073, CCRM-REQ-F-074, CCRM-REQ-F-075, CCRM-REQ-F-076, CCRM-REQ-F-078_
  - _Rules: CCRM-BR-077, CCRM-BR-081, CCRM-BR-082, CCRM-BR-083, CCRM-BR-084, CCRM-BR-085, CCRM-BR-086, CCRM-BR-087, CCRM-BR-089_
  - _After: CCRM-C07-T1_
- [ ] CCRM-C07-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-079, CCRM-REQ-F-066, CCRM-REQ-F-067_
  - _Rules: CCRM-BR-073, CCRM-BR-074, CCRM-BR-090_
  - _After: CCRM-C07-T1_
- [ ] CCRM-C07-T4 [api] Build the services behind the screens
  - CCRM-BR-078: Normalise the card number input: '*' or blank becomes 'not supplied'. Otherwise the entered value is both the lookup key and the card number written on save. The card number is not editable as such, so it is effectively the record's key.
  - CCRM-BR-079: Normalise the account number input: '*' or blank becomes 'not supplied' before validation.
  - CCRM-BR-080: Any other account number entered is kept as both the search account and the account number written to the card on save. Hold it in the edit session.
  - CCRM-BR-082: The edit workflow has a 'not yet fetched' state. In that state, validate only the search keys and drop any card field values in the request.
  - CCRM-BR-088: On fetch, keep a snapshot of the card as found in the edit session, for optimistic concurrency at save: name (upper case), expiry year, month and day split from the stored date, active status and CVV. A version column or timestamp can replace the field-by-field comparison as long as it catches the same changes.
  - _Requirements: CCRM-REQ-F-070, CCRM-REQ-F-077_
  - _Rules: CCRM-BR-078, CCRM-BR-079, CCRM-BR-080, CCRM-BR-088_
  - _After: CCRM-C07-T1, CCRM-C07-T2, CCRM-C07-T3_
- [ ] CCRM-C07-T5 [ui-modernization] Build the screen Update card (S-CARD-UPDATE)
  - To the prototype: ui-reference/index.html#/S-CARD-UPDATE.
  - page "Update card"
  - form "Find a card"
  - text "Account number": Required. Blank, '*' or all zeros: 'Account number not provided'. Not an 11-digit number: 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. The field is marked invalid and focused; enter the 11-digit account number.
  - text "Card number": Required. Blank, '*' or all zeros: 'Card number not provided'. Not a 16-digit number: 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'. The field is marked invalid; the summary shows the first failing message, account first; enter the 16-digit card number.
  - button "Find card": Both blank: 'No input received'; enter the account number and card number. Card not on file: 'Did not find cards for this search condition', both fields marked invalid; check both numbers. Read failure: 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>'.
  - form "Card details"
  - button "Discard changes"
  - message "Status message"
  - _Requirements: CCRM-REQ-F-066, CCRM-REQ-F-067, CCRM-REQ-F-068, CCRM-REQ-F-069, CCRM-REQ-F-070, CCRM-REQ-F-071, CCRM-REQ-F-072, CCRM-REQ-F-073, CCRM-REQ-F-074, CCRM-REQ-F-075, CCRM-REQ-F-076, CCRM-REQ-F-077, CCRM-REQ-F-078, CCRM-REQ-F-079_
  - _Rules: CCRM-BR-073, CCRM-BR-074, CCRM-BR-075, CCRM-BR-076, CCRM-BR-077, CCRM-BR-078, CCRM-BR-079, CCRM-BR-080, CCRM-BR-081, CCRM-BR-082, CCRM-BR-083, CCRM-BR-084, CCRM-BR-085, CCRM-BR-086, CCRM-BR-087, CCRM-BR-088, CCRM-BR-089, CCRM-BR-090_
  - _After: CCRM-C07-T2, CCRM-C07-T3, CCRM-C07-T4_
- [ ] CCRM-C07-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Update a card"
  - _Requirements: CCRM-REQ-F-066_
  - _Rules: CCRM-BR-073_
  - _After: CCRM-C07-T2, CCRM-C07-T3, CCRM-C07-T4_
- [ ] CCRM-C07-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 18 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C07.json: 19 cases, 12 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-066, CCRM-REQ-F-067, CCRM-REQ-F-068, CCRM-REQ-F-069, CCRM-REQ-F-070, CCRM-REQ-F-071, CCRM-REQ-F-072, CCRM-REQ-F-073, CCRM-REQ-F-074, CCRM-REQ-F-075, CCRM-REQ-F-076, CCRM-REQ-F-077, CCRM-REQ-F-078, CCRM-REQ-F-079_
  - _Criteria: CCRM-C07-AC-01, CCRM-C07-AC-02, CCRM-C07-AC-03, CCRM-C07-AC-04, CCRM-C07-AC-05, CCRM-C07-AC-06, CCRM-C07-AC-07, CCRM-C07-AC-08, CCRM-C07-AC-09, CCRM-C07-AC-10, CCRM-C07-AC-11, CCRM-C07-AC-12, CCRM-C07-AC-13, CCRM-C07-AC-14, CCRM-C07-AC-15, CCRM-C07-AC-16, CCRM-C07-AC-17, CCRM-C07-AC-18_
  - _Golden cases: CCRM-C07-GD-01, CCRM-C07-GD-02, CCRM-C07-GD-03, CCRM-C07-GD-04, CCRM-C07-GD-05, CCRM-C07-GD-06, CCRM-C07-GD-07, CCRM-C07-GD-08, CCRM-C07-GD-09, CCRM-C07-GD-10, CCRM-C07-GD-11, CCRM-C07-GD-12, CCRM-C07-GD-13, CCRM-C07-GD-14, CCRM-C07-GD-15, CCRM-C07-GD-16, CCRM-C07-GD-17, CCRM-C07-GD-18, CCRM-C07-GD-19_
  - _After: CCRM-C07-T1, CCRM-C07-T2, CCRM-C07-T3, CCRM-C07-T4, CCRM-C07-T5, CCRM-C07-T6_
- [ ] CCRM-C07-T8 [compliance] Review the handling of card data, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-066, CCRM-REQ-F-067, CCRM-REQ-F-068, CCRM-REQ-F-069, CCRM-REQ-F-070, CCRM-REQ-F-071, CCRM-REQ-F-072, CCRM-REQ-F-073, CCRM-REQ-F-074, CCRM-REQ-F-075, CCRM-REQ-F-076, CCRM-REQ-F-077, CCRM-REQ-F-078, CCRM-REQ-F-079_
  - _After: CCRM-C07-T1, CCRM-C07-T2, CCRM-C07-T3, CCRM-C07-T4, CCRM-C07-T5, CCRM-C07-T6_

## CCRM-C08 Change and save a card's details (draft)

**Order of replacement:** 41 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, personal data, record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] CCRM-C08-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-080, CCRM-REQ-F-081, CCRM-REQ-F-082, CCRM-REQ-F-083, CCRM-REQ-F-084, CCRM-REQ-F-085, CCRM-REQ-F-086, CCRM-REQ-F-087, CCRM-REQ-F-088, CCRM-REQ-F-089, CCRM-REQ-F-090, CCRM-REQ-F-091, CCRM-REQ-F-092, CCRM-REQ-F-093, CCRM-REQ-F-094, CCRM-REQ-F-095, CCRM-REQ-F-096_
- [ ] CCRM-C08-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-084, CCRM-REQ-F-085, CCRM-REQ-F-087, CCRM-REQ-F-088, CCRM-REQ-F-091_
  - _Rules: CCRM-BR-100, CCRM-BR-101, CCRM-BR-102, CCRM-BR-104, CCRM-BR-105, CCRM-BR-106, CCRM-BR-107, CCRM-BR-111_
  - _After: CCRM-C08-T1_
- [ ] CCRM-C08-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-089, CCRM-REQ-F-090, CCRM-REQ-F-092, CCRM-REQ-F-093, CCRM-REQ-F-094, CCRM-REQ-F-095, CCRM-REQ-F-096_
  - _Rules: CCRM-BR-108, CCRM-BR-109, CCRM-BR-110, CCRM-BR-112, CCRM-BR-113, CCRM-BR-114, CCRM-BR-115, CCRM-BR-116, CCRM-BR-117_
  - _After: CCRM-C08-T1_
- [ ] CCRM-C08-T4 [api] Build the services behind the screens
  - CCRM-BR-091: Model the edit as an explicit server-side state machine kept in the edit session. States: not fetched, details shown 'S', errors 'E', awaiting confirmation 'N', committed 'C', lock failed 'L', update failed 'F'. Each request that is not exit, first entry or a return from the card list reads the input, applies the transition and returns the screen.
  - CCRM-BR-092: This is the same dispatch: route ordinary submissions to input processing. Completed or failed saves ('C', 'L', 'F') and first entries or PF12 returns from the card list go to their own handlers.
  - CCRM-BR-093: Normalise the active status input: '*' or blank becomes 'not supplied'; otherwise the value is taken as the new status, before validation.
  - CCRM-BR-094: Apply one input-normalisation step to name, status, expiry month and year: '*' or blank becomes 'not supplied', and anything else is the new value.
  - CCRM-BR-095: Normalise the expiry year input: '*' or blank becomes 'not supplied'.
  - CCRM-BR-096: Normalise the expiry month input: '*' or blank becomes 'not supplied'.
  - CCRM-BR-097: Normalise the cardholder name input: '*' or blank becomes 'not supplied'.
  - CCRM-BR-098: Build the new values from the current request only. Never merge them with the previous request's values. The expiry day is not taken from user input.
  - CCRM-BR-099: Take the expiry day from the fetched snapshot on the server, not from a hidden form field, so a client can never change it.
  - CCRM-BR-103: In the 'awaiting confirmation' and 'committed' states, skip field validation and treat the held values as valid.
  - _Requirements: CCRM-REQ-F-080, CCRM-REQ-F-081, CCRM-REQ-F-082, CCRM-REQ-F-083, CCRM-REQ-F-086_
  - _Rules: CCRM-BR-091, CCRM-BR-092, CCRM-BR-093, CCRM-BR-094, CCRM-BR-095, CCRM-BR-096, CCRM-BR-097, CCRM-BR-098, CCRM-BR-099, CCRM-BR-103_
  - _After: CCRM-C08-T1, CCRM-C08-T2, CCRM-C08-T3_
- [ ] CCRM-C08-T5 [ui-modernization] Build the screen Update card (S-CARD-UPDATE)
  - To the prototype: ui-reference/index.html#/S-CARD-UPDATE.
  - form "Card details"
  - radio "Card status": One must be chosen: 'Card Active Status must be Y or N'; choose Active or Inactive.
  - button "Review changes": Shows the first failing field's message in the order name, active status, expiry month, expiry year, while marking every failing field.
  - button "Save changes"
  - message "Status message"
  - _Requirements: CCRM-REQ-F-081, CCRM-REQ-F-082, CCRM-REQ-F-083, CCRM-REQ-F-084, CCRM-REQ-F-085, CCRM-REQ-F-086, CCRM-REQ-F-087, CCRM-REQ-F-088, CCRM-REQ-F-089, CCRM-REQ-F-090, CCRM-REQ-F-091, CCRM-REQ-F-092, CCRM-REQ-F-093, CCRM-REQ-F-094, CCRM-REQ-F-095, CCRM-REQ-F-096_
  - _Rules: CCRM-BR-093, CCRM-BR-094, CCRM-BR-095, CCRM-BR-096, CCRM-BR-097, CCRM-BR-098, CCRM-BR-099, CCRM-BR-100, CCRM-BR-101, CCRM-BR-102, CCRM-BR-103, CCRM-BR-104, CCRM-BR-105, CCRM-BR-106, CCRM-BR-107, CCRM-BR-108, CCRM-BR-109, CCRM-BR-110, CCRM-BR-111, CCRM-BR-112, CCRM-BR-113, CCRM-BR-114, CCRM-BR-115, CCRM-BR-116, CCRM-BR-117_
  - _After: CCRM-C08-T2, CCRM-C08-T3, CCRM-C08-T4_
- [ ] CCRM-C08-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 37 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C08.json: 28 cases, 16 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-080, CCRM-REQ-F-081, CCRM-REQ-F-082, CCRM-REQ-F-083, CCRM-REQ-F-084, CCRM-REQ-F-085, CCRM-REQ-F-086, CCRM-REQ-F-087, CCRM-REQ-F-088, CCRM-REQ-F-089, CCRM-REQ-F-090, CCRM-REQ-F-091, CCRM-REQ-F-092, CCRM-REQ-F-093, CCRM-REQ-F-094, CCRM-REQ-F-095, CCRM-REQ-F-096_
  - _Criteria: CCRM-C08-AC-01, CCRM-C08-AC-02, CCRM-C08-AC-03, CCRM-C08-AC-04, CCRM-C08-AC-05, CCRM-C08-AC-06, CCRM-C08-AC-07, CCRM-C08-AC-08, CCRM-C08-AC-09, CCRM-C08-AC-10, CCRM-C08-AC-11, CCRM-C08-AC-12, CCRM-C08-AC-13, CCRM-C08-AC-14, CCRM-C08-AC-15, CCRM-C08-AC-16, CCRM-C08-AC-17, CCRM-C08-AC-18, CCRM-C08-AC-19, CCRM-C08-AC-20, CCRM-C08-AC-21, CCRM-C08-AC-22, CCRM-C08-AC-23, CCRM-C08-AC-24, CCRM-C08-AC-25, CCRM-C08-AC-26, CCRM-C08-AC-27, CCRM-C08-AC-28, CCRM-C08-AC-29, CCRM-C08-AC-30, CCRM-C08-AC-31, CCRM-C08-AC-32, CCRM-C08-AC-33, CCRM-C08-AC-34, CCRM-C08-AC-35, CCRM-C08-AC-36, CCRM-C08-AC-37_
  - _Golden cases: CCRM-C08-GD-01, CCRM-C08-GD-02, CCRM-C08-GD-03, CCRM-C08-GD-04, CCRM-C08-GD-05, CCRM-C08-GD-06, CCRM-C08-GD-07, CCRM-C08-GD-08, CCRM-C08-GD-09, CCRM-C08-GD-10, CCRM-C08-GD-11, CCRM-C08-GD-12, CCRM-C08-GD-13, CCRM-C08-GD-14, CCRM-C08-GD-15, CCRM-C08-GD-16, CCRM-C08-GD-17, CCRM-C08-GD-18, CCRM-C08-GD-19, CCRM-C08-GD-20, CCRM-C08-GD-21, CCRM-C08-GD-22, CCRM-C08-GD-23, CCRM-C08-GD-24, CCRM-C08-GD-25, CCRM-C08-GD-26, CCRM-C08-GD-27, CCRM-C08-GD-28_
  - _After: CCRM-C08-T1, CCRM-C08-T2, CCRM-C08-T3, CCRM-C08-T4, CCRM-C08-T5_
- [ ] CCRM-C08-T7 [compliance] Review the handling of card data, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-080, CCRM-REQ-F-081, CCRM-REQ-F-082, CCRM-REQ-F-083, CCRM-REQ-F-084, CCRM-REQ-F-085, CCRM-REQ-F-086, CCRM-REQ-F-087, CCRM-REQ-F-088, CCRM-REQ-F-089, CCRM-REQ-F-090, CCRM-REQ-F-091, CCRM-REQ-F-092, CCRM-REQ-F-093, CCRM-REQ-F-094, CCRM-REQ-F-095, CCRM-REQ-F-096_
  - _After: CCRM-C08-T1, CCRM-C08-T2, CCRM-C08-T3, CCRM-C08-T4, CCRM-C08-T5_

## CCRM-C09 Leave the card update screen (draft)

**Order of replacement:** 42 of 144, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] CCRM-C09-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-097, CCRM-REQ-F-098, CCRM-REQ-F-099_
- [ ] CCRM-C09-T2 [api] Build the services behind the screens
  - CCRM-BR-120: When navigating back to the card list, remove the selected account and card number from the navigation context passed to it.
  - _Requirements: CCRM-REQ-F-099_
  - _Rules: CCRM-BR-120_
  - _After: CCRM-C09-T1_
- [ ] CCRM-C09-T3 [ui-modernization] Build the screen Update card (S-CARD-UPDATE)
  - To the prototype: ui-reference/index.html#/S-CARD-UPDATE.
  - link "Back to card list"
  - _Requirements: CCRM-REQ-F-097, CCRM-REQ-F-098, CCRM-REQ-F-099_
  - _Rules: CCRM-BR-118, CCRM-BR-119, CCRM-BR-120_
  - _After: CCRM-C09-T2_
- [ ] CCRM-C09-T4 [test-generation] Write a test for every acceptance criterion
  - 1 acceptance criteria, each a test named by its ID.
  - _Requirements: CCRM-REQ-F-097, CCRM-REQ-F-098, CCRM-REQ-F-099_
  - _Criteria: CCRM-C09-AC-01_
  - _After: CCRM-C09-T1, CCRM-C09-T2, CCRM-C09-T3_
- [ ] CCRM-C09-T5 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-097, CCRM-REQ-F-098, CCRM-REQ-F-099_
  - _After: CCRM-C09-T1, CCRM-C09-T2, CCRM-C09-T3_

## CCRM-C10 Find a card to update (draft)

**Order of replacement:** 43 of 144, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] CCRM-C10-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103_
- [ ] CCRM-C10-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103_
  - _Rules: CCRM-BR-121, CCRM-BR-122, CCRM-BR-123, CCRM-BR-124_
  - _After: CCRM-C10-T1_
- [ ] CCRM-C10-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103_
  - _Rules: CCRM-BR-121, CCRM-BR-122, CCRM-BR-123, CCRM-BR-124_
  - _After: CCRM-C10-T1, CCRM-C10-T2_
- [ ] CCRM-C10-T4 [ui-modernization] Build the screen Update card (S-CARD-UPDATE)
  - To the prototype: ui-reference/index.html#/S-CARD-UPDATE.
  - form "Find a card"
  - text "Card number": Required. Blank, '*' or all zeros: 'Card number not provided'. Not a 16-digit number: 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'. The field is marked invalid; the summary shows the first failing message, account first; enter the 16-digit card number.
  - button "Find card": Both blank: 'No input received'; enter the account number and card number. Card not on file: 'Did not find cards for this search condition', both fields marked invalid; check both numbers. Read failure: 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>'.
  - button "Discard changes"
  - _Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103_
  - _Rules: CCRM-BR-121, CCRM-BR-122, CCRM-BR-123, CCRM-BR-124_
  - _After: CCRM-C10-T2, CCRM-C10-T3_
- [ ] CCRM-C10-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C10.json: 6 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103_
  - _Criteria: CCRM-C10-AC-01, CCRM-C10-AC-02, CCRM-C10-AC-03, CCRM-C10-AC-04, CCRM-C10-AC-05_
  - _Golden cases: CCRM-C10-GD-01, CCRM-C10-GD-02, CCRM-C10-GD-03, CCRM-C10-GD-04, CCRM-C10-GD-05, CCRM-C10-GD-06_
  - _After: CCRM-C10-T1, CCRM-C10-T2, CCRM-C10-T3, CCRM-C10-T4_
- [ ] CCRM-C10-T6 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103_
  - _After: CCRM-C10-T1, CCRM-C10-T2, CCRM-C10-T3, CCRM-C10-T4_

## CCRM-C11 Edit and validate card details (draft)

**Order of replacement:** 44 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] CCRM-C11-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-104, CCRM-REQ-F-105, CCRM-REQ-F-106, CCRM-REQ-F-107, CCRM-REQ-F-108, CCRM-REQ-F-109, CCRM-REQ-F-110, CCRM-REQ-F-111, CCRM-REQ-F-112, CCRM-REQ-F-113_
- [ ] CCRM-C11-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-104, CCRM-REQ-F-105, CCRM-REQ-F-106, CCRM-REQ-F-107, CCRM-REQ-F-108, CCRM-REQ-F-109, CCRM-REQ-F-110, CCRM-REQ-F-111, CCRM-REQ-F-112, CCRM-REQ-F-113_
  - _Rules: CCRM-BR-125, CCRM-BR-126, CCRM-BR-127, CCRM-BR-128, CCRM-BR-129, CCRM-BR-130, CCRM-BR-131, CCRM-BR-132, CCRM-BR-133, CCRM-BR-134_
  - _After: CCRM-C11-T1_
- [ ] CCRM-C11-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CCRM-REQ-F-104, CCRM-REQ-F-105, CCRM-REQ-F-106, CCRM-REQ-F-107, CCRM-REQ-F-108, CCRM-REQ-F-109, CCRM-REQ-F-110, CCRM-REQ-F-111, CCRM-REQ-F-112, CCRM-REQ-F-113_
  - _Rules: CCRM-BR-125, CCRM-BR-126, CCRM-BR-127, CCRM-BR-128, CCRM-BR-129, CCRM-BR-130, CCRM-BR-131, CCRM-BR-132, CCRM-BR-133, CCRM-BR-134_
  - _After: CCRM-C11-T1, CCRM-C11-T2_
- [ ] CCRM-C11-T4 [ui-modernization] Build the screen Update card (S-CARD-UPDATE)
  - To the prototype: ui-reference/index.html#/S-CARD-UPDATE.
  - text "Name on card": Required: 'Card name not provided'. Letters and spaces only: 'Card name can only contain alphabets and spaces'; remove digits and symbols.
  - select "Expiry month": Required, 1 to 12: 'Card expiry month must be between 1 and 12'; choose a month.
  - number "Expiry year": Required, 1950 to 2099: 'Invalid card expiry year'; enter a 4-digit year from 1950 to 2099.
  - button "Review changes": Shows the first failing field's message in the order name, active status, expiry month, expiry year, while marking every failing field.
  - _Requirements: CCRM-REQ-F-104, CCRM-REQ-F-105, CCRM-REQ-F-106, CCRM-REQ-F-107, CCRM-REQ-F-108, CCRM-REQ-F-109, CCRM-REQ-F-110, CCRM-REQ-F-111, CCRM-REQ-F-112, CCRM-REQ-F-113_
  - _Rules: CCRM-BR-125, CCRM-BR-126, CCRM-BR-127, CCRM-BR-128, CCRM-BR-129, CCRM-BR-130, CCRM-BR-131, CCRM-BR-132, CCRM-BR-133, CCRM-BR-134_
  - _After: CCRM-C11-T2, CCRM-C11-T3_
- [ ] CCRM-C11-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 14 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C11.json: 17 cases, 13 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-104, CCRM-REQ-F-105, CCRM-REQ-F-106, CCRM-REQ-F-107, CCRM-REQ-F-108, CCRM-REQ-F-109, CCRM-REQ-F-110, CCRM-REQ-F-111, CCRM-REQ-F-112, CCRM-REQ-F-113_
  - _Criteria: CCRM-C11-AC-01, CCRM-C11-AC-02, CCRM-C11-AC-03, CCRM-C11-AC-04, CCRM-C11-AC-05, CCRM-C11-AC-06, CCRM-C11-AC-07, CCRM-C11-AC-08, CCRM-C11-AC-09, CCRM-C11-AC-10, CCRM-C11-AC-11, CCRM-C11-AC-12, CCRM-C11-AC-13, CCRM-C11-AC-14_
  - _Golden cases: CCRM-C11-GD-01, CCRM-C11-GD-02, CCRM-C11-GD-03, CCRM-C11-GD-04, CCRM-C11-GD-05, CCRM-C11-GD-06, CCRM-C11-GD-07, CCRM-C11-GD-08, CCRM-C11-GD-09, CCRM-C11-GD-10, CCRM-C11-GD-11, CCRM-C11-GD-12, CCRM-C11-GD-13, CCRM-C11-GD-14, CCRM-C11-GD-15, CCRM-C11-GD-16, CCRM-C11-GD-17_
  - _After: CCRM-C11-T1, CCRM-C11-T2, CCRM-C11-T3, CCRM-C11-T4_
- [ ] CCRM-C11-T6 [compliance] Review the handling of card data, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-104, CCRM-REQ-F-105, CCRM-REQ-F-106, CCRM-REQ-F-107, CCRM-REQ-F-108, CCRM-REQ-F-109, CCRM-REQ-F-110, CCRM-REQ-F-111, CCRM-REQ-F-112, CCRM-REQ-F-113_
  - _After: CCRM-C11-T1, CCRM-C11-T2, CCRM-C11-T3, CCRM-C11-T4_

## CCRM-C12 Save confirmed card changes (draft)

**Order of replacement:** 45 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, personal data, record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] CCRM-C12-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-114, CCRM-REQ-F-115, CCRM-REQ-F-116, CCRM-REQ-F-117, CCRM-REQ-N-004_
- [ ] CCRM-C12-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-114_
  - _Rules: CCRM-BR-135_
  - _After: CCRM-C12-T1_
- [ ] CCRM-C12-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-116, CCRM-REQ-F-117_
  - _Rules: CCRM-BR-137, CCRM-BR-138_
  - _After: CCRM-C12-T1_
- [ ] CCRM-C12-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CCRM-REQ-F-114, CCRM-REQ-F-116, CCRM-REQ-F-117_
  - _Rules: CCRM-BR-135, CCRM-BR-137, CCRM-BR-138_
  - _After: CCRM-C12-T1, CCRM-C12-T2, CCRM-C12-T3_
- [ ] CCRM-C12-T5 [ui-modernization] Build the screen Update card (S-CARD-UPDATE)
  - To the prototype: ui-reference/index.html#/S-CARD-UPDATE.
  - button "Save changes"
  - _Requirements: CCRM-REQ-F-114, CCRM-REQ-F-115, CCRM-REQ-F-116, CCRM-REQ-F-117, CCRM-REQ-N-004_
  - _Rules: CCRM-BR-135, CCRM-BR-136, CCRM-BR-137, CCRM-BR-138, CCRM-BR-139_
  - _After: CCRM-C12-T2, CCRM-C12-T3, CCRM-C12-T4_
- [ ] CCRM-C12-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 3 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C12.json: 8 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-114, CCRM-REQ-F-115, CCRM-REQ-F-116, CCRM-REQ-F-117, CCRM-REQ-N-004_
  - _Criteria: CCRM-C12-AC-01, CCRM-C12-AC-02, CCRM-C12-AC-03_
  - _Golden cases: CCRM-C12-GD-01, CCRM-C12-GD-02, CCRM-C12-GD-03, CCRM-C12-GD-04, CCRM-C12-GD-05, CCRM-C12-GD-06, CCRM-C12-GD-07, CCRM-C12-GD-08_
  - _After: CCRM-C12-T1, CCRM-C12-T2, CCRM-C12-T3, CCRM-C12-T4, CCRM-C12-T5_
- [ ] CCRM-C12-T7 [compliance] Review the handling of card data, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-114, CCRM-REQ-F-115, CCRM-REQ-F-116, CCRM-REQ-F-117, CCRM-REQ-N-004_
  - _After: CCRM-C12-T1, CCRM-C12-T2, CCRM-C12-T3, CCRM-C12-T4, CCRM-C12-T5_

## CCRM-C13 Start over after an update (draft)

**Order of replacement:** 46 of 144, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] CCRM-C13-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-118, CCRM-REQ-F-119_
- [ ] CCRM-C13-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-118, CCRM-REQ-F-119_
  - _Rules: CCRM-BR-140, CCRM-BR-141_
  - _After: CCRM-C13-T1_
- [ ] CCRM-C13-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CCRM-REQ-F-118, CCRM-REQ-F-119_
  - _Rules: CCRM-BR-140, CCRM-BR-141_
  - _After: CCRM-C13-T1, CCRM-C13-T2_
- [ ] CCRM-C13-T4 [ui-modernization] Build the screen Update card (S-CARD-UPDATE)
  - To the prototype: ui-reference/index.html#/S-CARD-UPDATE.
  - button "Update another card"
  - link "Back to card list"
  - _Requirements: CCRM-REQ-F-118, CCRM-REQ-F-119_
  - _Rules: CCRM-BR-140, CCRM-BR-141_
  - _After: CCRM-C13-T2, CCRM-C13-T3_
- [ ] CCRM-C13-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 2 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C13.json: 2 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-118, CCRM-REQ-F-119_
  - _Criteria: CCRM-C13-AC-01, CCRM-C13-AC-02_
  - _Golden cases: CCRM-C13-GD-01, CCRM-C13-GD-02_
  - _After: CCRM-C13-T1, CCRM-C13-T2, CCRM-C13-T3, CCRM-C13-T4_
- [ ] CCRM-C13-T6 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-118, CCRM-REQ-F-119_
  - _After: CCRM-C13-T1, CCRM-C13-T2, CCRM-C13-T3, CCRM-C13-T4_

## BMDEI-C02 Stop the export on any file failure (draft)

**Order of replacement:** 47 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Validate customer date of birth: they share CVACT01Y, CVACT03Y, CVCUS01Y.

- [ ] BMDEI-C02-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
  - _Requirements: BMDEI-REQ-F-015, BMDEI-REQ-F-016, BMDEI-REQ-F-017_
- [ ] BMDEI-C02-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: BMDEI-REQ-F-015, BMDEI-REQ-F-016, BMDEI-REQ-F-017_
  - _Rules: BMDEI-BR-016, BMDEI-BR-017, BMDEI-BR-018_
  - _After: BMDEI-C02-T1_
- [ ] BMDEI-C02-T3 [api] Build the scheduled job
  - Build the scheduled job: CBEXPORT in the legacy source.
  - _Requirements: BMDEI-REQ-F-015, BMDEI-REQ-F-016, BMDEI-REQ-F-017_
  - _Rules: BMDEI-BR-016, BMDEI-BR-017, BMDEI-BR-018_
  - _After: BMDEI-C02-T1, BMDEI-C02-T2_
- [ ] BMDEI-C02-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/BMDEI-C02.json: 5 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: BMDEI-REQ-F-015, BMDEI-REQ-F-016, BMDEI-REQ-F-017_
  - _Criteria: BMDEI-C02-AC-01, BMDEI-C02-AC-02, BMDEI-C02-AC-03, BMDEI-C02-AC-04, BMDEI-C02-AC-05, BMDEI-C02-AC-06_
  - _Golden cases: BMDEI-C02-GD-01, BMDEI-C02-GD-02, BMDEI-C02-GD-03, BMDEI-C02-GD-04, BMDEI-C02-GD-05_
  - _After: BMDEI-C02-T1, BMDEI-C02-T2, BMDEI-C02-T3_
- [ ] BMDEI-C02-T5 [compliance] Review the handling of card data, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: BMDEI-REQ-F-015, BMDEI-REQ-F-016, BMDEI-REQ-F-017_
  - _After: BMDEI-C02-T1, BMDEI-C02-T2, BMDEI-C02-T3_

## BMDEI-C05 Abort the import on any file failure (draft)

**Order of replacement:** 48 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share CVACT01Y, CVACT03Y, CVCUS01Y.

- [ ] BMDEI-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
  - _Requirements: BMDEI-REQ-F-035, BMDEI-REQ-F-036, BMDEI-REQ-F-037, BMDEI-REQ-F-038, BMDEI-REQ-F-039, BMDEI-REQ-F-040_
- [ ] BMDEI-C05-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: BMDEI-REQ-F-035, BMDEI-REQ-F-036, BMDEI-REQ-F-037, BMDEI-REQ-F-038, BMDEI-REQ-F-039, BMDEI-REQ-F-040_
  - _Rules: BMDEI-BR-022, BMDEI-BR-039, BMDEI-BR-040, BMDEI-BR-041, BMDEI-BR-042, BMDEI-BR-043, BMDEI-BR-044_
  - _After: BMDEI-C05-T1_
- [ ] BMDEI-C05-T3 [api] Build the scheduled job
  - Build the scheduled job: CBIMPORT in the legacy source.
  - _Requirements: BMDEI-REQ-F-035, BMDEI-REQ-F-036, BMDEI-REQ-F-037, BMDEI-REQ-F-038, BMDEI-REQ-F-039, BMDEI-REQ-F-040_
  - _Rules: BMDEI-BR-022, BMDEI-BR-039, BMDEI-BR-040, BMDEI-BR-041, BMDEI-BR-042, BMDEI-BR-043, BMDEI-BR-044_
  - _After: BMDEI-C05-T1, BMDEI-C05-T2_
- [ ] BMDEI-C05-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/BMDEI-C05.json: 10 cases, 7 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: BMDEI-REQ-F-035, BMDEI-REQ-F-036, BMDEI-REQ-F-037, BMDEI-REQ-F-038, BMDEI-REQ-F-039, BMDEI-REQ-F-040_
  - _Criteria: BMDEI-C05-AC-01, BMDEI-C05-AC-02, BMDEI-C05-AC-03, BMDEI-C05-AC-04, BMDEI-C05-AC-05, BMDEI-C05-AC-06, BMDEI-C05-AC-07, BMDEI-C05-AC-08_
  - _Golden cases: BMDEI-C05-GD-01, BMDEI-C05-GD-02, BMDEI-C05-GD-03, BMDEI-C05-GD-04, BMDEI-C05-GD-05, BMDEI-C05-GD-06, BMDEI-C05-GD-07, BMDEI-C05-GD-08, BMDEI-C05-GD-09, BMDEI-C05-GD-10_
  - _After: BMDEI-C05-T1, BMDEI-C05-T2, BMDEI-C05-T3_

## TTRDM-C04 Select a row action and edit a description (draft)

**Order of replacement:** 49 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] TTRDM-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): TRANSACTION_TYPE (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSDB2RPY, CSDB2RWY, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-033, TTRDM-REQ-F-034, TTRDM-REQ-F-035, TTRDM-REQ-F-036, TTRDM-REQ-F-037, TTRDM-REQ-F-038, TTRDM-REQ-F-039, TTRDM-REQ-F-040, TTRDM-REQ-F-041, TTRDM-REQ-F-042_
- [ ] TTRDM-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-033, TTRDM-REQ-F-034, TTRDM-REQ-F-035, TTRDM-REQ-F-036, TTRDM-REQ-F-037, TTRDM-REQ-F-038, TTRDM-REQ-F-039, TTRDM-REQ-F-040_
  - _Rules: TTRDM-BR-039, TTRDM-BR-040, TTRDM-BR-041, TTRDM-BR-042, TTRDM-BR-043, TTRDM-BR-044, TTRDM-BR-045, TTRDM-BR-046, TTRDM-BR-047, TTRDM-BR-048, TTRDM-BR-049_
  - _After: TTRDM-C04-T1_
- [ ] TTRDM-C04-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-041, TTRDM-REQ-F-042_
  - _Rules: TTRDM-BR-050, TTRDM-BR-051, TTRDM-BR-052_
  - _After: TTRDM-C04-T1_
- [ ] TTRDM-C04-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TTRDM-REQ-F-033, TTRDM-REQ-F-034, TTRDM-REQ-F-035, TTRDM-REQ-F-036, TTRDM-REQ-F-037, TTRDM-REQ-F-038, TTRDM-REQ-F-039, TTRDM-REQ-F-040, TTRDM-REQ-F-041, TTRDM-REQ-F-042_
  - _Rules: TTRDM-BR-039, TTRDM-BR-040, TTRDM-BR-041, TTRDM-BR-042, TTRDM-BR-043, TTRDM-BR-044, TTRDM-BR-045, TTRDM-BR-046, TTRDM-BR-047, TTRDM-BR-048, TTRDM-BR-049, TTRDM-BR-050, TTRDM-BR-051, TTRDM-BR-052_
  - _After: TTRDM-C04-T1, TTRDM-C04-T2, TTRDM-C04-T3_
- [ ] TTRDM-C04-T5 [ui-modernization] Build the screen Transaction types (S-TRANTYPE-LIST)
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-LIST.
  - button "Apply filters": On a filter error the message says what to fix; the current page is re-read only when neither filter was rejected.
  - table "Transaction types"
  - display "Description"
  - button "Edit": Row actions replace typed U/D codes, so an invalid code ('Action code selected is invalid') or several actions ('Please select only 1 action') cannot be entered; starting an action on another row cancels the pending one.
  - text "New description": Required: 'Transaction Desc must be supplied.'; letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.'; must differ from the stored description ignoring case and surrounding spaces: 'No change detected with respect to database values.' Shown under the field; first failing check only.
  - _Requirements: TTRDM-REQ-F-033, TTRDM-REQ-F-034, TTRDM-REQ-F-035, TTRDM-REQ-F-036, TTRDM-REQ-F-037, TTRDM-REQ-F-038, TTRDM-REQ-F-039, TTRDM-REQ-F-040, TTRDM-REQ-F-041, TTRDM-REQ-F-042_
  - _Rules: TTRDM-BR-039, TTRDM-BR-040, TTRDM-BR-041, TTRDM-BR-042, TTRDM-BR-043, TTRDM-BR-044, TTRDM-BR-045, TTRDM-BR-046, TTRDM-BR-047, TTRDM-BR-048, TTRDM-BR-049, TTRDM-BR-050, TTRDM-BR-051, TTRDM-BR-052_
  - _After: TTRDM-C04-T2, TTRDM-C04-T3, TTRDM-C04-T4_
- [ ] TTRDM-C04-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 17 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C04.json: 19 cases, 13 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-033, TTRDM-REQ-F-034, TTRDM-REQ-F-035, TTRDM-REQ-F-036, TTRDM-REQ-F-037, TTRDM-REQ-F-038, TTRDM-REQ-F-039, TTRDM-REQ-F-040, TTRDM-REQ-F-041, TTRDM-REQ-F-042_
  - _Criteria: TTRDM-C04-AC-01, TTRDM-C04-AC-02, TTRDM-C04-AC-03, TTRDM-C04-AC-04, TTRDM-C04-AC-05, TTRDM-C04-AC-06, TTRDM-C04-AC-07, TTRDM-C04-AC-08, TTRDM-C04-AC-09, TTRDM-C04-AC-10, TTRDM-C04-AC-11, TTRDM-C04-AC-12, TTRDM-C04-AC-13, TTRDM-C04-AC-14, TTRDM-C04-AC-15, TTRDM-C04-AC-16, TTRDM-C04-AC-17_
  - _Golden cases: TTRDM-C04-GD-01, TTRDM-C04-GD-02, TTRDM-C04-GD-03, TTRDM-C04-GD-04, TTRDM-C04-GD-05, TTRDM-C04-GD-06, TTRDM-C04-GD-07, TTRDM-C04-GD-08, TTRDM-C04-GD-09, TTRDM-C04-GD-10, TTRDM-C04-GD-11, TTRDM-C04-GD-12, TTRDM-C04-GD-13, TTRDM-C04-GD-14, TTRDM-C04-GD-15, TTRDM-C04-GD-16, TTRDM-C04-GD-17, TTRDM-C04-GD-18, TTRDM-C04-GD-19_
  - _After: TTRDM-C04-T1, TTRDM-C04-T2, TTRDM-C04-T3, TTRDM-C04-T4, TTRDM-C04-T5_

## TTRDM-C05 Confirm and apply an online update or delete (draft)

**Order of replacement:** 50 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] TTRDM-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): TRANSACTION_TYPE (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSDB2RPY, CSDB2RWY, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-043, TTRDM-REQ-F-044, TTRDM-REQ-F-045, TTRDM-REQ-F-046, TTRDM-REQ-F-047, TTRDM-REQ-F-048, TTRDM-REQ-F-049, TTRDM-REQ-F-050, TTRDM-REQ-F-051_
- [ ] TTRDM-C05-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-043, TTRDM-REQ-F-044, TTRDM-REQ-F-049, TTRDM-REQ-F-050_
  - _Rules: TTRDM-BR-053, TTRDM-BR-054, TTRDM-BR-055, TTRDM-BR-059_
  - _After: TTRDM-C05-T1_
- [ ] TTRDM-C05-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-046, TTRDM-REQ-F-047, TTRDM-REQ-F-048, TTRDM-REQ-F-051, TTRDM-REQ-F-045_
  - _Rules: TTRDM-BR-056, TTRDM-BR-057, TTRDM-BR-058, TTRDM-BR-060_
  - _After: TTRDM-C05-T1_
- [ ] TTRDM-C05-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TTRDM-REQ-F-043, TTRDM-REQ-F-044, TTRDM-REQ-F-045, TTRDM-REQ-F-046, TTRDM-REQ-F-047, TTRDM-REQ-F-048, TTRDM-REQ-F-049, TTRDM-REQ-F-050, TTRDM-REQ-F-051_
  - _Rules: TTRDM-BR-053, TTRDM-BR-054, TTRDM-BR-055, TTRDM-BR-056, TTRDM-BR-057, TTRDM-BR-058, TTRDM-BR-059, TTRDM-BR-060_
  - _After: TTRDM-C05-T1, TTRDM-C05-T2, TTRDM-C05-T3_
- [ ] TTRDM-C05-T5 [ui-modernization] Build the screen Transaction types (S-TRANTYPE-LIST)
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-LIST.
  - button "Apply filters": On a filter error the message says what to fix; the current page is re-read only when neither filter was rejected.
  - button "Save"
  - dialog "Delete transaction type?"
  - button "Delete"
  - message "Result": Update: 'Record not found. Deleted by others ?' - reload the list; 'Deadlock. Someone else updating ?' - try again; 'Update failed with' the database code. Delete: 'Please delete associated child records first:' with the database detail - remove the type's categories first; 'Delete failed with message:' with the database detail. The edit or delete stays open so it can be retried.
  - _Requirements: TTRDM-REQ-F-043, TTRDM-REQ-F-044, TTRDM-REQ-F-045, TTRDM-REQ-F-046, TTRDM-REQ-F-047, TTRDM-REQ-F-048, TTRDM-REQ-F-049, TTRDM-REQ-F-050, TTRDM-REQ-F-051_
  - _Rules: TTRDM-BR-053, TTRDM-BR-054, TTRDM-BR-055, TTRDM-BR-056, TTRDM-BR-057, TTRDM-BR-058, TTRDM-BR-059, TTRDM-BR-060_
  - _After: TTRDM-C05-T2, TTRDM-C05-T3, TTRDM-C05-T4_
- [ ] TTRDM-C05-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C05.json: 15 cases, 7 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-043, TTRDM-REQ-F-044, TTRDM-REQ-F-045, TTRDM-REQ-F-046, TTRDM-REQ-F-047, TTRDM-REQ-F-048, TTRDM-REQ-F-049, TTRDM-REQ-F-050, TTRDM-REQ-F-051_
  - _Criteria: TTRDM-C05-AC-01, TTRDM-C05-AC-02, TTRDM-C05-AC-03, TTRDM-C05-AC-04, TTRDM-C05-AC-05, TTRDM-C05-AC-06, TTRDM-C05-AC-07, TTRDM-C05-AC-08, TTRDM-C05-AC-09_
  - _Golden cases: TTRDM-C05-GD-01, TTRDM-C05-GD-02, TTRDM-C05-GD-03, TTRDM-C05-GD-04, TTRDM-C05-GD-05, TTRDM-C05-GD-06, TTRDM-C05-GD-07, TTRDM-C05-GD-08, TTRDM-C05-GD-09, TTRDM-C05-GD-10, TTRDM-C05-GD-11, TTRDM-C05-GD-12, TTRDM-C05-GD-13, TTRDM-C05-GD-14, TTRDM-C05-GD-15_
  - _After: TTRDM-C05-T1, TTRDM-C05-T2, TTRDM-C05-T3, TTRDM-C05-T4, TTRDM-C05-T5_

## TTRDM-C06 Delete or update a transaction type from the list with F10 confirmation (draft)

**Order of replacement:** 51 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] TTRDM-C06-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): TRANSACTION_TYPE (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSDB2RPY, CSDB2RWY, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-052, TTRDM-REQ-F-053, TTRDM-REQ-F-054, TTRDM-REQ-F-055, TTRDM-REQ-F-056, TTRDM-REQ-F-057, TTRDM-REQ-F-058, TTRDM-REQ-F-059, TTRDM-REQ-F-060, TTRDM-REQ-F-061, TTRDM-REQ-F-062_
- [ ] TTRDM-C06-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-052, TTRDM-REQ-F-053, TTRDM-REQ-F-054, TTRDM-REQ-F-055, TTRDM-REQ-F-057, TTRDM-REQ-F-059_
  - _Rules: TTRDM-BR-061, TTRDM-BR-062, TTRDM-BR-063, TTRDM-BR-064, TTRDM-BR-065, TTRDM-BR-067, TTRDM-BR-069_
  - _After: TTRDM-C06-T1_
- [ ] TTRDM-C06-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-056, TTRDM-REQ-F-061, TTRDM-REQ-F-062_
  - _Rules: TTRDM-BR-066, TTRDM-BR-071, TTRDM-BR-072_
  - _After: TTRDM-C06-T1_
- [ ] TTRDM-C06-T4 [api] Build the services behind the screens
  - TTRDM-BR-068: Keep the selected row's position (the topmost marked row) in the operator's list session state and compare it with the previous request's selection; a difference clears any pending delete or update confirmation.
  - _Requirements: TTRDM-REQ-F-058_
  - _Rules: TTRDM-BR-068_
  - _After: TTRDM-C06-T1, TTRDM-C06-T2, TTRDM-C06-T3_
- [ ] TTRDM-C06-T5 [ui-modernization] Build the screen Transaction types (S-TRANTYPE-LIST)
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
- [ ] TTRDM-C06-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C06.json: 15 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-052, TTRDM-REQ-F-053, TTRDM-REQ-F-054, TTRDM-REQ-F-055, TTRDM-REQ-F-056, TTRDM-REQ-F-057, TTRDM-REQ-F-058, TTRDM-REQ-F-059, TTRDM-REQ-F-060, TTRDM-REQ-F-061, TTRDM-REQ-F-062_
  - _Criteria: TTRDM-C06-AC-01, TTRDM-C06-AC-02, TTRDM-C06-AC-03, TTRDM-C06-AC-04, TTRDM-C06-AC-05, TTRDM-C06-AC-06, TTRDM-C06-AC-07, TTRDM-C06-AC-08, TTRDM-C06-AC-09, TTRDM-C06-AC-10, TTRDM-C06-AC-11, TTRDM-C06-AC-12, TTRDM-C06-AC-13_
  - _Golden cases: TTRDM-C06-GD-01, TTRDM-C06-GD-02, TTRDM-C06-GD-03, TTRDM-C06-GD-04, TTRDM-C06-GD-05, TTRDM-C06-GD-06, TTRDM-C06-GD-07, TTRDM-C06-GD-08, TTRDM-C06-GD-09, TTRDM-C06-GD-10, TTRDM-C06-GD-11, TTRDM-C06-GD-12, TTRDM-C06-GD-13, TTRDM-C06-GD-14, TTRDM-C06-GD-15_
  - _After: TTRDM-C06-T1, TTRDM-C06-T2, TTRDM-C06-T3, TTRDM-C06-T4, TTRDM-C06-T5_

## TTRDM-C08 Edit and validate a transaction type description (draft)

**Order of replacement:** 52 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.

- [ ] TTRDM-C08-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-070, TTRDM-REQ-F-071, TTRDM-REQ-F-072, TTRDM-REQ-F-073, TTRDM-REQ-F-074, TTRDM-REQ-F-075, TTRDM-REQ-F-076, TTRDM-REQ-F-077, TTRDM-REQ-F-078, TTRDM-REQ-F-079, TTRDM-REQ-F-080, TTRDM-REQ-N-003_
- [ ] TTRDM-C08-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: TTRDM-BR-099, TTRDM-BR-100.
  - _Requirements: TTRDM-REQ-F-070, TTRDM-REQ-F-071, TTRDM-REQ-F-072, TTRDM-REQ-F-073, TTRDM-REQ-F-074, TTRDM-REQ-F-075, TTRDM-REQ-F-076, TTRDM-REQ-F-078, TTRDM-REQ-F-079, TTRDM-REQ-N-003_
  - _Rules: TTRDM-BR-083, TTRDM-BR-084, TTRDM-BR-085, TTRDM-BR-086, TTRDM-BR-087, TTRDM-BR-088, TTRDM-BR-089, TTRDM-BR-090, TTRDM-BR-091, TTRDM-BR-092, TTRDM-BR-095, TTRDM-BR-096, TTRDM-BR-099, TTRDM-BR-100_
  - _After: TTRDM-C08-T1_
- [ ] TTRDM-C08-T3 [api] Build the services behind the screens
  - TTRDM-BR-093: The maintenance screen is a state machine; for any permitted key without a dedicated handler (not exit, first entry, F4, F5 or F12) the request handler maps the submitted code and description, validates them, computes the next state and renders the screen.
  - TTRDM-BR-094: Route requests by (key, current state); the default route always runs input mapping and validation before deciding the next step.
  - TTRDM-BR-097: When the state is 'not found' and the same code is resent with any key other than F5, reuse the previously captured entries from session state instead of remapping the screen, and repeat the keyed lookup.
  - _Requirements: TTRDM-REQ-F-077_
  - _Rules: TTRDM-BR-093, TTRDM-BR-094_
  - _After: TTRDM-C08-T1, TTRDM-C08-T2_
- [ ] TTRDM-C08-T4 [ui-modernization] Build the screen Transaction type details (S-TRANTYPE-DETAIL)
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-DETAIL.
  - text "Transaction type code": Required: 'Tran Type code must be supplied.'; digits only: 'Tran Type code must be numeric.'; not zero: 'Tran Type code must not be zero.' Shown under the field with the field marked in error; only the first failing check is shown.
  - button "Find"
  - text "Description": Required: 'Transaction Desc must be supplied.'; letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.'; must differ from the stored value ignoring case and surrounding spaces, else 'No change detected with respect to database values.'. Shown under the field; nothing is saved until fixed.
  - button "Save": Offered only when there is a change to save, so 'Invalid key pressed' cannot arise.
  - button "Cancel"
  - _Requirements: TTRDM-REQ-F-070, TTRDM-REQ-F-071, TTRDM-REQ-F-072, TTRDM-REQ-F-073, TTRDM-REQ-F-074, TTRDM-REQ-F-075, TTRDM-REQ-F-076, TTRDM-REQ-F-077, TTRDM-REQ-F-078, TTRDM-REQ-F-079, TTRDM-REQ-F-080, TTRDM-REQ-N-003_
  - _Rules: TTRDM-BR-083, TTRDM-BR-084, TTRDM-BR-085, TTRDM-BR-086, TTRDM-BR-087, TTRDM-BR-088, TTRDM-BR-089, TTRDM-BR-090, TTRDM-BR-091, TTRDM-BR-092, TTRDM-BR-093, TTRDM-BR-094, TTRDM-BR-095, TTRDM-BR-096, TTRDM-BR-097, TTRDM-BR-098, TTRDM-BR-099, TTRDM-BR-100_
  - _After: TTRDM-C08-T2, TTRDM-C08-T3_
- [ ] TTRDM-C08-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 21 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C08.json: 18 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-070, TTRDM-REQ-F-071, TTRDM-REQ-F-072, TTRDM-REQ-F-073, TTRDM-REQ-F-074, TTRDM-REQ-F-075, TTRDM-REQ-F-076, TTRDM-REQ-F-077, TTRDM-REQ-F-078, TTRDM-REQ-F-079, TTRDM-REQ-F-080, TTRDM-REQ-N-003_
  - _Criteria: TTRDM-C08-AC-01, TTRDM-C08-AC-02, TTRDM-C08-AC-03, TTRDM-C08-AC-04, TTRDM-C08-AC-05, TTRDM-C08-AC-06, TTRDM-C08-AC-07, TTRDM-C08-AC-08, TTRDM-C08-AC-09, TTRDM-C08-AC-10, TTRDM-C08-AC-11, TTRDM-C08-AC-12, TTRDM-C08-AC-13, TTRDM-C08-AC-14, TTRDM-C08-AC-15, TTRDM-C08-AC-16, TTRDM-C08-AC-17, TTRDM-C08-AC-18, TTRDM-C08-AC-19, TTRDM-C08-AC-20, TTRDM-C08-AC-21_
  - _Golden cases: TTRDM-C08-GD-01, TTRDM-C08-GD-02, TTRDM-C08-GD-03, TTRDM-C08-GD-04, TTRDM-C08-GD-05, TTRDM-C08-GD-06, TTRDM-C08-GD-07, TTRDM-C08-GD-08, TTRDM-C08-GD-09, TTRDM-C08-GD-10, TTRDM-C08-GD-11, TTRDM-C08-GD-12, TTRDM-C08-GD-13, TTRDM-C08-GD-14, TTRDM-C08-GD-15, TTRDM-C08-GD-16, TTRDM-C08-GD-17, TTRDM-C08-GD-18_
  - _After: TTRDM-C08-T1, TTRDM-C08-T2, TTRDM-C08-T3, TTRDM-C08-T4_

## TTRDM-C09 Cancel a pending maintenance action with F12 (draft)

**Order of replacement:** 53 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.

- [ ] TTRDM-C09-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-081, TTRDM-REQ-F-082, TTRDM-REQ-F-083, TTRDM-REQ-F-084, TTRDM-REQ-N-004_
- [ ] TTRDM-C09-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: TTRDM-BR-107.
  - _Requirements: TTRDM-REQ-F-082, TTRDM-REQ-F-083, TTRDM-REQ-F-084, TTRDM-REQ-N-004_
  - _Rules: TTRDM-BR-102, TTRDM-BR-103, TTRDM-BR-104, TTRDM-BR-105, TTRDM-BR-106, TTRDM-BR-107_
  - _After: TTRDM-C09-T1_
- [ ] TTRDM-C09-T3 [api] Build the services behind the screens
  - TTRDM-BR-101: Give F12 in states 'N', '9' and 'S' its own route that skips input mapping and validation and goes straight to the cancel outcome.
  - _Requirements: TTRDM-REQ-F-081_
  - _Rules: TTRDM-BR-101_
  - _After: TTRDM-C09-T1, TTRDM-C09-T2_
- [ ] TTRDM-C09-T4 [ui-modernization] Build the screen Transaction type details (S-TRANTYPE-DETAIL)
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-DETAIL.
  - button "Cancel"
  - button "Keep"
  - _Requirements: TTRDM-REQ-F-081, TTRDM-REQ-F-082, TTRDM-REQ-F-083, TTRDM-REQ-F-084, TTRDM-REQ-N-004_
  - _Rules: TTRDM-BR-101, TTRDM-BR-102, TTRDM-BR-103, TTRDM-BR-104, TTRDM-BR-105, TTRDM-BR-106, TTRDM-BR-107_
  - _After: TTRDM-C09-T2, TTRDM-C09-T3_
- [ ] TTRDM-C09-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C09.json: 6 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-081, TTRDM-REQ-F-082, TTRDM-REQ-F-083, TTRDM-REQ-F-084, TTRDM-REQ-N-004_
  - _Criteria: TTRDM-C09-AC-01, TTRDM-C09-AC-02, TTRDM-C09-AC-03, TTRDM-C09-AC-04, TTRDM-C09-AC-05_
  - _Golden cases: TTRDM-C09-GD-01, TTRDM-C09-GD-02, TTRDM-C09-GD-03, TTRDM-C09-GD-04, TTRDM-C09-GD-05, TTRDM-C09-GD-06_
  - _After: TTRDM-C09-T1, TTRDM-C09-T2, TTRDM-C09-T3, TTRDM-C09-T4_

## TTRDM-C13 Change a transaction type description (draft)

**Order of replacement:** 54 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.

- [ ] TTRDM-C13-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-107, TTRDM-REQ-F-108, TTRDM-REQ-F-109, TTRDM-REQ-F-110, TTRDM-REQ-F-111, TTRDM-REQ-F-112, TTRDM-REQ-F-113, TTRDM-REQ-F-114, TTRDM-REQ-F-115_
- [ ] TTRDM-C13-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-107, TTRDM-REQ-F-109, TTRDM-REQ-F-110, TTRDM-REQ-F-111, TTRDM-REQ-F-112, TTRDM-REQ-F-115_
  - _Rules: TTRDM-BR-133, TTRDM-BR-135, TTRDM-BR-136, TTRDM-BR-137, TTRDM-BR-138, TTRDM-BR-139, TTRDM-BR-142_
  - _After: TTRDM-C13-T1_
- [ ] TTRDM-C13-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-113, TTRDM-REQ-F-114_
  - _Rules: TTRDM-BR-140, TTRDM-BR-141_
  - _After: TTRDM-C13-T1_
- [ ] TTRDM-C13-T4 [api] Build the services behind the screens
  - TTRDM-BR-134: Normalise the description field before validating it: trim leading and trailing spaces, and treat an empty result or a lone '*' (the legacy placeholder for an empty field) as 'not supplied'. Apply the same normalisation when comparing against the stored values.
  - _Requirements: TTRDM-REQ-F-108_
  - _Rules: TTRDM-BR-134_
  - _After: TTRDM-C13-T1, TTRDM-C13-T2, TTRDM-C13-T3_
- [ ] TTRDM-C13-T5 [ui-modernization] Build the screen Transaction type details (S-TRANTYPE-DETAIL)
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-DETAIL.
  - text "Description": Required: 'Transaction Desc must be supplied.'; letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.'; must differ from the stored value ignoring case and surrounding spaces, else 'No change detected with respect to database values.'. Shown under the field; nothing is saved until fixed.
  - button "Save": Offered only when there is a change to save, so 'Invalid key pressed' cannot arise.
  - button "Cancel"
  - message "Result": Save: 'Could not lock record for update' - Changes unsuccessful, try again; 'Error updating: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'; 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'. Delete: 'Please delete associated child records first:SQLCODE' with the detail - remove the type's categories first; 'Delete failed with message:SQLCODE :' with the detail - Changes unsuccessful.
  - _Requirements: TTRDM-REQ-F-107, TTRDM-REQ-F-108, TTRDM-REQ-F-109, TTRDM-REQ-F-110, TTRDM-REQ-F-111, TTRDM-REQ-F-112, TTRDM-REQ-F-113, TTRDM-REQ-F-114, TTRDM-REQ-F-115_
  - _Rules: TTRDM-BR-133, TTRDM-BR-134, TTRDM-BR-135, TTRDM-BR-136, TTRDM-BR-137, TTRDM-BR-138, TTRDM-BR-139, TTRDM-BR-140, TTRDM-BR-141, TTRDM-BR-142_
  - _After: TTRDM-C13-T2, TTRDM-C13-T3, TTRDM-C13-T4_
- [ ] TTRDM-C13-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C13.json: 17 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-107, TTRDM-REQ-F-108, TTRDM-REQ-F-109, TTRDM-REQ-F-110, TTRDM-REQ-F-111, TTRDM-REQ-F-112, TTRDM-REQ-F-113, TTRDM-REQ-F-114, TTRDM-REQ-F-115_
  - _Criteria: TTRDM-C13-AC-01, TTRDM-C13-AC-02, TTRDM-C13-AC-03, TTRDM-C13-AC-04, TTRDM-C13-AC-05, TTRDM-C13-AC-06, TTRDM-C13-AC-07, TTRDM-C13-AC-08, TTRDM-C13-AC-09, TTRDM-C13-AC-10, TTRDM-C13-AC-11, TTRDM-C13-AC-12_
  - _Golden cases: TTRDM-C13-GD-01, TTRDM-C13-GD-02, TTRDM-C13-GD-03, TTRDM-C13-GD-04, TTRDM-C13-GD-05, TTRDM-C13-GD-06, TTRDM-C13-GD-07, TTRDM-C13-GD-08, TTRDM-C13-GD-09, TTRDM-C13-GD-10, TTRDM-C13-GD-11, TTRDM-C13-GD-12, TTRDM-C13-GD-13, TTRDM-C13-GD-14, TTRDM-C13-GD-15, TTRDM-C13-GD-16, TTRDM-C13-GD-17_
  - _After: TTRDM-C13-T1, TTRDM-C13-T2, TTRDM-C13-T3, TTRDM-C13-T4, TTRDM-C13-T5_

## TTRDM-C14 Add a new transaction type (draft)

**Order of replacement:** 55 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.

- [ ] TTRDM-C14-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-116, TTRDM-REQ-F-117, TTRDM-REQ-F-118_
- [ ] TTRDM-C14-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-116, TTRDM-REQ-F-117_
  - _Rules: TTRDM-BR-143, TTRDM-BR-144, TTRDM-BR-145_
  - _After: TTRDM-C14-T1_
- [ ] TTRDM-C14-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-118_
  - _Rules: TTRDM-BR-146_
  - _After: TTRDM-C14-T1_
- [ ] TTRDM-C14-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TTRDM-REQ-F-116, TTRDM-REQ-F-117, TTRDM-REQ-F-118_
  - _Rules: TTRDM-BR-143, TTRDM-BR-144, TTRDM-BR-145, TTRDM-BR-146_
  - _After: TTRDM-C14-T1, TTRDM-C14-T2, TTRDM-C14-T3_
- [ ] TTRDM-C14-T5 [ui-modernization] Build the screen Transaction type details (S-TRANTYPE-DETAIL)
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-DETAIL.
  - button "Add this transaction type"
  - button "Save": Offered only when there is a change to save, so 'Invalid key pressed' cannot arise.
  - message "Result": Save: 'Could not lock record for update' - Changes unsuccessful, try again; 'Error updating: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'; 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'. Delete: 'Please delete associated child records first:SQLCODE' with the detail - remove the type's categories first; 'Delete failed with message:SQLCODE :' with the detail - Changes unsuccessful.
  - _Requirements: TTRDM-REQ-F-116, TTRDM-REQ-F-117, TTRDM-REQ-F-118_
  - _Rules: TTRDM-BR-143, TTRDM-BR-144, TTRDM-BR-145, TTRDM-BR-146_
  - _After: TTRDM-C14-T2, TTRDM-C14-T3, TTRDM-C14-T4_
- [ ] TTRDM-C14-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C14.json: 2 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-116, TTRDM-REQ-F-117, TTRDM-REQ-F-118_
  - _Criteria: TTRDM-C14-AC-01, TTRDM-C14-AC-02, TTRDM-C14-AC-03, TTRDM-C14-AC-04_
  - _Golden cases: TTRDM-C14-GD-01, TTRDM-C14-GD-02_
  - _After: TTRDM-C14-T1, TTRDM-C14-T2, TTRDM-C14-T3, TTRDM-C14-T4, TTRDM-C14-T5_

## TTRDM-C15 Delete a transaction type (draft)

**Order of replacement:** 56 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.

- [ ] TTRDM-C15-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-119, TTRDM-REQ-F-120, TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123_
- [ ] TTRDM-C15-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-119, TTRDM-REQ-F-120, TTRDM-REQ-F-121_
  - _Rules: TTRDM-BR-147, TTRDM-BR-148, TTRDM-BR-149_
  - _After: TTRDM-C15-T1_
- [ ] TTRDM-C15-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-122, TTRDM-REQ-F-123_
  - _Rules: TTRDM-BR-150, TTRDM-BR-151_
  - _After: TTRDM-C15-T1_
- [ ] TTRDM-C15-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TTRDM-REQ-F-119, TTRDM-REQ-F-120, TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123_
  - _Rules: TTRDM-BR-147, TTRDM-BR-148, TTRDM-BR-149, TTRDM-BR-150, TTRDM-BR-151_
  - _After: TTRDM-C15-T1, TTRDM-C15-T2, TTRDM-C15-T3_
- [ ] TTRDM-C15-T5 [ui-modernization] Build the screen Transaction type details (S-TRANTYPE-DETAIL)
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-DETAIL.
  - button "Delete"
  - dialog "Delete transaction type?"
  - button "Delete"
  - message "Result": Save: 'Could not lock record for update' - Changes unsuccessful, try again; 'Error updating: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'; 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'. Delete: 'Please delete associated child records first:SQLCODE' with the detail - remove the type's categories first; 'Delete failed with message:SQLCODE :' with the detail - Changes unsuccessful.
  - _Requirements: TTRDM-REQ-F-119, TTRDM-REQ-F-120, TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123_
  - _Rules: TTRDM-BR-147, TTRDM-BR-148, TTRDM-BR-149, TTRDM-BR-150, TTRDM-BR-151_
  - _After: TTRDM-C15-T2, TTRDM-C15-T3, TTRDM-C15-T4_
- [ ] TTRDM-C15-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C15.json: 6 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-119, TTRDM-REQ-F-120, TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123_
  - _Criteria: TTRDM-C15-AC-01, TTRDM-C15-AC-02, TTRDM-C15-AC-03, TTRDM-C15-AC-04, TTRDM-C15-AC-05_
  - _Golden cases: TTRDM-C15-GD-01, TTRDM-C15-GD-02, TTRDM-C15-GD-03, TTRDM-C15-GD-04, TTRDM-C15-GD-05, TTRDM-C15-GD-06_
  - _After: TTRDM-C15-T1, TTRDM-C15-T2, TTRDM-C15-T3, TTRDM-C15-T4, TTRDM-C15-T5_

## UP-C05 List the card cross-reference master (draft)

**Order of replacement:** 57 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, reporting only; medium risk. Follows Validate customer date of birth: they share CVACT03Y.

- [ ] UP-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT03Y (see data-contracts.md).
  - _Requirements: UP-REQ-F-017, UP-REQ-F-018, UP-REQ-F-019_
- [ ] UP-C05-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: UP-REQ-F-018, UP-REQ-F-019_
  - _Rules: UP-BR-017, UP-BR-018_
  - _After: UP-C05-T1_
- [ ] UP-C05-T3 [api] Build the scheduled job
  - UP-BR-016: A scheduled report job with read-only access to the card cross-reference store, so it can run alongside other readers. Its messages and listing go to the job's report or log output.
  - _Requirements: UP-REQ-F-017_
  - _Rules: UP-BR-016_
  - _After: UP-C05-T1, UP-C05-T2_
- [ ] UP-C05-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 3 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C05.json: 2 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: UP-REQ-F-017, UP-REQ-F-018, UP-REQ-F-019_
  - _Criteria: UP-C05-AC-01, UP-C05-AC-02, UP-C05-AC-03_
  - _Golden cases: UP-C05-GD-01, UP-C05-GD-02_
  - _After: UP-C05-T1, UP-C05-T2, UP-C05-T3_
- [ ] UP-C05-T5 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: UP-REQ-F-017, UP-REQ-F-018, UP-REQ-F-019_
  - _After: UP-C05-T1, UP-C05-T2, UP-C05-T3_

## UP-C06 List the customer master (draft)

**Order of replacement:** 58 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data, reporting only; medium risk. Follows Validate customer date of birth: they share CVCUS01Y.

- [ ] UP-C06-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVCUS01Y (see data-contracts.md).
  - _Requirements: UP-REQ-F-020, UP-REQ-F-021, UP-REQ-F-022, UP-REQ-F-023_
- [ ] UP-C06-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: UP-REQ-F-023, UP-REQ-F-021, UP-REQ-F-022_
  - _Rules: UP-BR-020, UP-BR-021, UP-BR-022_
  - _After: UP-C06-T1_
- [ ] UP-C06-T3 [api] Build the scheduled job
  - UP-BR-019: A scheduled report job with read-only access to the customer store, so it can run alongside other readers. It reads customers in customer-number order and sends its messages and listing to the job's report or log output.
  - _Requirements: UP-REQ-F-020_
  - _Rules: UP-BR-019_
  - _After: UP-C06-T1, UP-C06-T2_
- [ ] UP-C06-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C06.json: 2 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: UP-REQ-F-020, UP-REQ-F-021, UP-REQ-F-022, UP-REQ-F-023_
  - _Criteria: UP-C06-AC-01, UP-C06-AC-02, UP-C06-AC-03, UP-C06-AC-04, UP-C06-AC-05, UP-C06-AC-06_
  - _Golden cases: UP-C06-GD-01, UP-C06-GD-02_
  - _After: UP-C06-T1, UP-C06-T2, UP-C06-T3_
- [ ] UP-C06-T5 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: UP-REQ-F-020, UP-REQ-F-021, UP-REQ-F-022, UP-REQ-F-023_
  - _After: UP-C06-T1, UP-C06-T2, UP-C06-T3_

## UP-C07 Verify daily transactions against cards and accounts (draft)

**Order of replacement:** 59 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, reporting only; medium risk. Follows Validate customer date of birth: they share CVACT01Y, CVACT03Y, CVCUS01Y.

- [ ] UP-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA06Y (see data-contracts.md).
  - Working records it passes or builds: CVACT02Y, CVCUS01Y, CVTRA05Y.
  - _Requirements: UP-REQ-F-024, UP-REQ-F-025, UP-REQ-F-026, UP-REQ-F-027, UP-REQ-F-028, UP-REQ-F-029, UP-REQ-F-030, UP-REQ-F-031, UP-REQ-F-032, UP-REQ-F-033, UP-REQ-F-034, UP-REQ-F-035, UP-REQ-F-036_
- [ ] UP-C07-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: UP-BR-025.
  - _Requirements: UP-REQ-F-024, UP-REQ-F-027, UP-REQ-F-029, UP-REQ-F-030, UP-REQ-F-031, UP-REQ-F-026_
  - _Rules: UP-BR-023, UP-BR-025, UP-BR-026, UP-BR-027, UP-BR-029, UP-BR-030, UP-BR-031_
  - _After: UP-C07-T1_
- [ ] UP-C07-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: UP-REQ-F-033, UP-REQ-F-034, UP-REQ-F-035, UP-REQ-F-028, UP-REQ-F-036_
  - _Rules: UP-BR-028, UP-BR-033, UP-BR-034, UP-BR-035, UP-BR-036_
  - _After: UP-C07-T1_
- [ ] UP-C07-T4 [api] Build the service
  - UP-BR-024: A run over the day's transactions that handles one at a time, with read-only access to the card cross-reference (keyed by card number) and the account store (keyed by account ID). The customer, card and transaction stores that the legacy opens but never reads need not be accessed.
  - UP-BR-032: When the day's transactions are exhausted, the run releases its data sources and ends successfully. Running out of input is normal completion, not an error.
  - _Requirements: UP-REQ-F-025, UP-REQ-F-032_
  - _Rules: UP-BR-024, UP-BR-032_
  - _After: UP-C07-T1, UP-C07-T2, UP-C07-T3_
- [ ] UP-C07-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 14 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C07.json: 11 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: UP-REQ-F-024, UP-REQ-F-025, UP-REQ-F-026, UP-REQ-F-027, UP-REQ-F-028, UP-REQ-F-029, UP-REQ-F-030, UP-REQ-F-031, UP-REQ-F-032, UP-REQ-F-033, UP-REQ-F-034, UP-REQ-F-035, UP-REQ-F-036_
  - _Criteria: UP-C07-AC-01, UP-C07-AC-02, UP-C07-AC-03, UP-C07-AC-04, UP-C07-AC-05, UP-C07-AC-06, UP-C07-AC-07, UP-C07-AC-08, UP-C07-AC-09, UP-C07-AC-10, UP-C07-AC-11, UP-C07-AC-12, UP-C07-AC-13, UP-C07-AC-14_
  - _Golden cases: UP-C07-GD-01, UP-C07-GD-02, UP-C07-GD-03, UP-C07-GD-04, UP-C07-GD-05, UP-C07-GD-06, UP-C07-GD-07, UP-C07-GD-08, UP-C07-GD-09, UP-C07-GD-10, UP-C07-GD-11_
  - _After: UP-C07-T1, UP-C07-T2, UP-C07-T3, UP-C07-T4_
- [ ] UP-C07-T6 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: UP-REQ-F-024, UP-REQ-F-025, UP-REQ-F-026, UP-REQ-F-027, UP-REQ-F-028, UP-REQ-F-029, UP-REQ-F-030, UP-REQ-F-031, UP-REQ-F-032, UP-REQ-F-033, UP-REQ-F-034, UP-REQ-F-035, UP-REQ-F-036_
  - _After: UP-C07-T1, UP-C07-T2, UP-C07-T3, UP-C07-T4_

## UP-C04 List the card master (draft)

**Order of replacement:** 60 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, reporting only; medium risk. Follows Look up an account to view: they share CVACT02Y.

- [ ] UP-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT02Y (see data-contracts.md).
  - _Requirements: UP-REQ-F-010, UP-REQ-F-011, UP-REQ-F-012, UP-REQ-F-013, UP-REQ-F-014, UP-REQ-F-015, UP-REQ-F-016_
- [ ] UP-C04-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: UP-REQ-F-014, UP-REQ-F-015, UP-REQ-F-016, UP-REQ-F-011, UP-REQ-F-012_
  - _Rules: UP-BR-010, UP-BR-011, UP-BR-013, UP-BR-014, UP-BR-015_
  - _After: UP-C04-T1_
- [ ] UP-C04-T3 [api] Build the scheduled job
  - UP-BR-009: A scheduled report job with read-only access to the card store, so it can run while other work reads the cards. Its messages and listing go to the job's report or log output.
  - UP-BR-012: The job reads cards in sequence until there are none left. It then releases the card store and ends successfully, logging 'END OF EXECUTION OF PROGRAM CBACT02C' (or its agreed equivalent) as the completion message.
  - _Requirements: UP-REQ-F-010, UP-REQ-F-013_
  - _Rules: UP-BR-009, UP-BR-012_
  - _After: UP-C04-T1, UP-C04-T2_
- [ ] UP-C04-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C04.json: 8 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: UP-REQ-F-010, UP-REQ-F-011, UP-REQ-F-012, UP-REQ-F-013, UP-REQ-F-014, UP-REQ-F-015, UP-REQ-F-016_
  - _Criteria: UP-C04-AC-01, UP-C04-AC-02, UP-C04-AC-03, UP-C04-AC-04, UP-C04-AC-05, UP-C04-AC-06, UP-C04-AC-07, UP-C04-AC-08_
  - _Golden cases: UP-C04-GD-01, UP-C04-GD-02, UP-C04-GD-03, UP-C04-GD-04, UP-C04-GD-05, UP-C04-GD-06, UP-C04-GD-07, UP-C04-GD-08_
  - _After: UP-C04-T1, UP-C04-T2, UP-C04-T3_
- [ ] UP-C04-T5 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: UP-REQ-F-010, UP-REQ-F-011, UP-REQ-F-012, UP-REQ-F-013, UP-REQ-F-014, UP-REQ-F-015, UP-REQ-F-016_
  - _After: UP-C04-T1, UP-C04-T2, UP-C04-T3_

## CADFM-C06 Run the expired authorization purge batch with checkpoints (draft)

**Order of replacement:** 61 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Process authorization request messages from the queue: they share CIPAUDTY, CIPAUSMY.

- [ ] CADFM-C06-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CIPAUSMY (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY.
  - _Requirements: CADFM-REQ-F-034, CADFM-REQ-F-035, CADFM-REQ-F-036, CADFM-REQ-F-037, CADFM-REQ-F-038, CADFM-REQ-F-039, CADFM-REQ-F-040, CADFM-REQ-F-041_
- [ ] CADFM-C06-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CADFM-REQ-F-035, CADFM-REQ-F-040, CADFM-REQ-F-041_
  - _Rules: CADFM-BR-034, CADFM-BR-039_
  - _After: CADFM-C06-T1_
- [ ] CADFM-C06-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CADFM-REQ-F-037_
  - _Rules: CADFM-BR-036_
  - _After: CADFM-C06-T1_
- [ ] CADFM-C06-T4 [api] Build the scheduled job
  - CADFM-BR-033: A scheduled batch job in the new platform's job scheduler that runs the purge with read and delete access to the pending authorization store only.
  - CADFM-BR-035: Iterate account summaries in key order and, for each, its authorization details; decide on the summary only after all its details are assessed, then consider a checkpoint before the next account.
  - CADFM-BR-037: Job parameters for checkpoint frequency and progress-display frequency, defaulting to 5 and 10 when missing, blank or zero.
  - CADFM-BR-038: Commit the purge's deletions and persist a restart position (last account processed) whenever more accounts than the checkpoint frequency have been processed since the last commit, and once at the end, so a rerun resumes from that position.
  - _Requirements: CADFM-REQ-F-034, CADFM-REQ-F-036, CADFM-REQ-F-038, CADFM-REQ-F-039_
  - _Rules: CADFM-BR-033, CADFM-BR-035, CADFM-BR-037, CADFM-BR-038_
  - _After: CADFM-C06-T1, CADFM-C06-T2, CADFM-C06-T3_
- [ ] CADFM-C06-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C06.json: 2 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CADFM-REQ-F-034, CADFM-REQ-F-035, CADFM-REQ-F-036, CADFM-REQ-F-037, CADFM-REQ-F-038, CADFM-REQ-F-039, CADFM-REQ-F-040, CADFM-REQ-F-041_
  - _Criteria: CADFM-C06-AC-01, CADFM-C06-AC-02, CADFM-C06-AC-03, CADFM-C06-AC-04, CADFM-C06-AC-05, CADFM-C06-AC-06, CADFM-C06-AC-07, CADFM-C06-AC-08, CADFM-C06-AC-09, CADFM-C06-AC-10, CADFM-C06-AC-11, CADFM-C06-AC-12_
  - _Golden cases: CADFM-C06-GD-01, CADFM-C06-GD-02_
  - _After: CADFM-C06-T1, CADFM-C06-T2, CADFM-C06-T3, CADFM-C06-T4_

## PADBR-C02 Unload pending authorization summaries and details to GSAM files (draft)

**Order of replacement:** 62 of 144, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Process authorization request messages from the queue: they share CIPAUDTY, CIPAUSMY.

- [ ] PADBR-C02-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, IMSFUNCS, PADFLPCB, PASFLPCB, PAUTBPCB.
  - _Requirements: PADBR-REQ-F-005, PADBR-REQ-N-001, PADBR-REQ-F-006, PADBR-REQ-F-007, PADBR-REQ-F-008, PADBR-REQ-F-009, PADBR-REQ-F-010, PADBR-REQ-F-011, PADBR-REQ-F-012_
- [ ] PADBR-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: PADBR-BR-006, PADBR-BR-011.
  - _Requirements: PADBR-REQ-F-008, PADBR-REQ-F-009, PADBR-REQ-F-007, PADBR-REQ-F-012_
  - _Rules: PADBR-BR-006, PADBR-BR-007, PADBR-BR-008, PADBR-BR-011_
  - _After: PADBR-C02-T1_
- [ ] PADBR-C02-T3 [api] Build the scheduled job
  - PADBR-BR-003: A scheduled batch job that runs the summary-and-detail backup against the pending authorization store; no run-time parameters are needed.
  - PADBR-BR-004: Read the pending authorization summaries and details with non-blocking, read-only access (for example a consistent snapshot read), so that online authorization processing and other jobs keep working during the backup.
  - PADBR-BR-005: Two output targets, a summary file and a detail file, that already exist before the run, are written only by this job while it runs, and are retained (not cleaned up) whatever the outcome.
  - PADBR-BR-009: For each summary that is backed up, iterate its child authorization details in stored order and write each one to the detail file right after its summary, so the details stay grouped under their parent.
  - PADBR-BR-010: When a summary has no more details, end that summary's detail loop, log 'CHILD SEG FLAG GE : ' with the end-of-details flag, and move on to the next summary.
  - _Requirements: PADBR-REQ-F-005, PADBR-REQ-N-001, PADBR-REQ-F-006, PADBR-REQ-F-010, PADBR-REQ-F-011_
  - _Rules: PADBR-BR-003, PADBR-BR-004, PADBR-BR-005, PADBR-BR-009, PADBR-BR-010_
  - _After: PADBR-C02-T1, PADBR-C02-T2_
- [ ] PADBR-C02-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/PADBR-C02.json: 7 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: PADBR-REQ-F-005, PADBR-REQ-N-001, PADBR-REQ-F-006, PADBR-REQ-F-007, PADBR-REQ-F-008, PADBR-REQ-F-009, PADBR-REQ-F-010, PADBR-REQ-F-011, PADBR-REQ-F-012_
  - _Criteria: PADBR-C02-AC-01, PADBR-C02-AC-02, PADBR-C02-AC-03, PADBR-C02-AC-04, PADBR-C02-AC-05, PADBR-C02-AC-06, PADBR-C02-AC-07, PADBR-C02-AC-08, PADBR-C02-AC-09, PADBR-C02-AC-10_
  - _Golden cases: PADBR-C02-GD-01, PADBR-C02-GD-02, PADBR-C02-GD-03, PADBR-C02-GD-04, PADBR-C02-GD-05, PADBR-C02-GD-06, PADBR-C02-GD-07_
  - _After: PADBR-C02-T1, PADBR-C02-T2, PADBR-C02-T3_
- [ ] PADBR-C02-T5 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: PADBR-REQ-F-005, PADBR-REQ-N-001, PADBR-REQ-F-006, PADBR-REQ-F-007, PADBR-REQ-F-008, PADBR-REQ-F-009, PADBR-REQ-F-010, PADBR-REQ-F-011, PADBR-REQ-F-012_
  - _After: PADBR-C02-T1, PADBR-C02-T2, PADBR-C02-T3_

## PADBR-C03 Extract pending authorizations to root and child sequential files (draft)

**Order of replacement:** 63 of 144, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Process authorization request messages from the queue: they share CIPAUDTY, CIPAUSMY.

- [ ] PADBR-C03-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, IMSFUNCS, PAUTBPCB.
  - _Requirements: PADBR-REQ-F-013, PADBR-REQ-F-014, PADBR-REQ-F-015, PADBR-REQ-F-016, PADBR-REQ-F-017, PADBR-REQ-F-018, PADBR-REQ-F-019, PADBR-REQ-F-020, PADBR-REQ-F-021, PADBR-REQ-F-022, PADBR-REQ-F-023, PADBR-REQ-F-024_
- [ ] PADBR-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: PADBR-BR-018.
  - _Requirements: PADBR-REQ-F-020, PADBR-REQ-F-019_
  - _Rules: PADBR-BR-018, PADBR-BR-019, PADBR-BR-020_
  - _After: PADBR-C03-T1_
- [ ] PADBR-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: PADBR-REQ-F-016, PADBR-REQ-F-017, PADBR-REQ-F-022, PADBR-REQ-F-023, PADBR-REQ-F-024_
  - _Rules: PADBR-BR-015, PADBR-BR-016, PADBR-BR-022, PADBR-BR-023, PADBR-BR-024_
  - _After: PADBR-C03-T1_
- [ ] PADBR-C03-T4 [api] Build the scheduled job
  - PADBR-BR-012: A scheduled extract job with read-only access to pending authorization summaries and their details that writes two output files, the summary extract and the detail extract.
  - PADBR-BR-013: The summary extract is recreated from scratch on every run (previous one removed first) and holds one fixed-format record per authorization summary, in the format the reload expects.
  - PADBR-BR-014: The detail extract is recreated from scratch on every run and holds one fixed-format record per authorization detail, each prefixed with its parent account number as the key the reload uses to find the summary.
  - PADBR-BR-017: Open both outputs once, stream every summary in database order until the end of the data, then close both outputs; a single sequential pass, no random access needed.
  - PADBR-BR-019: For each summary whose account ID is a valid number, write the summary record and then iterate that summary's child details; summaries without a numeric account ID are skipped with their details.
  - PADBR-BR-021: Each detail record written carries the parent summary's account number followed by the full authorization detail, so the reload can reattach it to its summary by a keyed lookup on account ID.
  - _Requirements: PADBR-REQ-F-013, PADBR-REQ-F-014, PADBR-REQ-F-015, PADBR-REQ-F-018, PADBR-REQ-F-021_
  - _Rules: PADBR-BR-012, PADBR-BR-013, PADBR-BR-014, PADBR-BR-017, PADBR-BR-021_
  - _After: PADBR-C03-T1, PADBR-C03-T2, PADBR-C03-T3_
- [ ] PADBR-C03-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 16 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/PADBR-C03.json: 11 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: PADBR-REQ-F-013, PADBR-REQ-F-014, PADBR-REQ-F-015, PADBR-REQ-F-016, PADBR-REQ-F-017, PADBR-REQ-F-018, PADBR-REQ-F-019, PADBR-REQ-F-020, PADBR-REQ-F-021, PADBR-REQ-F-022, PADBR-REQ-F-023, PADBR-REQ-F-024_
  - _Criteria: PADBR-C03-AC-01, PADBR-C03-AC-02, PADBR-C03-AC-03, PADBR-C03-AC-04, PADBR-C03-AC-05, PADBR-C03-AC-06, PADBR-C03-AC-07, PADBR-C03-AC-08, PADBR-C03-AC-09, PADBR-C03-AC-10, PADBR-C03-AC-11, PADBR-C03-AC-12, PADBR-C03-AC-13, PADBR-C03-AC-14, PADBR-C03-AC-15, PADBR-C03-AC-16_
  - _Golden cases: PADBR-C03-GD-01, PADBR-C03-GD-02, PADBR-C03-GD-03, PADBR-C03-GD-04, PADBR-C03-GD-05, PADBR-C03-GD-06, PADBR-C03-GD-07, PADBR-C03-GD-08, PADBR-C03-GD-09, PADBR-C03-GD-10, PADBR-C03-GD-11_
  - _After: PADBR-C03-T1, PADBR-C03-T2, PADBR-C03-T3, PADBR-C03-T4_
- [ ] PADBR-C03-T6 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: PADBR-REQ-F-013, PADBR-REQ-F-014, PADBR-REQ-F-015, PADBR-REQ-F-016, PADBR-REQ-F-017, PADBR-REQ-F-018, PADBR-REQ-F-019, PADBR-REQ-F-020, PADBR-REQ-F-021, PADBR-REQ-F-022, PADBR-REQ-F-023, PADBR-REQ-F-024_
  - _After: PADBR-C03-T1, PADBR-C03-T2, PADBR-C03-T3, PADBR-C03-T4_

## PADBR-C04 Reload pending authorization summaries into the database (draft)

**Order of replacement:** 64 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk. Follows Process authorization request messages from the queue: they share CIPAUDTY, CIPAUSMY.

- [ ] PADBR-C04-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, IMSFUNCS, PAUTBPCB.
  - _Requirements: PADBR-REQ-F-025, PADBR-REQ-F-026, PADBR-REQ-F-027, PADBR-REQ-F-028, PADBR-REQ-F-029, PADBR-REQ-F-030, PADBR-REQ-F-031, PADBR-REQ-F-032_
- [ ] PADBR-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: PADBR-REQ-F-027, PADBR-REQ-F-028_
  - _Rules: PADBR-BR-027, PADBR-BR-028_
  - _After: PADBR-C04-T1_
- [ ] PADBR-C04-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: PADBR-REQ-F-029, PADBR-REQ-F-030, PADBR-REQ-F-031, PADBR-REQ-F-032_
  - _Rules: PADBR-BR-029, PADBR-BR-030, PADBR-BR-031, PADBR-BR-032_
  - _After: PADBR-C04-T1_
- [ ] PADBR-C04-T4 [api] Build the scheduled job
  - PADBR-BR-025: A scheduled restore job with write access to the pending authorization store that reads the summary extract and the detail extract as shared, read-only inputs.
  - PADBR-BR-026: Load in two ordered passes: insert every summary from the summary extract to its end, then every detail from the detail extract to its end, so each detail's parent summary exists before the detail is attached; close both inputs afterwards.
  - _Requirements: PADBR-REQ-F-025, PADBR-REQ-F-026_
  - _Rules: PADBR-BR-025, PADBR-BR-026_
  - _After: PADBR-C04-T1, PADBR-C04-T2, PADBR-C04-T3_
- [ ] PADBR-C04-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/PADBR-C04.json: 10 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: PADBR-REQ-F-025, PADBR-REQ-F-026, PADBR-REQ-F-027, PADBR-REQ-F-028, PADBR-REQ-F-029, PADBR-REQ-F-030, PADBR-REQ-F-031, PADBR-REQ-F-032_
  - _Criteria: PADBR-C04-AC-01, PADBR-C04-AC-02, PADBR-C04-AC-03, PADBR-C04-AC-04, PADBR-C04-AC-05, PADBR-C04-AC-06, PADBR-C04-AC-07, PADBR-C04-AC-08_
  - _Golden cases: PADBR-C04-GD-01, PADBR-C04-GD-02, PADBR-C04-GD-03, PADBR-C04-GD-04, PADBR-C04-GD-05, PADBR-C04-GD-06, PADBR-C04-GD-07, PADBR-C04-GD-08, PADBR-C04-GD-09, PADBR-C04-GD-10_
  - _After: PADBR-C04-T1, PADBR-C04-T2, PADBR-C04-T3, PADBR-C04-T4_
- [ ] PADBR-C04-T6 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: PADBR-REQ-F-025, PADBR-REQ-F-026, PADBR-REQ-F-027, PADBR-REQ-F-028, PADBR-REQ-F-029, PADBR-REQ-F-030, PADBR-REQ-F-031, PADBR-REQ-F-032_
  - _After: PADBR-C04-T1, PADBR-C04-T2, PADBR-C04-T3, PADBR-C04-T4_

## PADBR-C05 Reload pending authorization details under their summaries (draft)

**Order of replacement:** 65 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk. Follows Process authorization request messages from the queue: they share CIPAUDTY, CIPAUSMY.

- [ ] PADBR-C05-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, IMSFUNCS, PAUTBPCB.
  - _Requirements: PADBR-REQ-F-033, PADBR-REQ-F-034, PADBR-REQ-F-035, PADBR-REQ-F-036, PADBR-REQ-F-037, PADBR-REQ-F-038, PADBR-REQ-F-039_
- [ ] PADBR-C05-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: PADBR-REQ-F-033, PADBR-REQ-F-034, PADBR-REQ-F-036, PADBR-REQ-F-037_
  - _Rules: PADBR-BR-033, PADBR-BR-034, PADBR-BR-036_
  - _After: PADBR-C05-T1_
- [ ] PADBR-C05-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: PADBR-REQ-F-035, PADBR-REQ-F-038_
  - _Rules: PADBR-BR-035, PADBR-BR-037_
  - _After: PADBR-C05-T1_
- [ ] PADBR-C05-T4 [api] Build the scheduled job
  - PADBR-BR-038: Read the detail extract sequentially and treat end of input as the normal end of the detail pass, after which the inputs are closed and the restore finishes.
  - _Requirements: PADBR-REQ-F-039_
  - _Rules: PADBR-BR-038_
  - _After: PADBR-C05-T1, PADBR-C05-T2, PADBR-C05-T3_
- [ ] PADBR-C05-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/PADBR-C05.json: 10 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: PADBR-REQ-F-033, PADBR-REQ-F-034, PADBR-REQ-F-035, PADBR-REQ-F-036, PADBR-REQ-F-037, PADBR-REQ-F-038, PADBR-REQ-F-039_
  - _Criteria: PADBR-C05-AC-01, PADBR-C05-AC-02, PADBR-C05-AC-03, PADBR-C05-AC-04, PADBR-C05-AC-05, PADBR-C05-AC-06, PADBR-C05-AC-07_
  - _Golden cases: PADBR-C05-GD-01, PADBR-C05-GD-02, PADBR-C05-GD-03, PADBR-C05-GD-04, PADBR-C05-GD-05, PADBR-C05-GD-06, PADBR-C05-GD-07, PADBR-C05-GD-08, PADBR-C05-GD-09, PADBR-C05-GD-10_
  - _After: PADBR-C05-T1, PADBR-C05-T2, PADBR-C05-T3, PADBR-C05-T4_
- [ ] PADBR-C05-T6 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: PADBR-REQ-F-033, PADBR-REQ-F-034, PADBR-REQ-F-035, PADBR-REQ-F-036, PADBR-REQ-F-037, PADBR-REQ-F-038, PADBR-REQ-F-039_
  - _After: PADBR-C05-T1, PADBR-C05-T2, PADBR-C05-T3, PADBR-C05-T4_

## TTRDM-C01 Batch maintenance of transaction types (draft)

**Order of replacement:** 66 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Select a row action and edit a description: they share TRANSACTION_TYPE.

- [ ] TTRDM-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): TRANSACTION_TYPE (see data-contracts.md).
  - _Requirements: TTRDM-REQ-F-001, TTRDM-REQ-F-002, TTRDM-REQ-F-003, TTRDM-REQ-F-004, TTRDM-REQ-F-005, TTRDM-REQ-F-006, TTRDM-REQ-F-007, TTRDM-REQ-F-008, TTRDM-REQ-F-009, TTRDM-REQ-N-001_
- [ ] TTRDM-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-001, TTRDM-REQ-F-002, TTRDM-REQ-F-003, TTRDM-REQ-F-004, TTRDM-REQ-F-006, TTRDM-REQ-F-007, TTRDM-REQ-F-008_
  - _Rules: TTRDM-BR-001, TTRDM-BR-002, TTRDM-BR-003, TTRDM-BR-004, TTRDM-BR-006, TTRDM-BR-007, TTRDM-BR-008_
  - _After: TTRDM-C01-T1_
- [ ] TTRDM-C01-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-005, TTRDM-REQ-F-009, TTRDM-REQ-N-001_
  - _Rules: TTRDM-BR-005, TTRDM-BR-009, TTRDM-BR-010_
  - _After: TTRDM-C01-T1_
- [ ] TTRDM-C01-T4 [api] Build the scheduled job
  - Build the scheduled job: COBTUPDT in the legacy source.
  - _Requirements: TTRDM-REQ-F-001, TTRDM-REQ-F-002, TTRDM-REQ-F-003, TTRDM-REQ-F-004, TTRDM-REQ-F-005, TTRDM-REQ-F-006, TTRDM-REQ-F-007, TTRDM-REQ-F-008, TTRDM-REQ-F-009, TTRDM-REQ-N-001_
  - _Rules: TTRDM-BR-001, TTRDM-BR-002, TTRDM-BR-003, TTRDM-BR-004, TTRDM-BR-005, TTRDM-BR-006, TTRDM-BR-007, TTRDM-BR-008, TTRDM-BR-009, TTRDM-BR-010_
  - _After: TTRDM-C01-T1, TTRDM-C01-T2, TTRDM-C01-T3_
- [ ] TTRDM-C01-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C01.json: 12 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-001, TTRDM-REQ-F-002, TTRDM-REQ-F-003, TTRDM-REQ-F-004, TTRDM-REQ-F-005, TTRDM-REQ-F-006, TTRDM-REQ-F-007, TTRDM-REQ-F-008, TTRDM-REQ-F-009, TTRDM-REQ-N-001_
  - _Criteria: TTRDM-C01-AC-01, TTRDM-C01-AC-02, TTRDM-C01-AC-03, TTRDM-C01-AC-04, TTRDM-C01-AC-05, TTRDM-C01-AC-06, TTRDM-C01-AC-07, TTRDM-C01-AC-08, TTRDM-C01-AC-09, TTRDM-C01-AC-10_
  - _Golden cases: TTRDM-C01-GD-01, TTRDM-C01-GD-02, TTRDM-C01-GD-03, TTRDM-C01-GD-04, TTRDM-C01-GD-05, TTRDM-C01-GD-06, TTRDM-C01-GD-07, TTRDM-C01-GD-08, TTRDM-C01-GD-09, TTRDM-C01-GD-10, TTRDM-C01-GD-11, TTRDM-C01-GD-12_
  - _After: TTRDM-C01-T1, TTRDM-C01-T2, TTRDM-C01-T3, TTRDM-C01-T4_

## TIRC-C02 Consolidate transactions into the transaction master (draft)

**Order of replacement:** 67 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk.

- [ ] TIRC-C02-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TIRC-REQ-F-015_
  - _Rules: TIRC-BR-014_
- [ ] TIRC-C02-T2 [api] Build the scheduled job
  - TIRC-BR-015: Make the merge atomic. Write the combined set to a staging area, publish it as the new version only when the merge succeeds, and discard the staging output when it fails.
  - TIRC-BR-016: After a successful merge, load (upsert) every combined record into the transaction master store, keyed by transaction ID.
  - _Requirements: TIRC-REQ-F-016, TIRC-REQ-F-017, TIRC-REQ-F-018_
  - _Rules: TIRC-BR-015, TIRC-BR-016_
  - _After: TIRC-C02-T1_
- [ ] TIRC-C02-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C02.json: 1 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-015, TIRC-REQ-F-016, TIRC-REQ-F-017, TIRC-REQ-F-018_
  - _Criteria: TIRC-C02-AC-01, TIRC-C02-AC-02, TIRC-C02-AC-03, TIRC-C02-AC-04_
  - _Golden cases: TIRC-C02-GD-01_
  - _After: TIRC-C02-T1, TIRC-C02-T2_

## PADBR-C01 Full image unload of the pending authorization database (draft)

**Order of replacement:** 68 of 144, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk.

- [ ] PADBR-C01-T1 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: PADBR-REQ-F-002, PADBR-REQ-F-003, PADBR-REQ-F-004_
  - _Rules: PADBR-BR-002_
- [ ] PADBR-C01-T2 [api] Build the scheduled job
  - PADBR-BR-001: A scheduled backup job that exports every pending authorization summary and detail (with whatever indexes the store keeps) to a single backup artifact in one consistent read, without locking out online authorization work while it runs (a snapshot or read-consistent export).
  - _Requirements: PADBR-REQ-F-001_
  - _Rules: PADBR-BR-001_
  - _After: PADBR-C01-T1_
- [ ] PADBR-C01-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 3 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/PADBR-C01.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: PADBR-REQ-F-001, PADBR-REQ-F-002, PADBR-REQ-F-003, PADBR-REQ-F-004_
  - _Criteria: PADBR-C01-AC-01, PADBR-C01-AC-02, PADBR-C01-AC-03_
  - _Golden cases: PADBR-C01-GD-01, PADBR-C01-GD-02_
  - _After: PADBR-C01-T1, PADBR-C01-T2_
- [ ] PADBR-C01-T4 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: PADBR-REQ-F-001, PADBR-REQ-F-002, PADBR-REQ-F-003, PADBR-REQ-F-004_
  - _After: PADBR-C01-T1, PADBR-C01-T2_

## SSOU-C01 Load account and customer masters (draft)

**Order of replacement:** 69 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data, record updates; medium risk.

- [ ] SSOU-C01-T1 [api] Build the scheduled job
  - SSOU-BR-001: An operator-run or scheduled bulk-load job that empties the accounts table, or truncates and recreates it, and then inserts every 300-character source record with the 11-character account ID as the primary key. It should run as one unit of work, so that a failed load leaves no half-filled table, and it should report how many records it read and how many it loaded.
  - SSOU-BR-002: A bulk-load job that inserts every customer record from the source extract into the existing customers table, keyed on customer ID. The table stays readable by other processes while the job runs. The job should report how many records it read and loaded, and list any key collisions.
  - _Requirements: SSOU-REQ-F-001, SSOU-REQ-F-002_
  - _Rules: SSOU-BR-001, SSOU-BR-002_
- [ ] SSOU-C01-T2 [test-generation] Write a test for every acceptance criterion
  - 2 acceptance criteria, each a test named by its ID.
  - _Requirements: SSOU-REQ-F-001, SSOU-REQ-F-002_
  - _Criteria: SSOU-C01-AC-01, SSOU-C01-AC-02_
  - _After: SSOU-C01-T1_
- [ ] SSOU-C01-T3 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: SSOU-REQ-F-001, SSOU-REQ-F-002_
  - _After: SSOU-C01-T1_

## SSOU-C02 Load card master and its account index (draft)

**Order of replacement:** 70 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk.

- [ ] SSOU-C02-T1 [api] Build the scheduled job
  - SSOU-BR-003: A maintenance job that puts card access in the online services into a maintenance state, or uses a swap-in table, then replaces the cards table with every 150-byte source record keyed on the 16-character card number, and restores access at the end, including when the load fails. One transaction, or a shadow table that is renamed into place, keeps readers from ever seeing a partial load.
  - SSOU-BR-004: A non-unique secondary index on the account number column of the cards table, which the database maintains on every insert and update. It is created with the table, or rebuilt after the bulk load, so no separate index-build step is needed.
  - _Requirements: SSOU-REQ-F-003, SSOU-REQ-F-004_
  - _Rules: SSOU-BR-003, SSOU-BR-004_
- [ ] SSOU-C02-T2 [test-generation] Write a test for every acceptance criterion
  - 2 acceptance criteria, each a test named by its ID.
  - _Requirements: SSOU-REQ-F-003, SSOU-REQ-F-004_
  - _Criteria: SSOU-C02-AC-01, SSOU-C02-AC-02_
  - _After: SSOU-C02-T1_
- [ ] SSOU-C02-T3 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: SSOU-REQ-F-003, SSOU-REQ-F-004_
  - _After: SSOU-C02-T1_

## SSOU-C03 Load card cross-reference and its account index (draft)

**Order of replacement:** 71 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk.

- [ ] SSOU-C03-T1 [api] Build the scheduled job
  - SSOU-BR-005: A bulk-load job that empties the card cross-reference table and inserts every 50-character source record, with the 16-character card number as the primary key and the account ID and customer ID as columns. It runs as one unit of work and reports how many records it read and loaded.
  - SSOU-BR-006: A non-unique secondary index on the account ID column of the cross-reference table, which the database maintains automatically, so that finding cards by account is a plain indexed query. The fixed source position of the account ID (position 26) matters only to the parser that reads the source file.
  - _Requirements: SSOU-REQ-F-005, SSOU-REQ-F-006_
  - _Rules: SSOU-BR-005, SSOU-BR-006_
- [ ] SSOU-C03-T2 [test-generation] Write a test for every acceptance criterion
  - 2 acceptance criteria, each a test named by its ID.
  - _Requirements: SSOU-REQ-F-005, SSOU-REQ-F-006_
  - _Criteria: SSOU-C03-AC-01, SSOU-C03-AC-02_
  - _After: SSOU-C03-T1_
- [ ] SSOU-C03-T3 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: SSOU-REQ-F-005, SSOU-REQ-F-006_
  - _After: SSOU-C03-T1_

## TTRDM-C17 Apply batch maintenance and extract transaction reference data (draft)

**Order of replacement:** 72 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk.

- [ ] TTRDM-C17-T1 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-N-005_
  - _Rules: TTRDM-BR-164, TTRDM-BR-165_
- [ ] TTRDM-C17-T2 [api] Build the scheduled job
  - TTRDM-BR-159: A weekly scheduled job reads a file of add, update and delete requests, applies them to the transaction type table without locking other readers out of the request file, and writes a per-request processing log the operations team can read.
  - TTRDM-BR-160: A full extract of the transaction type table, sorted by type code, written to a new output that replaces the previous one. It runs only if every earlier step of the job succeeded.
  - TTRDM-BR-161: A fixed-width output formatter for transaction types: a 2-character code, the description padded to 50 characters, and an 8-character '0' filler, 60 characters in all. This keeps the extract compatible with its existing consumers.
  - TTRDM-BR-162: A full extract of the transaction category table, sorted by type code then category code, written to a new output. It runs unless an earlier step ended worse than a warning (return code above 4).
  - TTRDM-BR-163: A fixed-width output formatter for transaction categories: a 2-character type code, a 4-character category code, the description padded to 50 characters, and a 4-character '0' filler, 60 characters in all.
  - _Requirements: TTRDM-REQ-F-131, TTRDM-REQ-F-132, TTRDM-REQ-F-133, TTRDM-REQ-F-134, TTRDM-REQ-F-135_
  - _Rules: TTRDM-BR-159, TTRDM-BR-160, TTRDM-BR-161, TTRDM-BR-162, TTRDM-BR-163_
  - _After: TTRDM-C17-T1_
- [ ] TTRDM-C17-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C17.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-131, TTRDM-REQ-F-132, TTRDM-REQ-F-133, TTRDM-REQ-F-134, TTRDM-REQ-F-135, TTRDM-REQ-N-005_
  - _Criteria: TTRDM-C17-AC-01, TTRDM-C17-AC-02, TTRDM-C17-AC-03, TTRDM-C17-AC-04, TTRDM-C17-AC-05, TTRDM-C17-AC-06, TTRDM-C17-AC-07, TTRDM-C17-AC-08, TTRDM-C17-AC-09_
  - _Golden cases: TTRDM-C17-GD-01, TTRDM-C17-GD-02_
  - _After: TTRDM-C17-T1, TTRDM-C17-T2_

## TTRDM-C18 Load and back up transaction reference files (draft)

**Order of replacement:** 73 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk.

- [ ] TTRDM-C18-T1 [api] Build the scheduled job
  - TTRDM-BR-166: Before the load, clear the transaction type lookup completely, keyed by the 2-character type code, so that it ends up holding only the incoming records. A truncate-and-reload, or loading a new table and swapping it in, does this.
  - TTRDM-BR-167: A bulk load of every transaction type record from the reference extract into the lookup store, run in one transaction or under an exclusive lock, so that readers never see a half-loaded table. The source stays readable by others.
  - TTRDM-BR-168: A bulk load of every transaction category record from the reference extract into the keyed category lookup, under the same exclusive, all-or-nothing load as the transaction types.
  - TTRDM-BR-169: A versioned backup of the transaction type reference data, kept as a new dated version in a retained backup series. Take it only when the backup location was set up successfully, and skip it otherwise.
  - TTRDM-BR-170: A versioned backup of the transaction category reference data as a new version in its retained backup series. Take it only if every earlier set-up step succeeded.
  - TTRDM-BR-171: A versioned backup of the disclosure group reference data as a new version in its retained backup series. Take it only if every earlier set-up step succeeded.
  - _Requirements: TTRDM-REQ-F-136, TTRDM-REQ-F-137, TTRDM-REQ-F-138, TTRDM-REQ-F-139, TTRDM-REQ-F-140, TTRDM-REQ-F-141_
  - _Rules: TTRDM-BR-166, TTRDM-BR-167, TTRDM-BR-168, TTRDM-BR-169, TTRDM-BR-170, TTRDM-BR-171_
- [ ] TTRDM-C18-T2 [test-generation] Write a test for every acceptance criterion
  - 10 acceptance criteria, each a test named by its ID.
  - _Requirements: TTRDM-REQ-F-136, TTRDM-REQ-F-137, TTRDM-REQ-F-138, TTRDM-REQ-F-139, TTRDM-REQ-F-140, TTRDM-REQ-F-141_
  - _Criteria: TTRDM-C18-AC-01, TTRDM-C18-AC-02, TTRDM-C18-AC-03, TTRDM-C18-AC-04, TTRDM-C18-AC-05, TTRDM-C18-AC-06, TTRDM-C18-AC-07, TTRDM-C18-AC-08, TTRDM-C18-AC-09, TTRDM-C18-AC-10_
  - _After: TTRDM-C18-T1_

## UP-C10 Define the customer master file (draft)

**Order of replacement:** 74 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk.

- [ ] UP-C10-T1 [api] Build the scheduled job
  - UP-BR-046: A schema migration that creates the customer table (or collection) with the customer number (the legacy 10-character key) as primary key, so lookups by customer number are direct. The legacy fixed 500-byte record and its separate data and index parts are replaced by the database's own storage and index.
  - _Requirements: UP-REQ-F-046_
  - _Rules: UP-BR-046_
- [ ] UP-C10-T2 [test-generation] Write a test for every acceptance criterion
  - 1 acceptance criteria, each a test named by its ID.
  - _Requirements: UP-REQ-F-046_
  - _Criteria: UP-C10-AC-01_
  - _After: UP-C10-T1_
- [ ] UP-C10-T3 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: UP-REQ-F-046_
  - _After: UP-C10-T1_

## ABTP-C01 Export account master extracts (draft)

**Order of replacement:** 75 of 144, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk.

- [ ] ABTP-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y (see data-contracts.md).
  - Working records it passes or builds: CODATECN.
  - _Requirements: ABTP-REQ-F-001, ABTP-REQ-F-002, ABTP-REQ-F-003, ABTP-REQ-F-004, ABTP-REQ-F-005, ABTP-REQ-F-006, ABTP-REQ-F-007, ABTP-REQ-F-008, ABTP-REQ-F-009_
- [ ] ABTP-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: ABTP-BR-007.
  - _Requirements: ABTP-REQ-F-004, ABTP-REQ-F-005, ABTP-REQ-F-006_
  - _Rules: ABTP-BR-004, ABTP-BR-005, ABTP-BR-006, ABTP-BR-007_
  - _After: ABTP-C01-T1_
- [ ] ABTP-C01-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-008, ABTP-REQ-F-009_
  - _Rules: ABTP-BR-009, ABTP-BR-010_
  - _After: ABTP-C01-T1_
- [ ] ABTP-C01-T4 [api] Build the scheduled job
  - ABTP-BR-001: A scheduled export that reads every account in turn and writes, for each account, one full account extract row, one cycle-balance row and two short rows (id and status; id, balance, credit limit and reissue year) for downstream consumers. The downstream format contract decides the record shapes.
  - ABTP-BR-002: Map each successfully read account straight to the status extract (id, active status) and the balance extract (id, current balance, credit limit, reissue year). The only transformation is taking the year from the reissue date.
  - ABTP-BR-003: A field-for-field mapping from the account record to the full extract row. Values are copied unchanged, so the mapping can be checked by comparing the source with the extract.
  - ABTP-BR-008: The export iterates over the whole account master and finishes normally when no accounts remain, closing its source. No end-of-file status handling is needed beyond the end of the iteration.
  - _Requirements: ABTP-REQ-F-001, ABTP-REQ-F-002, ABTP-REQ-F-003, ABTP-REQ-F-007_
  - _Rules: ABTP-BR-001, ABTP-BR-002, ABTP-BR-003, ABTP-BR-008_
  - _After: ABTP-C01-T1, ABTP-C01-T2, ABTP-C01-T3_
- [ ] ABTP-C01-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 14 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C01.json: 8 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-001, ABTP-REQ-F-002, ABTP-REQ-F-003, ABTP-REQ-F-004, ABTP-REQ-F-005, ABTP-REQ-F-006, ABTP-REQ-F-007, ABTP-REQ-F-008, ABTP-REQ-F-009_
  - _Criteria: ABTP-C01-AC-01, ABTP-C01-AC-02, ABTP-C01-AC-03, ABTP-C01-AC-04, ABTP-C01-AC-05, ABTP-C01-AC-06, ABTP-C01-AC-07, ABTP-C01-AC-08, ABTP-C01-AC-09, ABTP-C01-AC-10, ABTP-C01-AC-11, ABTP-C01-AC-12, ABTP-C01-AC-13, ABTP-C01-AC-14_
  - _Golden cases: ABTP-C01-GD-01, ABTP-C01-GD-02, ABTP-C01-GD-03, ABTP-C01-GD-04, ABTP-C01-GD-05, ABTP-C01-GD-06, ABTP-C01-GD-07, ABTP-C01-GD-08_
  - _After: ABTP-C01-T1, ABTP-C01-T2, ABTP-C01-T3, ABTP-C01-T4_
- [ ] ABTP-C01-T6 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-001, ABTP-REQ-F-002, ABTP-REQ-F-003, ABTP-REQ-F-004, ABTP-REQ-F-005, ABTP-REQ-F-006, ABTP-REQ-F-007, ABTP-REQ-F-008, ABTP-REQ-F-009_
  - _After: ABTP-C01-T1, ABTP-C01-T2, ABTP-C01-T3, ABTP-C01-T4_

## ABTP-C02 Calculate and post monthly interest (draft)

**Order of replacement:** 76 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] ABTP-C02-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA01Y, CVTRA02Y, CVTRA05Y (see data-contracts.md).
  - _Requirements: ABTP-REQ-F-010, ABTP-REQ-F-011, ABTP-REQ-F-012, ABTP-REQ-F-013, ABTP-REQ-F-014, ABTP-REQ-F-015, ABTP-REQ-F-016, ABTP-REQ-F-017, ABTP-REQ-F-018, ABTP-REQ-F-019, ABTP-REQ-F-020, ABTP-REQ-F-021, ABTP-REQ-F-022, ABTP-REQ-F-023, ABTP-REQ-F-024_
- [ ] ABTP-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: ABTP-BR-017.
  - _Requirements: ABTP-REQ-F-011, ABTP-REQ-F-012, ABTP-REQ-F-013, ABTP-REQ-F-014, ABTP-REQ-F-015, ABTP-REQ-F-018, ABTP-REQ-F-020, ABTP-REQ-F-021, ABTP-REQ-F-016_
  - _Rules: ABTP-BR-012, ABTP-BR-013, ABTP-BR-014, ABTP-BR-015, ABTP-BR-016, ABTP-BR-017, ABTP-BR-019, ABTP-BR-021, ABTP-BR-022_
  - _After: ABTP-C02-T1_
- [ ] ABTP-C02-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-022, ABTP-REQ-F-023, ABTP-REQ-F-024_
  - _Rules: ABTP-BR-023, ABTP-BR-024, ABTP-BR-025_
  - _After: ABTP-C02-T1_
- [ ] ABTP-C02-T4 [api] Build the scheduled job
  - ABTP-BR-011: A monthly scheduled job that streams category balances ordered by account, transaction type and category, keeps a running count for the run log, and processes each one until none remain. The ordering is what lets interest be totalled per account.
  - ABTP-BR-018: Control-break bookkeeping: the first record of the run opens the first account group, and nothing is posted for a previous account. If the new application groups records by account, it does not need this flag.
  - ABTP-BR-020: On each new account group, start the interest total at 0 and fetch the account record and its card cross-reference by account id (keyed lookups). The interest transactions then carry the card number, and the account can be updated at the end of the group.
  - _Requirements: ABTP-REQ-F-010, ABTP-REQ-F-017, ABTP-REQ-F-019_
  - _Rules: ABTP-BR-011, ABTP-BR-018, ABTP-BR-020_
  - _After: ABTP-C02-T1, ABTP-C02-T2, ABTP-C02-T3_
- [ ] ABTP-C02-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 20 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C02.json: 23 cases, 7 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-010, ABTP-REQ-F-011, ABTP-REQ-F-012, ABTP-REQ-F-013, ABTP-REQ-F-014, ABTP-REQ-F-015, ABTP-REQ-F-016, ABTP-REQ-F-017, ABTP-REQ-F-018, ABTP-REQ-F-019, ABTP-REQ-F-020, ABTP-REQ-F-021, ABTP-REQ-F-022, ABTP-REQ-F-023, ABTP-REQ-F-024_
  - _Criteria: ABTP-C02-AC-01, ABTP-C02-AC-02, ABTP-C02-AC-03, ABTP-C02-AC-04, ABTP-C02-AC-05, ABTP-C02-AC-06, ABTP-C02-AC-07, ABTP-C02-AC-08, ABTP-C02-AC-09, ABTP-C02-AC-10, ABTP-C02-AC-11, ABTP-C02-AC-12, ABTP-C02-AC-13, ABTP-C02-AC-14, ABTP-C02-AC-15, ABTP-C02-AC-16, ABTP-C02-AC-17, ABTP-C02-AC-18, ABTP-C02-AC-19, ABTP-C02-AC-20_
  - _Golden cases: ABTP-C02-GD-01, ABTP-C02-GD-02, ABTP-C02-GD-03, ABTP-C02-GD-04, ABTP-C02-GD-05, ABTP-C02-GD-06, ABTP-C02-GD-07, ABTP-C02-GD-08, ABTP-C02-GD-09, ABTP-C02-GD-10, ABTP-C02-GD-11, ABTP-C02-GD-12, ABTP-C02-GD-13, ABTP-C02-GD-14, ABTP-C02-GD-15, ABTP-C02-GD-16, ABTP-C02-GD-17, ABTP-C02-GD-18, ABTP-C02-GD-19, ABTP-C02-GD-20, ABTP-C02-GD-21, ABTP-C02-GD-22, ABTP-C02-GD-23_
  - _After: ABTP-C02-T1, ABTP-C02-T2, ABTP-C02-T3, ABTP-C02-T4_
- [ ] ABTP-C02-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-010, ABTP-REQ-F-011, ABTP-REQ-F-012, ABTP-REQ-F-013, ABTP-REQ-F-014, ABTP-REQ-F-015, ABTP-REQ-F-016, ABTP-REQ-F-017, ABTP-REQ-F-018, ABTP-REQ-F-019, ABTP-REQ-F-020, ABTP-REQ-F-021, ABTP-REQ-F-022, ABTP-REQ-F-023, ABTP-REQ-F-024_
  - _After: ABTP-C02-T1, ABTP-C02-T2, ABTP-C02-T3, ABTP-C02-T4_

## ABTP-C03 Validate daily transactions (draft)

**Order of replacement:** 77 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] ABTP-C03-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA01Y, CVTRA05Y, CVTRA06Y (see data-contracts.md).
  - _Requirements: ABTP-REQ-F-025, ABTP-REQ-F-026, ABTP-REQ-F-027, ABTP-REQ-F-028, ABTP-REQ-F-029, ABTP-REQ-F-030, ABTP-REQ-F-031_
- [ ] ABTP-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-026, ABTP-REQ-F-027, ABTP-REQ-F-028, ABTP-REQ-F-029, ABTP-REQ-F-030, ABTP-REQ-F-031_
  - _Rules: ABTP-BR-027, ABTP-BR-028, ABTP-BR-029, ABTP-BR-030, ABTP-BR-031, ABTP-BR-032, ABTP-BR-033, ABTP-BR-034, ABTP-BR-035, ABTP-BR-036, ABTP-BR-037, ABTP-BR-038, ABTP-BR-039_
  - _After: ABTP-C03-T1_
- [ ] ABTP-C03-T3 [api] Build the scheduled job
  - ABTP-BR-026: The validation result belongs to one transaction: create a fresh result (code 0, blank description) for every transaction so that no reason carries over from the one before.
  - _Requirements: ABTP-REQ-F-025_
  - _Rules: ABTP-BR-026_
  - _After: ABTP-C03-T1, ABTP-C03-T2_
- [ ] ABTP-C03-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 27 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C03.json: 31 cases, 27 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-025, ABTP-REQ-F-026, ABTP-REQ-F-027, ABTP-REQ-F-028, ABTP-REQ-F-029, ABTP-REQ-F-030, ABTP-REQ-F-031_
  - _Criteria: ABTP-C03-AC-01, ABTP-C03-AC-02, ABTP-C03-AC-03, ABTP-C03-AC-04, ABTP-C03-AC-05, ABTP-C03-AC-06, ABTP-C03-AC-07, ABTP-C03-AC-08, ABTP-C03-AC-09, ABTP-C03-AC-10, ABTP-C03-AC-11, ABTP-C03-AC-12, ABTP-C03-AC-13, ABTP-C03-AC-14, ABTP-C03-AC-15, ABTP-C03-AC-16, ABTP-C03-AC-17, ABTP-C03-AC-18, ABTP-C03-AC-19, ABTP-C03-AC-20, ABTP-C03-AC-21, ABTP-C03-AC-22, ABTP-C03-AC-23, ABTP-C03-AC-24, ABTP-C03-AC-25, ABTP-C03-AC-26, ABTP-C03-AC-27_
  - _Golden cases: ABTP-C03-GD-01, ABTP-C03-GD-02, ABTP-C03-GD-03, ABTP-C03-GD-04, ABTP-C03-GD-05, ABTP-C03-GD-06, ABTP-C03-GD-07, ABTP-C03-GD-08, ABTP-C03-GD-09, ABTP-C03-GD-10, ABTP-C03-GD-11, ABTP-C03-GD-12, ABTP-C03-GD-13, ABTP-C03-GD-14, ABTP-C03-GD-15, ABTP-C03-GD-16, ABTP-C03-GD-17, ABTP-C03-GD-18, ABTP-C03-GD-19, ABTP-C03-GD-20, ABTP-C03-GD-21, ABTP-C03-GD-22, ABTP-C03-GD-23, ABTP-C03-GD-24, ABTP-C03-GD-25, ABTP-C03-GD-26, ABTP-C03-GD-27, ABTP-C03-GD-28, ABTP-C03-GD-29, ABTP-C03-GD-30, ABTP-C03-GD-31_
  - _After: ABTP-C03-T1, ABTP-C03-T2, ABTP-C03-T3_
- [ ] ABTP-C03-T5 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-025, ABTP-REQ-F-026, ABTP-REQ-F-027, ABTP-REQ-F-028, ABTP-REQ-F-029, ABTP-REQ-F-030, ABTP-REQ-F-031_
  - _After: ABTP-C03-T1, ABTP-C03-T2, ABTP-C03-T3_

## ABTP-C04 Post daily transactions (draft)

**Order of replacement:** 78 of 144, money, security and audit. Money, security or audit, so last: it touches audit, card data, money, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] ABTP-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA01Y, CVTRA05Y, CVTRA06Y (see data-contracts.md).
  - _Requirements: ABTP-REQ-F-032, ABTP-REQ-F-033, ABTP-REQ-F-034, ABTP-REQ-F-035, ABTP-REQ-F-036, ABTP-REQ-F-037, ABTP-REQ-F-038, ABTP-REQ-F-039, ABTP-REQ-F-040, ABTP-REQ-F-041, ABTP-REQ-F-042, ABTP-REQ-F-043, ABTP-REQ-F-044, ABTP-REQ-F-045, ABTP-REQ-F-046, ABTP-REQ-F-047, ABTP-REQ-F-048, ABTP-REQ-F-049_
- [ ] ABTP-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-033, ABTP-REQ-F-034, ABTP-REQ-F-036, ABTP-REQ-F-037, ABTP-REQ-F-040, ABTP-REQ-F-041, ABTP-REQ-F-043, ABTP-REQ-F-045, ABTP-REQ-F-046_
  - _Rules: ABTP-BR-041, ABTP-BR-042, ABTP-BR-043, ABTP-BR-045, ABTP-BR-046, ABTP-BR-049, ABTP-BR-050, ABTP-BR-052, ABTP-BR-054, ABTP-BR-055_
  - _After: ABTP-C04-T1_
- [ ] ABTP-C04-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-038, ABTP-REQ-F-039, ABTP-REQ-F-042, ABTP-REQ-F-047, ABTP-REQ-F-049, ABTP-REQ-F-048_
  - _Rules: ABTP-BR-047, ABTP-BR-048, ABTP-BR-051, ABTP-BR-056, ABTP-BR-057, ABTP-BR-058_
  - _After: ABTP-C04-T1_
- [ ] ABTP-C04-T4 [api] Build the scheduled job
  - ABTP-BR-040: A nightly scheduled job that goes through the day's transaction feed in order, adds one to a processed counter for each transaction, validates it, and finishes at the end of the feed.
  - ABTP-BR-042: Posting is one unit of work in a fixed order: category balance, then account, then posted transaction. The new application should make the three updates succeed or fail together.
  - ABTP-BR-044: A keyed lookup of the category balance by account id (from the card cross-reference), transaction type and transaction category, creating the balance when it does not exist.
  - ABTP-BR-053: Take the processing timestamp from the system clock and format it as YYYY-MM-DD-HH.MM.SS followed by the hundredths of a second and '0000'. Store it as a timestamp, and use this text form only where a consumer needs it.
  - _Requirements: ABTP-REQ-F-032, ABTP-REQ-F-035, ABTP-REQ-F-044_
  - _Rules: ABTP-BR-040, ABTP-BR-044, ABTP-BR-053_
  - _After: ABTP-C04-T1, ABTP-C04-T2, ABTP-C04-T3_
- [ ] ABTP-C04-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 26 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C04.json: 24 cases, 13 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-032, ABTP-REQ-F-033, ABTP-REQ-F-034, ABTP-REQ-F-035, ABTP-REQ-F-036, ABTP-REQ-F-037, ABTP-REQ-F-038, ABTP-REQ-F-039, ABTP-REQ-F-040, ABTP-REQ-F-041, ABTP-REQ-F-042, ABTP-REQ-F-043, ABTP-REQ-F-044, ABTP-REQ-F-045, ABTP-REQ-F-046, ABTP-REQ-F-047, ABTP-REQ-F-048, ABTP-REQ-F-049_
  - _Criteria: ABTP-C04-AC-01, ABTP-C04-AC-02, ABTP-C04-AC-03, ABTP-C04-AC-04, ABTP-C04-AC-05, ABTP-C04-AC-06, ABTP-C04-AC-07, ABTP-C04-AC-08, ABTP-C04-AC-09, ABTP-C04-AC-10, ABTP-C04-AC-11, ABTP-C04-AC-12, ABTP-C04-AC-13, ABTP-C04-AC-14, ABTP-C04-AC-15, ABTP-C04-AC-16, ABTP-C04-AC-17, ABTP-C04-AC-18, ABTP-C04-AC-19, ABTP-C04-AC-20, ABTP-C04-AC-21, ABTP-C04-AC-22, ABTP-C04-AC-23, ABTP-C04-AC-24, ABTP-C04-AC-25, ABTP-C04-AC-26_
  - _Golden cases: ABTP-C04-GD-01, ABTP-C04-GD-02, ABTP-C04-GD-03, ABTP-C04-GD-04, ABTP-C04-GD-05, ABTP-C04-GD-06, ABTP-C04-GD-07, ABTP-C04-GD-08, ABTP-C04-GD-09, ABTP-C04-GD-10, ABTP-C04-GD-11, ABTP-C04-GD-12, ABTP-C04-GD-13, ABTP-C04-GD-14, ABTP-C04-GD-15, ABTP-C04-GD-16, ABTP-C04-GD-17, ABTP-C04-GD-18, ABTP-C04-GD-19, ABTP-C04-GD-20, ABTP-C04-GD-21, ABTP-C04-GD-22, ABTP-C04-GD-23, ABTP-C04-GD-24_
  - _After: ABTP-C04-T1, ABTP-C04-T2, ABTP-C04-T3, ABTP-C04-T4_
- [ ] ABTP-C04-T6 [compliance] Review the handling of audit, card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-032, ABTP-REQ-F-033, ABTP-REQ-F-034, ABTP-REQ-F-035, ABTP-REQ-F-036, ABTP-REQ-F-037, ABTP-REQ-F-038, ABTP-REQ-F-039, ABTP-REQ-F-040, ABTP-REQ-F-041, ABTP-REQ-F-042, ABTP-REQ-F-043, ABTP-REQ-F-044, ABTP-REQ-F-045, ABTP-REQ-F-046, ABTP-REQ-F-047, ABTP-REQ-F-048, ABTP-REQ-F-049_
  - _After: ABTP-C04-T1, ABTP-C04-T2, ABTP-C04-T3, ABTP-C04-T4_

## ABTP-C06 Enter and check the account to update (draft)

**Order of replacement:** 79 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] ABTP-C06-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-051, ABTP-REQ-F-052, ABTP-REQ-F-053, ABTP-REQ-F-054, ABTP-REQ-F-055, ABTP-REQ-F-056, ABTP-REQ-F-057, ABTP-REQ-F-058, ABTP-REQ-F-059_
- [ ] ABTP-C06-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-053, ABTP-REQ-F-054, ABTP-REQ-F-055_
  - _Rules: ABTP-BR-066, ABTP-BR-067, ABTP-BR-068, ABTP-BR-069_
  - _After: ABTP-C06-T1_
- [ ] ABTP-C06-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-056, ABTP-REQ-F-057, ABTP-REQ-F-058, ABTP-REQ-F-059_
  - _Rules: ABTP-BR-070, ABTP-BR-071, ABTP-BR-072, ABTP-BR-073_
  - _After: ABTP-C06-T1_
- [ ] ABTP-C06-T4 [api] Build the services behind the screens
  - ABTP-BR-061: Model the screen as a two-step form. The search step binds only the account number (blank or '*' means empty) and discards any pending new values. The edit step is reached only after the account has been fetched.
  - ABTP-BR-062: Input normalisation for the account number: blank or '*' means no value, and any other entry is the search key.
  - ABTP-BR-063: In the search step the request model contains only the account number. Other fields are not bound.
  - ABTP-BR-064: On a search submission, clear any account and customer data that the session holds from an earlier lookup before validating the account number.
  - ABTP-BR-065: Validation in the search step checks only the account number. The field validations of the edit step are not applied.
  - _Requirements: ABTP-REQ-F-051, ABTP-REQ-F-052_
  - _Rules: ABTP-BR-061, ABTP-BR-062, ABTP-BR-063, ABTP-BR-064, ABTP-BR-065_
  - _After: ABTP-C06-T1, ABTP-C06-T2, ABTP-C06-T3_
- [ ] ABTP-C06-T5 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - text "Account number": Required: 'No input received'. Must be an 11-digit number that is not all zeros: 'Account Number if supplied must be a 11 digit Non-Zero Number'.
  - message "Status"
  - _Requirements: ABTP-REQ-F-051, ABTP-REQ-F-052, ABTP-REQ-F-053, ABTP-REQ-F-056, ABTP-REQ-F-057, ABTP-REQ-F-058_
  - _Rules: ABTP-BR-061, ABTP-BR-062, ABTP-BR-063, ABTP-BR-064, ABTP-BR-065, ABTP-BR-066, ABTP-BR-067, ABTP-BR-070, ABTP-BR-071, ABTP-BR-072_
  - _After: ABTP-C06-T2, ABTP-C06-T3, ABTP-C06-T4_
- [ ] ABTP-C06-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 17 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C06.json: 12 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-051, ABTP-REQ-F-052, ABTP-REQ-F-053, ABTP-REQ-F-054, ABTP-REQ-F-055, ABTP-REQ-F-056, ABTP-REQ-F-057, ABTP-REQ-F-058, ABTP-REQ-F-059_
  - _Criteria: ABTP-C06-AC-01, ABTP-C06-AC-02, ABTP-C06-AC-03, ABTP-C06-AC-04, ABTP-C06-AC-05, ABTP-C06-AC-06, ABTP-C06-AC-07, ABTP-C06-AC-08, ABTP-C06-AC-09, ABTP-C06-AC-10, ABTP-C06-AC-11, ABTP-C06-AC-12, ABTP-C06-AC-13, ABTP-C06-AC-14, ABTP-C06-AC-15, ABTP-C06-AC-16, ABTP-C06-AC-17_
  - _Golden cases: ABTP-C06-GD-01, ABTP-C06-GD-02, ABTP-C06-GD-03, ABTP-C06-GD-04, ABTP-C06-GD-05, ABTP-C06-GD-06, ABTP-C06-GD-07, ABTP-C06-GD-08, ABTP-C06-GD-09, ABTP-C06-GD-10, ABTP-C06-GD-11, ABTP-C06-GD-12_
  - _After: ABTP-C06-T1, ABTP-C06-T2, ABTP-C06-T3, ABTP-C06-T4, ABTP-C06-T5_
- [ ] ABTP-C06-T7 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-051, ABTP-REQ-F-052, ABTP-REQ-F-053, ABTP-REQ-F-054, ABTP-REQ-F-055, ABTP-REQ-F-056, ABTP-REQ-F-057, ABTP-REQ-F-058, ABTP-REQ-F-059_
  - _After: ABTP-C06-T1, ABTP-C06-T2, ABTP-C06-T3, ABTP-C06-T4, ABTP-C06-T5_

## ABTP-C07 Retrieve account and customer details (draft)

**Order of replacement:** 80 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] ABTP-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-060, ABTP-REQ-F-061, ABTP-REQ-F-062, ABTP-REQ-F-063, ABTP-REQ-F-064, ABTP-REQ-F-065, ABTP-REQ-F-066, ABTP-REQ-F-067, ABTP-REQ-F-068, ABTP-REQ-F-069, ABTP-REQ-F-070, ABTP-REQ-F-071_
- [ ] ABTP-C07-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-060, ABTP-REQ-F-061, ABTP-REQ-F-062, ABTP-REQ-F-067_
  - _Rules: ABTP-BR-074, ABTP-BR-075, ABTP-BR-076, ABTP-BR-081_
  - _After: ABTP-C07-T1_
- [ ] ABTP-C07-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-063, ABTP-REQ-F-064, ABTP-REQ-F-068, ABTP-REQ-F-069, ABTP-REQ-F-070, ABTP-REQ-F-071_
  - _Rules: ABTP-BR-077, ABTP-BR-078, ABTP-BR-082, ABTP-BR-083, ABTP-BR-084, ABTP-BR-085_
  - _After: ABTP-C07-T1_
- [ ] ABTP-C07-T4 [api] Build the services behind the screens
  - ABTP-BR-079: Keep the fetched account and customer as an unchangeable snapshot in the user's session (account id, customer id, names, status, card number and all values), with dates held as real dates. The snapshot is the baseline for showing changes and for the concurrent-change check at save.
  - ABTP-BR-080: A keyed lookup of the account by account id. Record whether it was found, so the screen and later steps know which details are available.
  - _Requirements: ABTP-REQ-F-065, ABTP-REQ-F-066_
  - _Rules: ABTP-BR-079, ABTP-BR-080_
  - _After: ABTP-C07-T1, ABTP-C07-T2, ABTP-C07-T3_
- [ ] ABTP-C07-T5 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - button "Load account"
  - message "Lookup result": The account must exist in the card cross-reference and the account master.
  - _Requirements: ABTP-REQ-F-060, ABTP-REQ-F-061, ABTP-REQ-F-062, ABTP-REQ-F-063, ABTP-REQ-F-064, ABTP-REQ-F-067_
  - _Rules: ABTP-BR-074, ABTP-BR-075, ABTP-BR-076, ABTP-BR-077, ABTP-BR-078, ABTP-BR-081_
  - _After: ABTP-C07-T2, ABTP-C07-T3, ABTP-C07-T4_
- [ ] ABTP-C07-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C07.json: 13 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-060, ABTP-REQ-F-061, ABTP-REQ-F-062, ABTP-REQ-F-063, ABTP-REQ-F-064, ABTP-REQ-F-065, ABTP-REQ-F-066, ABTP-REQ-F-067, ABTP-REQ-F-068, ABTP-REQ-F-069, ABTP-REQ-F-070, ABTP-REQ-F-071_
  - _Criteria: ABTP-C07-AC-01, ABTP-C07-AC-02, ABTP-C07-AC-03, ABTP-C07-AC-04, ABTP-C07-AC-05, ABTP-C07-AC-06, ABTP-C07-AC-07, ABTP-C07-AC-08, ABTP-C07-AC-09, ABTP-C07-AC-10, ABTP-C07-AC-11, ABTP-C07-AC-12, ABTP-C07-AC-13_
  - _Golden cases: ABTP-C07-GD-01, ABTP-C07-GD-02, ABTP-C07-GD-03, ABTP-C07-GD-04, ABTP-C07-GD-05, ABTP-C07-GD-06, ABTP-C07-GD-07, ABTP-C07-GD-08, ABTP-C07-GD-09, ABTP-C07-GD-10, ABTP-C07-GD-11, ABTP-C07-GD-12, ABTP-C07-GD-13_
  - _After: ABTP-C07-T1, ABTP-C07-T2, ABTP-C07-T3, ABTP-C07-T4, ABTP-C07-T5_
- [ ] ABTP-C07-T7 [compliance] Review the handling of card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-060, ABTP-REQ-F-061, ABTP-REQ-F-062, ABTP-REQ-F-063, ABTP-REQ-F-064, ABTP-REQ-F-065, ABTP-REQ-F-066, ABTP-REQ-F-067, ABTP-REQ-F-068, ABTP-REQ-F-069, ABTP-REQ-F-070, ABTP-REQ-F-071_
  - _After: ABTP-C07-T1, ABTP-C07-T2, ABTP-C07-T3, ABTP-C07-T4, ABTP-C07-T5_

## ABTP-C08 Show account and customer values on the update screen (draft)

**Order of replacement:** 81 of 144, money, security and audit. Money, security or audit, so last: it touches money, personal data, reporting only; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] ABTP-C08-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-072, ABTP-REQ-F-073, ABTP-REQ-F-074, ABTP-REQ-F-075, ABTP-REQ-F-076, ABTP-REQ-F-077_
- [ ] ABTP-C08-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-072, ABTP-REQ-F-073, ABTP-REQ-F-074, ABTP-REQ-F-075, ABTP-REQ-F-076, ABTP-REQ-F-077_
  - _Rules: ABTP-BR-086, ABTP-BR-087, ABTP-BR-088, ABTP-BR-089, ABTP-BR-090, ABTP-BR-091_
  - _After: ABTP-C08-T1_
- [ ] ABTP-C08-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: ABTP-REQ-F-072, ABTP-REQ-F-073, ABTP-REQ-F-074, ABTP-REQ-F-075, ABTP-REQ-F-076, ABTP-REQ-F-077_
  - _Rules: ABTP-BR-086, ABTP-BR-087, ABTP-BR-088, ABTP-BR-089, ABTP-BR-090, ABTP-BR-091_
  - _After: ABTP-C08-T1, ABTP-C08-T2_
- [ ] ABTP-C08-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - text "Account number": Required: 'No input received'. Must be an 11-digit number that is not all zeros: 'Account Number if supplied must be a 11 digit Non-Zero Number'.
  - message "Status"
  - button "Discard changes"
  - _Requirements: ABTP-REQ-F-077_
  - _Rules: ABTP-BR-091_
  - _After: ABTP-C08-T2, ABTP-C08-T3_
- [ ] ABTP-C08-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C08.json: 11 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-072, ABTP-REQ-F-073, ABTP-REQ-F-074, ABTP-REQ-F-075, ABTP-REQ-F-076, ABTP-REQ-F-077_
  - _Criteria: ABTP-C08-AC-01, ABTP-C08-AC-02, ABTP-C08-AC-03, ABTP-C08-AC-04, ABTP-C08-AC-05, ABTP-C08-AC-06, ABTP-C08-AC-07_
  - _Golden cases: ABTP-C08-GD-01, ABTP-C08-GD-02, ABTP-C08-GD-03, ABTP-C08-GD-04, ABTP-C08-GD-05, ABTP-C08-GD-06, ABTP-C08-GD-07, ABTP-C08-GD-08, ABTP-C08-GD-09, ABTP-C08-GD-10, ABTP-C08-GD-11_
  - _After: ABTP-C08-T1, ABTP-C08-T2, ABTP-C08-T3, ABTP-C08-T4_
- [ ] ABTP-C08-T6 [compliance] Review the handling of money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-072, ABTP-REQ-F-073, ABTP-REQ-F-074, ABTP-REQ-F-075, ABTP-REQ-F-076, ABTP-REQ-F-077_
  - _After: ABTP-C08-T1, ABTP-C08-T2, ABTP-C08-T3, ABTP-C08-T4_

## ABTP-C11 Protect the save against concurrent changes (draft)

**Order of replacement:** 82 of 144, money, security and audit. Money, security or audit, so last: it touches money, personal data, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] ABTP-C11-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-096, ABTP-REQ-F-097_
- [ ] ABTP-C11-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-096, ABTP-REQ-F-097_
  - _Rules: ABTP-BR-120_
  - _After: ABTP-C11-T1_
- [ ] ABTP-C11-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: ABTP-REQ-F-096, ABTP-REQ-F-097_
  - _Rules: ABTP-BR-120_
  - _After: ABTP-C11-T1, ABTP-C11-T2_
- [ ] ABTP-C11-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - button "Save changes"
  - _Requirements: ABTP-REQ-F-096, ABTP-REQ-F-097_
  - _Rules: ABTP-BR-120_
  - _After: ABTP-C11-T2, ABTP-C11-T3_
- [ ] ABTP-C11-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 3 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C11.json: 3 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-096, ABTP-REQ-F-097_
  - _Criteria: ABTP-C11-AC-01, ABTP-C11-AC-02, ABTP-C11-AC-03_
  - _Golden cases: ABTP-C11-GD-01, ABTP-C11-GD-02, ABTP-C11-GD-03_
  - _After: ABTP-C11-T1, ABTP-C11-T2, ABTP-C11-T3, ABTP-C11-T4_
- [ ] ABTP-C11-T6 [compliance] Review the handling of money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-096, ABTP-REQ-F-097_
  - _After: ABTP-C11-T1, ABTP-C11-T2, ABTP-C11-T3, ABTP-C11-T4_

## ABTP-C12 Edit account and customer details on the update screen (draft)

**Order of replacement:** 83 of 144, money, security and audit. Money, security or audit, so last: it touches money, personal data, security; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] ABTP-C12-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-098, ABTP-REQ-F-099, ABTP-REQ-F-100, ABTP-REQ-F-101, ABTP-REQ-F-102, ABTP-REQ-F-103, ABTP-REQ-F-104, ABTP-REQ-F-105_
- [ ] ABTP-C12-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-098, ABTP-REQ-F-099, ABTP-REQ-F-100, ABTP-REQ-F-101_
  - _Rules: ABTP-BR-121, ABTP-BR-122, ABTP-BR-123, ABTP-BR-124_
  - _After: ABTP-C12-T1_
- [ ] ABTP-C12-T3 [api] Build the services behind the screens
  - ABTP-BR-125: The customer id is read-only on the edit form. Take it from the fetched snapshot rather than from the submitted form, so that it cannot be altered.
  - ABTP-BR-126: Edit-form binding for the FICO score: blank or '*' means no change, and anything else is the proposed score.
  - ABTP-BR-127: Edit-form binding for the account active status: blank or '*' means no change, and anything else is the proposed status.
  - ABTP-BR-128: Edit-form binding for the year, month and day parts of the date of birth: blank or '*' means that part is not entered.
  - _Requirements: ABTP-REQ-F-102, ABTP-REQ-F-103, ABTP-REQ-F-104, ABTP-REQ-F-105_
  - _Rules: ABTP-BR-125, ABTP-BR-126, ABTP-BR-127, ABTP-BR-128_
  - _After: ABTP-C12-T1, ABTP-C12-T2_
- [ ] ABTP-C12-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - text "Account number": Required: 'No input received'. Must be an 11-digit number that is not all zeros: 'Account Number if supplied must be a 11 digit Non-Zero Number'.
  - radio "Account status": Required: 'Account Status must be supplied.' Only Active (Y) or Inactive (N): 'Account Status must be Y or N.'
  - display "Customer ID"
  - number "FICO score": Required: 'FICO Score must be supplied.' Digits only: 'FICO Score must be all numeric.' Not zero: 'FICO Score must not be zero.' Range: 'FICO Score: should be between 300 and 850'.
  - display "Country"
  - button "Review changes"
  - dialog "Save these changes?"
  - _Requirements: ABTP-REQ-F-099, ABTP-REQ-F-101, ABTP-REQ-F-102, ABTP-REQ-F-103, ABTP-REQ-F-104_
  - _Rules: ABTP-BR-122, ABTP-BR-124, ABTP-BR-125, ABTP-BR-126, ABTP-BR-127_
  - _After: ABTP-C12-T2, ABTP-C12-T3_
- [ ] ABTP-C12-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C12.json: 9 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-098, ABTP-REQ-F-099, ABTP-REQ-F-100, ABTP-REQ-F-101, ABTP-REQ-F-102, ABTP-REQ-F-103, ABTP-REQ-F-104, ABTP-REQ-F-105_
  - _Criteria: ABTP-C12-AC-01, ABTP-C12-AC-02, ABTP-C12-AC-03, ABTP-C12-AC-04, ABTP-C12-AC-05, ABTP-C12-AC-06, ABTP-C12-AC-07, ABTP-C12-AC-08, ABTP-C12-AC-09, ABTP-C12-AC-10_
  - _Golden cases: ABTP-C12-GD-01, ABTP-C12-GD-02, ABTP-C12-GD-03, ABTP-C12-GD-04, ABTP-C12-GD-05, ABTP-C12-GD-06, ABTP-C12-GD-07, ABTP-C12-GD-08, ABTP-C12-GD-09_
  - _After: ABTP-C12-T1, ABTP-C12-T2, ABTP-C12-T3, ABTP-C12-T4_
- [ ] ABTP-C12-T6 [compliance] Review the handling of money, personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-098, ABTP-REQ-F-099, ABTP-REQ-F-100, ABTP-REQ-F-101, ABTP-REQ-F-102, ABTP-REQ-F-103, ABTP-REQ-F-104, ABTP-REQ-F-105_
  - _After: ABTP-C12-T1, ABTP-C12-T2, ABTP-C12-T3, ABTP-C12-T4_

## ABTP-C13 Detect changes and control the update flow (draft)

**Order of replacement:** 84 of 144, money, security and audit. Money, security or audit, so last: it touches money, personal data; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] ABTP-C13-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-106, ABTP-REQ-F-107, ABTP-REQ-F-108, ABTP-REQ-F-109, ABTP-REQ-F-110_
- [ ] ABTP-C13-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-106, ABTP-REQ-F-107, ABTP-REQ-F-108_
  - _Rules: ABTP-BR-129, ABTP-BR-130, ABTP-BR-131_
  - _After: ABTP-C13-T1_
- [ ] ABTP-C13-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-110_
  - _Rules: ABTP-BR-133, ABTP-BR-134_
  - _After: ABTP-C13-T1_
- [ ] ABTP-C13-T4 [api] Build the services behind the screens
  - ABTP-BR-132: Keep the change state (not validated / validated awaiting confirmation / saved) with the operator's edit session; when it is 'validated awaiting confirmation' or 'saved', a resubmission clears the field error flags and skips field validation instead of running it again.
  - _Requirements: ABTP-REQ-F-109_
  - _Rules: ABTP-BR-132_
  - _After: ABTP-C13-T1, ABTP-C13-T2, ABTP-C13-T3_
- [ ] ABTP-C13-T5 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - message "Fix these fields"
  - button "Review changes"
  - dialog "Save these changes?"
  - _Requirements: ABTP-REQ-F-109, ABTP-REQ-F-110_
  - _Rules: ABTP-BR-132, ABTP-BR-133, ABTP-BR-134_
  - _After: ABTP-C13-T2, ABTP-C13-T3, ABTP-C13-T4_
- [ ] ABTP-C13-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C13.json: 8 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-106, ABTP-REQ-F-107, ABTP-REQ-F-108, ABTP-REQ-F-109, ABTP-REQ-F-110_
  - _Criteria: ABTP-C13-AC-01, ABTP-C13-AC-02, ABTP-C13-AC-03, ABTP-C13-AC-04, ABTP-C13-AC-05, ABTP-C13-AC-06_
  - _Golden cases: ABTP-C13-GD-01, ABTP-C13-GD-02, ABTP-C13-GD-03, ABTP-C13-GD-04, ABTP-C13-GD-05, ABTP-C13-GD-06, ABTP-C13-GD-07, ABTP-C13-GD-08_
  - _After: ABTP-C13-T1, ABTP-C13-T2, ABTP-C13-T3, ABTP-C13-T4, ABTP-C13-T5_
- [ ] ABTP-C13-T7 [compliance] Review the handling of money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-106, ABTP-REQ-F-107, ABTP-REQ-F-108, ABTP-REQ-F-109, ABTP-REQ-F-110_
  - _After: ABTP-C13-T1, ABTP-C13-T2, ABTP-C13-T3, ABTP-C13-T4, ABTP-C13-T5_

## ABTP-C15 Validate account status, holder flag and amounts (draft)

**Order of replacement:** 85 of 144, money, security and audit. Money, security or audit, so last: it touches money, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] ABTP-C15-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-127, ABTP-REQ-F-128, ABTP-REQ-F-129, ABTP-REQ-F-130, ABTP-REQ-F-131, ABTP-REQ-F-132_
- [ ] ABTP-C15-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-127, ABTP-REQ-F-128, ABTP-REQ-F-131, ABTP-REQ-F-132_
  - _Rules: ABTP-BR-151, ABTP-BR-152, ABTP-BR-155, ABTP-BR-156_
  - _After: ABTP-C15-T1_
- [ ] ABTP-C15-T3 [api] Build the services behind the screens
  - ABTP-BR-153: When reading the five amount inputs, map a blank or '*' value to 'not supplied' (null) so the required-amount check can report it.
  - ABTP-BR-154: Parse each amount input as a signed decimal currency value allowing grouping commas, a decimal point and a sign; keep the operator's text for redisplay and use the parsed decimal as the proposed new value.
  - _Requirements: ABTP-REQ-F-129, ABTP-REQ-F-130_
  - _Rules: ABTP-BR-153, ABTP-BR-154_
  - _After: ABTP-C15-T1, ABTP-C15-T2_
- [ ] ABTP-C15-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - radio "Account status": Required: 'Account Status must be supplied.' Only Active (Y) or Inactive (N): 'Account Status must be Y or N.'
  - money "Credit limit": Required: 'Credit Limit must be supplied.' Must be a valid amount (sign, commas and decimal point allowed): 'Credit Limit is not valid'.
  - money "Cash credit limit": Required: 'Cash Credit Limit must be supplied.' Must be a valid amount (sign, commas and decimal point allowed): 'Cash Credit Limit is not valid'.
  - money "Current balance": Required: 'Current Balance must be supplied.' Must be a valid amount (sign, commas and decimal point allowed): 'Current Balance is not valid'.
  - money "Current cycle credit": Required: 'Current Cycle Credit must be supplied.' Must be a valid amount (sign, commas and decimal point allowed): 'Current Cycle Credit is not valid'.
  - money "Current cycle debit": Required: 'Current Cycle Debit must be supplied.' Must be a valid amount (sign, commas and decimal point allowed): 'Current Cycle Debit is not valid'.
  - radio "Primary card holder": Required: 'Primary Card Holder must be supplied.' Only Yes (Y) or No (N): 'Primary Card Holder must be Y or N.'
  - _Requirements: ABTP-REQ-F-127, ABTP-REQ-F-128, ABTP-REQ-F-129, ABTP-REQ-F-130, ABTP-REQ-F-131, ABTP-REQ-F-132_
  - _Rules: ABTP-BR-151, ABTP-BR-152, ABTP-BR-153, ABTP-BR-154, ABTP-BR-155, ABTP-BR-156_
  - _After: ABTP-C15-T2, ABTP-C15-T3_
- [ ] ABTP-C15-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C15.json: 4 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-127, ABTP-REQ-F-128, ABTP-REQ-F-129, ABTP-REQ-F-130, ABTP-REQ-F-131, ABTP-REQ-F-132_
  - _Criteria: ABTP-C15-AC-01, ABTP-C15-AC-02, ABTP-C15-AC-03, ABTP-C15-AC-04, ABTP-C15-AC-05, ABTP-C15-AC-06, ABTP-C15-AC-07, ABTP-C15-AC-08, ABTP-C15-AC-09_
  - _Golden cases: ABTP-C15-GD-01, ABTP-C15-GD-02, ABTP-C15-GD-03, ABTP-C15-GD-04_
  - _After: ABTP-C15-T1, ABTP-C15-T2, ABTP-C15-T3, ABTP-C15-T4_
- [ ] ABTP-C15-T6 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-127, ABTP-REQ-F-128, ABTP-REQ-F-129, ABTP-REQ-F-130, ABTP-REQ-F-131, ABTP-REQ-F-132_
  - _After: ABTP-C15-T1, ABTP-C15-T2, ABTP-C15-T3, ABTP-C15-T4_

## ABTP-C17 Validate credit score, SSN and EFT account (draft)

**Order of replacement:** 86 of 144, money, security and audit. Money, security or audit, so last: it touches money, personal data; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] ABTP-C17-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-145, ABTP-REQ-F-146, ABTP-REQ-F-147, ABTP-REQ-F-148, ABTP-REQ-F-149, ABTP-REQ-F-150, ABTP-REQ-F-151_
- [ ] ABTP-C17-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-145, ABTP-REQ-F-146, ABTP-REQ-F-147, ABTP-REQ-F-148, ABTP-REQ-F-149, ABTP-REQ-F-150, ABTP-REQ-F-151_
  - _Rules: ABTP-BR-165, ABTP-BR-170, ABTP-BR-171, ABTP-BR-172, ABTP-BR-173, ABTP-BR-174, ABTP-BR-175_
  - _After: ABTP-C17-T1_
- [ ] ABTP-C17-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: ABTP-REQ-F-145, ABTP-REQ-F-146, ABTP-REQ-F-147, ABTP-REQ-F-148, ABTP-REQ-F-149, ABTP-REQ-F-150, ABTP-REQ-F-151_
  - _Rules: ABTP-BR-165, ABTP-BR-170, ABTP-BR-171, ABTP-BR-172, ABTP-BR-173, ABTP-BR-174, ABTP-BR-175_
  - _After: ABTP-C17-T1, ABTP-C17-T2_
- [ ] ABTP-C17-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - text "SSN": Each part required, numeric and not zero ('SSN must be supplied.', 'SSN must be all numeric.', 'SSN must not be zero.'); the first 3 digits cannot be 000, 666 or 900-999: 'SSN: should not be 000, 666, or between 900 and 999'.
  - number "FICO score": Required: 'FICO Score must be supplied.' Digits only: 'FICO Score must be all numeric.' Not zero: 'FICO Score must not be zero.' Range: 'FICO Score: should be between 300 and 850'.
  - text "ZIP code": Required: 'Zip must be supplied.' Digits only: 'Zip must be all numeric.' Not zero: 'Zip must not be zero.' The state and the first two ZIP digits must agree, else both are flagged: 'Invalid zip code for state'.
  - text "EFT account ID": Required: 'EFT Account Id must be supplied.' Digits only: 'EFT Account Id must be all numeric.' Not zero: 'EFT Account Id must not be zero.'
  - _Requirements: ABTP-REQ-F-145, ABTP-REQ-F-146, ABTP-REQ-F-147, ABTP-REQ-F-149, ABTP-REQ-F-150_
  - _Rules: ABTP-BR-165, ABTP-BR-170, ABTP-BR-171, ABTP-BR-173, ABTP-BR-174_
  - _After: ABTP-C17-T2, ABTP-C17-T3_
- [ ] ABTP-C17-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C17.json: 11 cases, 10 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-145, ABTP-REQ-F-146, ABTP-REQ-F-147, ABTP-REQ-F-148, ABTP-REQ-F-149, ABTP-REQ-F-150, ABTP-REQ-F-151_
  - _Criteria: ABTP-C17-AC-01, ABTP-C17-AC-02, ABTP-C17-AC-03, ABTP-C17-AC-04, ABTP-C17-AC-05, ABTP-C17-AC-06, ABTP-C17-AC-07, ABTP-C17-AC-08_
  - _Golden cases: ABTP-C17-GD-01, ABTP-C17-GD-02, ABTP-C17-GD-03, ABTP-C17-GD-04, ABTP-C17-GD-05, ABTP-C17-GD-06, ABTP-C17-GD-07, ABTP-C17-GD-08, ABTP-C17-GD-09, ABTP-C17-GD-10, ABTP-C17-GD-11_
  - _After: ABTP-C17-T1, ABTP-C17-T2, ABTP-C17-T3, ABTP-C17-T4_
- [ ] ABTP-C17-T6 [compliance] Review the handling of money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-145, ABTP-REQ-F-146, ABTP-REQ-F-147, ABTP-REQ-F-148, ABTP-REQ-F-149, ABTP-REQ-F-150, ABTP-REQ-F-151_
  - _After: ABTP-C17-T1, ABTP-C17-T2, ABTP-C17-T3, ABTP-C17-T4_

## ABTP-C18 Save updated account and customer records (draft)

**Order of replacement:** 87 of 144, money, security and audit. Money, security or audit, so last: it touches money, personal data, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] ABTP-C18-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-152, ABTP-REQ-F-153, ABTP-REQ-F-154, ABTP-REQ-F-155, ABTP-REQ-F-156_
- [ ] ABTP-C18-T2 [api] Build the services behind the screens
  - ABTP-BR-176: Use optimistic concurrency: keep a snapshot (or version) of the account and customer as fetched, re-read both inside the save transaction with a lock, and build the updated rows from the entered values only if they still match.
  - ABTP-BR-177: Persist the four dates as ISO 'YYYY-MM-DD' (or a native date type rendered that way to anything that reads the records).
  - ABTP-BR-178: Persist each phone number in the single formatted string '(AAA)PPP-LLLL' assembled from the three entered parts.
  - ABTP-BR-179: Persist the SSN as one 9-digit numeric value with no separators, joining the three entered parts.
  - ABTP-BR-180: The legacy save writes the entered group into the account ZIP position and blanks the group field; the new data model should hold group and ZIP as separate columns and the owner must decide whether to reproduce the legacy placement before migration.
  - _Requirements: ABTP-REQ-F-152, ABTP-REQ-F-153, ABTP-REQ-F-154, ABTP-REQ-F-155, ABTP-REQ-F-156_
  - _Rules: ABTP-BR-176, ABTP-BR-177, ABTP-BR-178, ABTP-BR-179, ABTP-BR-180_
  - _After: ABTP-C18-T1_
- [ ] ABTP-C18-T3 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - text "Account group"
  - button "Save changes"
  - _Requirements: ABTP-REQ-F-152, ABTP-REQ-F-156_
  - _Rules: ABTP-BR-176, ABTP-BR-180_
  - _After: ABTP-C18-T2_
- [ ] ABTP-C18-T4 [test-generation] Write a test for every acceptance criterion
  - 5 acceptance criteria, each a test named by its ID.
  - _Requirements: ABTP-REQ-F-152, ABTP-REQ-F-153, ABTP-REQ-F-154, ABTP-REQ-F-155, ABTP-REQ-F-156_
  - _Criteria: ABTP-C18-AC-01, ABTP-C18-AC-02, ABTP-C18-AC-03, ABTP-C18-AC-04, ABTP-C18-AC-05_
  - _After: ABTP-C18-T1, ABTP-C18-T2, ABTP-C18-T3_
- [ ] ABTP-C18-T5 [compliance] Review the handling of money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-152, ABTP-REQ-F-153, ABTP-REQ-F-154, ABTP-REQ-F-155, ABTP-REQ-F-156_
  - _After: ABTP-C18-T1, ABTP-C18-T2, ABTP-C18-T3_

## ABTP-C24 View account and customer details (draft)

**Order of replacement:** 88 of 144, money, security and audit. Money, security or audit, so last: it touches money, personal data, security; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] ABTP-C24-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-199, ABTP-REQ-F-200, ABTP-REQ-F-201, ABTP-REQ-F-202, ABTP-REQ-F-203, ABTP-REQ-F-204, ABTP-REQ-F-205, ABTP-REQ-F-206, ABTP-REQ-F-207, ABTP-REQ-F-208, ABTP-REQ-N-001_
- [ ] ABTP-C24-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-N-001_
  - _Rules: ABTP-BR-240_
  - _After: ABTP-C24-T1_
- [ ] ABTP-C24-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-204, ABTP-REQ-F-205, ABTP-REQ-F-206, ABTP-REQ-F-207, ABTP-REQ-F-208_
  - _Rules: ABTP-BR-234, ABTP-BR-235, ABTP-BR-236, ABTP-BR-237, ABTP-BR-238, ABTP-BR-239_
  - _After: ABTP-C24-T1_
- [ ] ABTP-C24-T4 [api] Build the services behind the screens
  - ABTP-BR-228: On a fresh start or arrival from the main menu, reset the navigation context passed between screens and the view's own session state before handling input.
  - _Requirements: ABTP-REQ-F-199_
  - _Rules: ABTP-BR-228_
  - _After: ABTP-C24-T1, ABTP-C24-T2, ABTP-C24-T3_
- [ ] ABTP-C24-T5 [ui-modernization] Build the screen Account (S-ACCOUNT-VIEW)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-VIEW.
  - text "Account number": Required: 'No input received' (the field is marked in error). Must be an 11-digit number that is not all zeros: 'Account Filter must be a non-zero 11 digit number'.
  - button "Find account"
  - message "Lookup result"
  - display "Status"
  - display "Customer ID"
  - display "SSN"
  - _Requirements: ABTP-REQ-F-201, ABTP-REQ-F-207, ABTP-REQ-F-208, ABTP-REQ-N-001, ABTP-REQ-F-200, ABTP-REQ-F-202, ABTP-REQ-F-203_
  - _Rules: ABTP-BR-229, ABTP-BR-230, ABTP-BR-231, ABTP-BR-232, ABTP-BR-233, ABTP-BR-238, ABTP-BR-239, ABTP-BR-240_
  - _After: ABTP-C24-T2, ABTP-C24-T3, ABTP-C24-T4_
- [ ] ABTP-C24-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - nav "Main navigation"
  - _Requirements: ABTP-REQ-F-203_
  - _Rules: ABTP-BR-233_
  - _After: ABTP-C24-T2, ABTP-C24-T3, ABTP-C24-T4_
- [ ] ABTP-C24-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C24.json: 6 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-199, ABTP-REQ-F-200, ABTP-REQ-F-201, ABTP-REQ-F-202, ABTP-REQ-F-203, ABTP-REQ-F-204, ABTP-REQ-F-205, ABTP-REQ-F-206, ABTP-REQ-F-207, ABTP-REQ-F-208, ABTP-REQ-N-001_
  - _Criteria: ABTP-C24-AC-01, ABTP-C24-AC-02, ABTP-C24-AC-03, ABTP-C24-AC-04, ABTP-C24-AC-05, ABTP-C24-AC-06, ABTP-C24-AC-07, ABTP-C24-AC-08_
  - _Golden cases: ABTP-C24-GD-01, ABTP-C24-GD-02, ABTP-C24-GD-03, ABTP-C24-GD-04, ABTP-C24-GD-05, ABTP-C24-GD-06_
  - _After: ABTP-C24-T1, ABTP-C24-T2, ABTP-C24-T3, ABTP-C24-T4, ABTP-C24-T5, ABTP-C24-T6_
- [ ] ABTP-C24-T8 [compliance] Review the handling of money, personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-199, ABTP-REQ-F-200, ABTP-REQ-F-201, ABTP-REQ-F-202, ABTP-REQ-F-203, ABTP-REQ-F-204, ABTP-REQ-F-205, ABTP-REQ-F-206, ABTP-REQ-F-207, ABTP-REQ-F-208, ABTP-REQ-N-001_
  - _After: ABTP-C24-T1, ABTP-C24-T2, ABTP-C24-T3, ABTP-C24-T4, ABTP-C24-T5, ABTP-C24-T6_

## ABTP-C25 Enter and navigate the bill payment screen (draft)

**Order of replacement:** 89 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] ABTP-C25-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: ABTP-REQ-F-209, ABTP-REQ-F-210, ABTP-REQ-F-211, ABTP-REQ-F-212, ABTP-REQ-F-213, ABTP-REQ-N-002_
- [ ] ABTP-C25-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-N-002_
  - _Rules: ABTP-BR-245_
  - _After: ABTP-C25-T1_
- [ ] ABTP-C25-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-209_
  - _Rules: ABTP-BR-241_
  - _After: ABTP-C25-T1_
- [ ] ABTP-C25-T4 [api] Build the services behind the screens
  - ABTP-BR-243: The session must record which screen opened bill payment, so that Back can return there. When the session has no calling screen, Back goes to the main menu.
  - _Requirements: ABTP-REQ-F-211_
  - _Rules: ABTP-BR-243_
  - _After: ABTP-C25-T1, ABTP-C25-T2, ABTP-C25-T3_
- [ ] ABTP-C25-T5 [ui-modernization] Build the screen Pay bill (S-BILL-PAY)
  - To the prototype: ui-reference/index.html#/S-BILL-PAY.
  - text "Account ID": Required: 'Acct ID can NOT be empty...' Must exist: 'Account ID NOT found...'
  - button "Clear"
  - _Requirements: ABTP-REQ-F-209, ABTP-REQ-F-210, ABTP-REQ-F-212, ABTP-REQ-F-213_
  - _Rules: ABTP-BR-241, ABTP-BR-242, ABTP-BR-244_
  - _After: ABTP-C25-T2, ABTP-C25-T3, ABTP-C25-T4_
- [ ] ABTP-C25-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - display "Signed in as"
  - nav "Main navigation"
  - _Requirements: ABTP-REQ-F-211, ABTP-REQ-N-002_
  - _Rules: ABTP-BR-243, ABTP-BR-245_
  - _After: ABTP-C25-T2, ABTP-C25-T3, ABTP-C25-T4_
- [ ] ABTP-C25-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C25.json: 2 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-209, ABTP-REQ-F-210, ABTP-REQ-F-211, ABTP-REQ-F-212, ABTP-REQ-F-213, ABTP-REQ-N-002_
  - _Criteria: ABTP-C25-AC-01, ABTP-C25-AC-02, ABTP-C25-AC-03, ABTP-C25-AC-04_
  - _Golden cases: ABTP-C25-GD-01, ABTP-C25-GD-02_
  - _After: ABTP-C25-T1, ABTP-C25-T2, ABTP-C25-T3, ABTP-C25-T4, ABTP-C25-T5, ABTP-C25-T6_
- [ ] ABTP-C25-T8 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-209, ABTP-REQ-F-210, ABTP-REQ-F-211, ABTP-REQ-F-212, ABTP-REQ-F-213, ABTP-REQ-N-002_
  - _After: ABTP-C25-T1, ABTP-C25-T2, ABTP-C25-T3, ABTP-C25-T4, ABTP-C25-T5, ABTP-C25-T6_

## ABTP-C26 Validate and confirm a bill payment request (draft)

**Order of replacement:** 90 of 144, money, security and audit. Money, security or audit, so last: it touches money; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] ABTP-C26-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: ABTP-REQ-F-214, ABTP-REQ-F-215, ABTP-REQ-F-216, ABTP-REQ-F-217, ABTP-REQ-F-218, ABTP-REQ-F-219, ABTP-REQ-F-220, ABTP-REQ-F-221_
- [ ] ABTP-C26-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-214, ABTP-REQ-F-215, ABTP-REQ-F-217, ABTP-REQ-F-218, ABTP-REQ-F-219, ABTP-REQ-F-220, ABTP-REQ-F-221_
  - _Rules: ABTP-BR-246, ABTP-BR-247, ABTP-BR-249, ABTP-BR-250, ABTP-BR-251, ABTP-BR-252, ABTP-BR-253, ABTP-BR-254_
  - _After: ABTP-C26-T1_
- [ ] ABTP-C26-T3 [api] Build the services behind the screens
  - ABTP-BR-248: Look up the account by its account ID with a lock held for the update, either a row lock or an optimistic version check. The lock must last from the balance check through posting the payment, so that a concurrent change cannot alter the amount being paid.
  - _Requirements: ABTP-REQ-F-216_
  - _Rules: ABTP-BR-248_
  - _After: ABTP-C26-T1, ABTP-C26-T2_
- [ ] ABTP-C26-T4 [ui-modernization] Build the screen Pay bill (S-BILL-PAY)
  - To the prototype: ui-reference/index.html#/S-BILL-PAY.
  - text "Account ID": Required: 'Acct ID can NOT be empty...' Must exist: 'Account ID NOT found...'
  - button "Show balance"
  - display "Current balance": Payment allowed only when the balance is more than zero: 'You have nothing to pay...'
  - dialog "Pay the full balance now?"
  - button "Pay <amount>"
  - _Requirements: ABTP-REQ-F-214, ABTP-REQ-F-215, ABTP-REQ-F-216, ABTP-REQ-F-218, ABTP-REQ-F-219, ABTP-REQ-F-220, ABTP-REQ-F-221_
  - _Rules: ABTP-BR-246, ABTP-BR-247, ABTP-BR-248, ABTP-BR-250, ABTP-BR-251, ABTP-BR-252, ABTP-BR-253, ABTP-BR-254_
  - _After: ABTP-C26-T2, ABTP-C26-T3_
- [ ] ABTP-C26-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C26.json: 20 cases, 14 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-214, ABTP-REQ-F-215, ABTP-REQ-F-216, ABTP-REQ-F-217, ABTP-REQ-F-218, ABTP-REQ-F-219, ABTP-REQ-F-220, ABTP-REQ-F-221_
  - _Criteria: ABTP-C26-AC-01, ABTP-C26-AC-02, ABTP-C26-AC-03, ABTP-C26-AC-04, ABTP-C26-AC-05, ABTP-C26-AC-06, ABTP-C26-AC-07, ABTP-C26-AC-08, ABTP-C26-AC-09, ABTP-C26-AC-10, ABTP-C26-AC-11, ABTP-C26-AC-12, ABTP-C26-AC-13_
  - _Golden cases: ABTP-C26-GD-01, ABTP-C26-GD-02, ABTP-C26-GD-03, ABTP-C26-GD-04, ABTP-C26-GD-05, ABTP-C26-GD-06, ABTP-C26-GD-07, ABTP-C26-GD-08, ABTP-C26-GD-09, ABTP-C26-GD-10, ABTP-C26-GD-11, ABTP-C26-GD-12, ABTP-C26-GD-13, ABTP-C26-GD-14, ABTP-C26-GD-15, ABTP-C26-GD-16, ABTP-C26-GD-17, ABTP-C26-GD-18, ABTP-C26-GD-19, ABTP-C26-GD-20_
  - _After: ABTP-C26-T1, ABTP-C26-T2, ABTP-C26-T3, ABTP-C26-T4_
- [ ] ABTP-C26-T6 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-214, ABTP-REQ-F-215, ABTP-REQ-F-216, ABTP-REQ-F-217, ABTP-REQ-F-218, ABTP-REQ-F-219, ABTP-REQ-F-220, ABTP-REQ-F-221_
  - _After: ABTP-C26-T1, ABTP-C26-T2, ABTP-C26-T3, ABTP-C26-T4_

## ABTP-C27 Post a confirmed bill payment (draft)

**Order of replacement:** 91 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] ABTP-C27-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: ABTP-REQ-F-222, ABTP-REQ-F-223, ABTP-REQ-F-224, ABTP-REQ-F-225, ABTP-REQ-F-226, ABTP-REQ-F-227, ABTP-REQ-F-228, ABTP-REQ-F-229, ABTP-REQ-F-230, ABTP-REQ-F-231, ABTP-REQ-F-232, ABTP-REQ-F-233, ABTP-REQ-F-234_
- [ ] ABTP-C27-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-222, ABTP-REQ-F-224, ABTP-REQ-F-225, ABTP-REQ-F-226, ABTP-REQ-F-227, ABTP-REQ-F-229_
  - _Rules: ABTP-BR-255, ABTP-BR-256, ABTP-BR-258, ABTP-BR-259, ABTP-BR-260, ABTP-BR-261, ABTP-BR-263_
  - _After: ABTP-C27-T1_
- [ ] ABTP-C27-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-223, ABTP-REQ-F-230, ABTP-REQ-F-231, ABTP-REQ-F-232, ABTP-REQ-F-233, ABTP-REQ-F-234_
  - _Rules: ABTP-BR-257, ABTP-BR-264, ABTP-BR-265, ABTP-BR-266, ABTP-BR-267, ABTP-BR-268_
  - _After: ABTP-C27-T1_
- [ ] ABTP-C27-T4 [api] Build the services behind the screens
  - ABTP-BR-258: Take the new transaction ID as the highest existing transaction ID plus one, or 1 when there are none. Do this inside the same unit of work that inserts the transaction, for example with a sequence or a max-key read under a lock. The transaction ID's uniqueness constraint still rejects a collision.
  - ABTP-BR-262: Read the current date and time once from the server clock and use it for both the origin and processing timestamps. Format both as 'YYYY-MM-DD HH:MM:SS' with the fractional seconds stored as zeros.
  - _Requirements: ABTP-REQ-F-228_
  - _Rules: ABTP-BR-262_
  - _After: ABTP-C27-T1, ABTP-C27-T2, ABTP-C27-T3_
- [ ] ABTP-C27-T5 [ui-modernization] Build the screen Pay bill (S-BILL-PAY)
  - To the prototype: ui-reference/index.html#/S-BILL-PAY.
  - message "Payment result"
  - button "Pay <amount>"
  - _Requirements: ABTP-REQ-F-222, ABTP-REQ-F-223, ABTP-REQ-F-224, ABTP-REQ-F-231, ABTP-REQ-F-232_
  - _Rules: ABTP-BR-255, ABTP-BR-256, ABTP-BR-257, ABTP-BR-258, ABTP-BR-265, ABTP-BR-266_
  - _After: ABTP-C27-T2, ABTP-C27-T3, ABTP-C27-T4_
- [ ] ABTP-C27-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 15 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C27.json: 15 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-222, ABTP-REQ-F-223, ABTP-REQ-F-224, ABTP-REQ-F-225, ABTP-REQ-F-226, ABTP-REQ-F-227, ABTP-REQ-F-228, ABTP-REQ-F-229, ABTP-REQ-F-230, ABTP-REQ-F-231, ABTP-REQ-F-232, ABTP-REQ-F-233, ABTP-REQ-F-234_
  - _Criteria: ABTP-C27-AC-01, ABTP-C27-AC-02, ABTP-C27-AC-03, ABTP-C27-AC-04, ABTP-C27-AC-05, ABTP-C27-AC-06, ABTP-C27-AC-07, ABTP-C27-AC-08, ABTP-C27-AC-09, ABTP-C27-AC-10, ABTP-C27-AC-11, ABTP-C27-AC-12, ABTP-C27-AC-13, ABTP-C27-AC-14, ABTP-C27-AC-15_
  - _Golden cases: ABTP-C27-GD-01, ABTP-C27-GD-02, ABTP-C27-GD-03, ABTP-C27-GD-04, ABTP-C27-GD-05, ABTP-C27-GD-06, ABTP-C27-GD-07, ABTP-C27-GD-08, ABTP-C27-GD-09, ABTP-C27-GD-10, ABTP-C27-GD-11, ABTP-C27-GD-12, ABTP-C27-GD-13, ABTP-C27-GD-14, ABTP-C27-GD-15_
  - _After: ABTP-C27-T1, ABTP-C27-T2, ABTP-C27-T3, ABTP-C27-T4, ABTP-C27-T5_
- [ ] ABTP-C27-T7 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-222, ABTP-REQ-F-223, ABTP-REQ-F-224, ABTP-REQ-F-225, ABTP-REQ-F-226, ABTP-REQ-F-227, ABTP-REQ-F-228, ABTP-REQ-F-229, ABTP-REQ-F-230, ABTP-REQ-F-231, ABTP-REQ-F-232, ABTP-REQ-F-233, ABTP-REQ-F-234_
  - _After: ABTP-C27-T1, ABTP-C27-T2, ABTP-C27-T3, ABTP-C27-T4, ABTP-C27-T5_

## ASG-C01 Prepare card transactions for statements (draft)

**Order of replacement:** 92 of 144, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] ASG-C01-T1 [data] Within ASG-C04 List card transactions and statement total: model the data the capability reads and writes
  - Build this inside ASG-C04 List card transactions and statement total, not as a step of its own: this capability only moves or prepares data for it.
  - Working records it passes or builds: COSTM01, CUSTREC, CVACT01Y, CVACT03Y.
  - _Requirements: ASG-REQ-F-001, ASG-REQ-F-002, ASG-REQ-F-003, ASG-REQ-F-004, ASG-REQ-F-005, ASG-REQ-F-006_
- [ ] ASG-C01-T2 [api] Within ASG-C04 List card transactions and statement total: build the scheduled job
  - Build this inside ASG-C04 List card transactions and statement total, not as a step of its own: this capability only moves or prepares data for it.
  - ASG-BR-001: Read the transactions ordered by card number and then transaction ID, both ascending. A database query with ORDER BY card_number, transaction_id is enough; no separate work file is needed. If the run fails, no partial result may be kept.
  - ASG-BR-002: Transactions must be reachable by card number plus transaction ID, for example through an index on (card_number, transaction_id). This step runs only when the earlier preparation steps succeeded, so the scheduled job should stop if any step fails.
  - ASG-BR-003: Collect all transactions for the run before producing statements, grouped by card with a count per card. A query that groups by card, or a single ordered pass, does the job. Loading everything into memory up front is not required as long as the statement output is the same.
  - ASG-BR-004: Grouping depends on the input being ordered by card number and then transaction ID. If the new design groups by key rather than by consecutive runs, it must still keep the transactions within each card in transaction ID order.
  - ASG-BR-005: Running out of transactions is the normal end of the stream, not an error. Use an ordinary end-of-results condition, such as an exhausted cursor or iterator, rather than a status code.
  - ASG-BR-006: When the transactions run out, finish the last card's count before starting statement production. Card, customer and account data then become available for the per-card statements.
  - _Requirements: ASG-REQ-F-001, ASG-REQ-F-002, ASG-REQ-F-003, ASG-REQ-F-004, ASG-REQ-F-005, ASG-REQ-F-006_
  - _Rules: ASG-BR-001, ASG-BR-002, ASG-BR-003, ASG-BR-004, ASG-BR-005, ASG-BR-006_
  - _After: ASG-C01-T1_
- [ ] ASG-C01-T3 [test-generation] Within ASG-C04 List card transactions and statement total: write a test for every acceptance criterion
  - Build this inside ASG-C04 List card transactions and statement total, not as a step of its own: this capability only moves or prepares data for it.
  - 9 acceptance criteria, each a test named by its ID.
  - _Requirements: ASG-REQ-F-001, ASG-REQ-F-002, ASG-REQ-F-003, ASG-REQ-F-004, ASG-REQ-F-005, ASG-REQ-F-006_
  - _Criteria: ASG-C01-AC-01, ASG-C01-AC-02, ASG-C01-AC-03, ASG-C01-AC-04, ASG-C01-AC-05, ASG-C01-AC-06, ASG-C01-AC-07, ASG-C01-AC-08, ASG-C01-AC-09_
  - _After: ASG-C01-T1, ASG-C01-T2_
- [ ] ASG-C01-T4 [compliance] Within ASG-C04 List card transactions and statement total: review the handling of money
  - Build this inside ASG-C04 List card transactions and statement total, not as a step of its own: this capability only moves or prepares data for it.
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ASG-REQ-F-001, ASG-REQ-F-002, ASG-REQ-F-003, ASG-REQ-F-004, ASG-REQ-F-005, ASG-REQ-F-006_
  - _After: ASG-C01-T1, ASG-C01-T2_

## ASG-C02 Produce one statement per card (draft)

**Order of replacement:** 93 of 144, money, security and audit. Money, security or audit, so last: it touches money, personal data, reporting only; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] ASG-C02-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: COSTM01, CUSTREC, CVACT01Y, CVACT03Y.
  - _Requirements: ASG-REQ-F-007, ASG-REQ-F-008, ASG-REQ-F-009, ASG-REQ-F-010, ASG-REQ-F-011, ASG-REQ-F-012_
- [ ] ASG-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ASG-REQ-F-007, ASG-REQ-F-009, ASG-REQ-F-010, ASG-REQ-F-011, ASG-REQ-F-012_
  - _Rules: ASG-BR-007, ASG-BR-009, ASG-BR-010, ASG-BR-011, ASG-BR-012_
  - _After: ASG-C02-T1_
- [ ] ASG-C02-T3 [api] Build the scheduled job
  - ASG-BR-008: Write two outputs per run: a plain-text statement document with 80-character lines and an HTML statement document. Publish them together, for example by writing to temporary locations and promoting both only on success, so that a failed run leaves neither.
  - _Requirements: ASG-REQ-F-008_
  - _Rules: ASG-BR-008_
  - _After: ASG-C02-T1, ASG-C02-T2_
- [ ] ASG-C02-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ASG-C02.json: 7 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ASG-REQ-F-007, ASG-REQ-F-008, ASG-REQ-F-009, ASG-REQ-F-010, ASG-REQ-F-011, ASG-REQ-F-012_
  - _Criteria: ASG-C02-AC-01, ASG-C02-AC-02, ASG-C02-AC-03, ASG-C02-AC-04, ASG-C02-AC-05, ASG-C02-AC-06, ASG-C02-AC-07, ASG-C02-AC-08, ASG-C02-AC-09_
  - _Golden cases: ASG-C02-GD-01, ASG-C02-GD-02, ASG-C02-GD-03, ASG-C02-GD-04, ASG-C02-GD-05, ASG-C02-GD-06, ASG-C02-GD-07_
  - _After: ASG-C02-T1, ASG-C02-T2, ASG-C02-T3_
- [ ] ASG-C02-T5 [compliance] Review the handling of money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ASG-REQ-F-007, ASG-REQ-F-008, ASG-REQ-F-009, ASG-REQ-F-010, ASG-REQ-F-011, ASG-REQ-F-012_
  - _After: ASG-C02-T1, ASG-C02-T2, ASG-C02-T3_

## ASG-C03 Show holder and account details on the statement (draft)

**Order of replacement:** 94 of 144, money, security and audit. Money, security or audit, so last: it touches money, personal data, reporting only; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] ASG-C03-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: COSTM01, CUSTREC, CVACT01Y, CVACT03Y.
  - _Requirements: ASG-REQ-F-013, ASG-REQ-F-014, ASG-REQ-F-015, ASG-REQ-F-016, ASG-REQ-F-017, ASG-REQ-F-018, ASG-REQ-F-019_
- [ ] ASG-C03-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ASG-REQ-F-013, ASG-REQ-F-014, ASG-REQ-F-015, ASG-REQ-F-016, ASG-REQ-F-017, ASG-REQ-F-018, ASG-REQ-F-019_
  - _Rules: ASG-BR-013, ASG-BR-014, ASG-BR-015, ASG-BR-016, ASG-BR-017, ASG-BR-018, ASG-BR-019_
  - _After: ASG-C03-T1_
- [ ] ASG-C03-T3 [api] Build the scheduled job
  - Build the scheduled job: CBSTM03A in the legacy source.
  - _Requirements: ASG-REQ-F-013, ASG-REQ-F-014, ASG-REQ-F-015, ASG-REQ-F-016, ASG-REQ-F-017, ASG-REQ-F-018, ASG-REQ-F-019_
  - _Rules: ASG-BR-013, ASG-BR-014, ASG-BR-015, ASG-BR-016, ASG-BR-017, ASG-BR-018, ASG-BR-019_
  - _After: ASG-C03-T1, ASG-C03-T2_
- [ ] ASG-C03-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ASG-C03.json: 3 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ASG-REQ-F-013, ASG-REQ-F-014, ASG-REQ-F-015, ASG-REQ-F-016, ASG-REQ-F-017, ASG-REQ-F-018, ASG-REQ-F-019_
  - _Criteria: ASG-C03-AC-01, ASG-C03-AC-02, ASG-C03-AC-03, ASG-C03-AC-04, ASG-C03-AC-05, ASG-C03-AC-06, ASG-C03-AC-07, ASG-C03-AC-08, ASG-C03-AC-09, ASG-C03-AC-10_
  - _Golden cases: ASG-C03-GD-01, ASG-C03-GD-02, ASG-C03-GD-03_
  - _After: ASG-C03-T1, ASG-C03-T2, ASG-C03-T3_
- [ ] ASG-C03-T5 [compliance] Review the handling of money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ASG-REQ-F-013, ASG-REQ-F-014, ASG-REQ-F-015, ASG-REQ-F-016, ASG-REQ-F-017, ASG-REQ-F-018, ASG-REQ-F-019_
  - _After: ASG-C03-T1, ASG-C03-T2, ASG-C03-T3_

## ASG-C04 List card transactions and statement total (draft)

**Order of replacement:** 95 of 144, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] ASG-C04-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: COSTM01, CUSTREC, CVACT01Y, CVACT03Y.
  - _Requirements: ASG-REQ-F-020, ASG-REQ-F-021, ASG-REQ-F-022, ASG-REQ-F-023, ASG-REQ-F-024_
- [ ] ASG-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ASG-REQ-F-020_
  - _Rules: ASG-BR-020, ASG-BR-021_
  - _After: ASG-C04-T1_
- [ ] ASG-C04-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ASG-REQ-F-021, ASG-REQ-F-022, ASG-REQ-F-024_
  - _Rules: ASG-BR-021, ASG-BR-022, ASG-BR-023, ASG-BR-025_
  - _After: ASG-C04-T1_
- [ ] ASG-C04-T4 [api] Build the scheduled job
  - ASG-BR-024: Look up each card's transactions by card number, for example with a keyed or indexed lookup, or by merging the ordered card list with the ordered transactions. A card with no transactions must give an empty list, not an error. No sequential search with an early stop is needed.
  - _Requirements: ASG-REQ-F-023_
  - _Rules: ASG-BR-024_
  - _After: ASG-C04-T1, ASG-C04-T2, ASG-C04-T3_
- [ ] ASG-C04-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ASG-C04.json: 3 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ASG-REQ-F-020, ASG-REQ-F-021, ASG-REQ-F-022, ASG-REQ-F-023, ASG-REQ-F-024_
  - _Criteria: ASG-C04-AC-01, ASG-C04-AC-02, ASG-C04-AC-03, ASG-C04-AC-04, ASG-C04-AC-05, ASG-C04-AC-06, ASG-C04-AC-07_
  - _Golden cases: ASG-C04-GD-01, ASG-C04-GD-02, ASG-C04-GD-03_
  - _After: ASG-C04-T1, ASG-C04-T2, ASG-C04-T3, ASG-C04-T4_
- [ ] ASG-C04-T6 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ASG-REQ-F-020, ASG-REQ-F-021, ASG-REQ-F-022, ASG-REQ-F-023, ASG-REQ-F-024_
  - _After: ASG-C04-T1, ASG-C04-T2, ASG-C04-T3, ASG-C04-T4_

## TIRC-C09 Validate the details of a new transaction (draft)

**Order of replacement:** 96 of 144, money, security and audit. Money, security or audit, so last: it touches money; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] TIRC-C09-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y.
  - _Requirements: TIRC-REQ-F-097, TIRC-REQ-F-098, TIRC-REQ-F-099, TIRC-REQ-F-100, TIRC-REQ-F-101, TIRC-REQ-F-102, TIRC-REQ-F-103, TIRC-REQ-F-104, TIRC-REQ-F-105, TIRC-REQ-F-106, TIRC-REQ-F-107, TIRC-REQ-F-108, TIRC-REQ-F-109, TIRC-REQ-F-110_
- [ ] TIRC-C09-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TIRC-REQ-F-097, TIRC-REQ-F-098, TIRC-REQ-F-099, TIRC-REQ-F-100, TIRC-REQ-F-101, TIRC-REQ-F-102, TIRC-REQ-F-103, TIRC-REQ-F-104, TIRC-REQ-F-105, TIRC-REQ-F-106, TIRC-REQ-F-107, TIRC-REQ-F-108, TIRC-REQ-F-109_
  - _Rules: TIRC-BR-096, TIRC-BR-097, TIRC-BR-098, TIRC-BR-099, TIRC-BR-100, TIRC-BR-101, TIRC-BR-102, TIRC-BR-103, TIRC-BR-104, TIRC-BR-105, TIRC-BR-106, TIRC-BR-107, TIRC-BR-108_
  - _After: TIRC-C09-T1_
- [ ] TIRC-C09-T3 [api] Build the services behind the screens
  - TIRC-BR-109: Parse the validated amount into a fixed-point decimal with 2 places (never a float), store that value, and format it back as +99999999.99 for display.
  - _Requirements: TIRC-REQ-F-110_
  - _Rules: TIRC-BR-109_
  - _After: TIRC-C09-T1, TIRC-C09-T2_
- [ ] TIRC-C09-T4 [ui-modernization] Build the screen Add transaction (S-TRANSACTION-ADD)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-ADD.
  - text "Type code": Required: 'Type CD can NOT be empty...' Digits only: 'Type CD must be Numeric...'
  - text "Category code": Required: 'Category CD can NOT be empty...' Digits only: 'Category CD must be Numeric...'
  - text "Source": Required: 'Source can NOT be empty...'
  - text "Description": Required: 'Description can NOT be empty...'
  - money "Amount": Required: 'Amount can NOT be empty...' Format: 'Amount should be in format -99999999.99'
  - date "Original date": Required: 'Orig Date can NOT be empty...' Format: 'Orig Date should be in format YYYY-MM-DD'. Real date: 'Orig Date - Not a valid date...' (dates outside the checker's supported range are accepted)
  - date "Processed date": Required: 'Proc Date can NOT be empty...' Format: 'Proc Date should be in format YYYY-MM-DD'. Real date: 'Proc Date - Not a valid date...'
  - text "Merchant name": Required: 'Merchant Name can NOT be empty...'
  - text "Merchant city": Required: 'Merchant City can NOT be empty...'
  - text "Merchant ZIP": Required: 'Merchant Zip can NOT be empty...'
  - button "Add transaction"
  - _Requirements: TIRC-REQ-F-097, TIRC-REQ-F-098, TIRC-REQ-F-099, TIRC-REQ-F-100, TIRC-REQ-F-101, TIRC-REQ-F-102, TIRC-REQ-F-103, TIRC-REQ-F-104, TIRC-REQ-F-105, TIRC-REQ-F-106, TIRC-REQ-F-107, TIRC-REQ-F-108, TIRC-REQ-F-109, TIRC-REQ-F-110_
  - _Rules: TIRC-BR-096, TIRC-BR-097, TIRC-BR-098, TIRC-BR-099, TIRC-BR-100, TIRC-BR-101, TIRC-BR-102, TIRC-BR-103, TIRC-BR-104, TIRC-BR-105, TIRC-BR-106, TIRC-BR-107, TIRC-BR-108, TIRC-BR-109_
  - _After: TIRC-C09-T2, TIRC-C09-T3_
- [ ] TIRC-C09-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 15 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C09.json: 25 cases, 25 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-097, TIRC-REQ-F-098, TIRC-REQ-F-099, TIRC-REQ-F-100, TIRC-REQ-F-101, TIRC-REQ-F-102, TIRC-REQ-F-103, TIRC-REQ-F-104, TIRC-REQ-F-105, TIRC-REQ-F-106, TIRC-REQ-F-107, TIRC-REQ-F-108, TIRC-REQ-F-109, TIRC-REQ-F-110_
  - _Criteria: TIRC-C09-AC-01, TIRC-C09-AC-02, TIRC-C09-AC-03, TIRC-C09-AC-04, TIRC-C09-AC-05, TIRC-C09-AC-06, TIRC-C09-AC-07, TIRC-C09-AC-08, TIRC-C09-AC-09, TIRC-C09-AC-10, TIRC-C09-AC-11, TIRC-C09-AC-12, TIRC-C09-AC-13, TIRC-C09-AC-14, TIRC-C09-AC-15_
  - _Golden cases: TIRC-C09-GD-01, TIRC-C09-GD-02, TIRC-C09-GD-03, TIRC-C09-GD-04, TIRC-C09-GD-05, TIRC-C09-GD-06, TIRC-C09-GD-07, TIRC-C09-GD-08, TIRC-C09-GD-09, TIRC-C09-GD-10, TIRC-C09-GD-11, TIRC-C09-GD-12, TIRC-C09-GD-13, TIRC-C09-GD-14, TIRC-C09-GD-15, TIRC-C09-GD-16, TIRC-C09-GD-17, TIRC-C09-GD-18, TIRC-C09-GD-19, TIRC-C09-GD-20, TIRC-C09-GD-21, TIRC-C09-GD-22, TIRC-C09-GD-23, TIRC-C09-GD-24, TIRC-C09-GD-25_
  - _After: TIRC-C09-T1, TIRC-C09-T2, TIRC-C09-T3, TIRC-C09-T4_
- [ ] TIRC-C09-T6 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: TIRC-REQ-F-097, TIRC-REQ-F-098, TIRC-REQ-F-099, TIRC-REQ-F-100, TIRC-REQ-F-101, TIRC-REQ-F-102, TIRC-REQ-F-103, TIRC-REQ-F-104, TIRC-REQ-F-105, TIRC-REQ-F-106, TIRC-REQ-F-107, TIRC-REQ-F-108, TIRC-REQ-F-109, TIRC-REQ-F-110_
  - _After: TIRC-C09-T1, TIRC-C09-T2, TIRC-C09-T3, TIRC-C09-T4_

## TIRC-C10 Confirm and record a new transaction (draft)

**Order of replacement:** 97 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] TIRC-C10-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y.
  - _Requirements: TIRC-REQ-F-111, TIRC-REQ-F-112, TIRC-REQ-F-113, TIRC-REQ-F-114, TIRC-REQ-F-115, TIRC-REQ-F-116, TIRC-REQ-F-117_
- [ ] TIRC-C10-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TIRC-REQ-F-111, TIRC-REQ-F-112, TIRC-REQ-F-113_
  - _Rules: TIRC-BR-110, TIRC-BR-111, TIRC-BR-112_
  - _After: TIRC-C10-T1_
- [ ] TIRC-C10-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TIRC-REQ-F-116, TIRC-REQ-F-117, TIRC-REQ-F-115_
  - _Rules: TIRC-BR-114, TIRC-BR-115, TIRC-BR-116_
  - _After: TIRC-C10-T1_
- [ ] TIRC-C10-T4 [api] Build the services behind the screens
  - TIRC-BR-113: Insert the new transaction as one record keyed by the assigned ID, so a duplicate key is detected by the store. Assign the next ID with a sequence or a max-plus-one inside the same transaction.
  - _Requirements: TIRC-REQ-F-114_
  - _Rules: TIRC-BR-113_
  - _After: TIRC-C10-T1, TIRC-C10-T2, TIRC-C10-T3_
- [ ] TIRC-C10-T5 [ui-modernization] Build the screen Add transaction (S-TRANSACTION-ADD)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-ADD.
  - message "Result"
  - dialog "Add this transaction?"
  - button "Add transaction"
  - _Requirements: TIRC-REQ-F-111, TIRC-REQ-F-112, TIRC-REQ-F-113, TIRC-REQ-F-114, TIRC-REQ-F-115, TIRC-REQ-F-116, TIRC-REQ-F-117_
  - _Rules: TIRC-BR-110, TIRC-BR-111, TIRC-BR-112, TIRC-BR-113, TIRC-BR-114, TIRC-BR-115, TIRC-BR-116_
  - _After: TIRC-C10-T2, TIRC-C10-T3, TIRC-C10-T4_
- [ ] TIRC-C10-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C10.json: 9 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-111, TIRC-REQ-F-112, TIRC-REQ-F-113, TIRC-REQ-F-114, TIRC-REQ-F-115, TIRC-REQ-F-116, TIRC-REQ-F-117_
  - _Criteria: TIRC-C10-AC-01, TIRC-C10-AC-02, TIRC-C10-AC-03, TIRC-C10-AC-04, TIRC-C10-AC-05, TIRC-C10-AC-06, TIRC-C10-AC-07, TIRC-C10-AC-08_
  - _Golden cases: TIRC-C10-GD-01, TIRC-C10-GD-02, TIRC-C10-GD-03, TIRC-C10-GD-04, TIRC-C10-GD-05, TIRC-C10-GD-06, TIRC-C10-GD-07, TIRC-C10-GD-08, TIRC-C10-GD-09_
  - _After: TIRC-C10-T1, TIRC-C10-T2, TIRC-C10-T3, TIRC-C10-T4, TIRC-C10-T5_
- [ ] TIRC-C10-T7 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: TIRC-REQ-F-111, TIRC-REQ-F-112, TIRC-REQ-F-113, TIRC-REQ-F-114, TIRC-REQ-F-115, TIRC-REQ-F-116, TIRC-REQ-F-117_
  - _After: TIRC-C10-T1, TIRC-C10-T2, TIRC-C10-T3, TIRC-C10-T4, TIRC-C10-T5_

## TIRC-C11 Enter and leave the Transaction Add screen (draft)

**Order of replacement:** 98 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] TIRC-C11-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y.
  - _Requirements: TIRC-REQ-F-118, TIRC-REQ-F-119, TIRC-REQ-F-120, TIRC-REQ-F-121_
- [ ] TIRC-C11-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TIRC-REQ-F-118_
  - _Rules: TIRC-BR-117_
  - _After: TIRC-C11-T1_
- [ ] TIRC-C11-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TIRC-REQ-F-119_
  - _Rules: TIRC-BR-118_
  - _After: TIRC-C11-T1_
- [ ] TIRC-C11-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TIRC-REQ-F-118, TIRC-REQ-F-119_
  - _Rules: TIRC-BR-117, TIRC-BR-118_
  - _After: TIRC-C11-T1, TIRC-C11-T2, TIRC-C11-T3_
- [ ] TIRC-C11-T5 [ui-modernization] Build the screen Add transaction (S-TRANSACTION-ADD)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-ADD.
  - text "Account ID": Enter an account ID or a card number: 'Account or Card Number must be entered...'. Digits only: 'Account ID must be Numeric...'. Must exist: 'Account ID NOT found...'
  - message "Result"
  - _Requirements: TIRC-REQ-F-119, TIRC-REQ-F-121, TIRC-REQ-F-120_
  - _Rules: TIRC-BR-118, TIRC-BR-119, TIRC-BR-120_
  - _After: TIRC-C11-T2, TIRC-C11-T3, TIRC-C11-T4_
- [ ] TIRC-C11-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - display "Signed in as"
  - nav "Main navigation"
  - _Requirements: TIRC-REQ-F-118, TIRC-REQ-F-120_
  - _Rules: TIRC-BR-117, TIRC-BR-119_
  - _After: TIRC-C11-T2, TIRC-C11-T3, TIRC-C11-T4_
- [ ] TIRC-C11-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 2 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C11.json: 6 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-118, TIRC-REQ-F-119, TIRC-REQ-F-120, TIRC-REQ-F-121_
  - _Criteria: TIRC-C11-AC-01, TIRC-C11-AC-02_
  - _Golden cases: TIRC-C11-GD-01, TIRC-C11-GD-02, TIRC-C11-GD-03, TIRC-C11-GD-04, TIRC-C11-GD-05, TIRC-C11-GD-06_
  - _After: TIRC-C11-T1, TIRC-C11-T2, TIRC-C11-T3, TIRC-C11-T4, TIRC-C11-T5, TIRC-C11-T6_
- [ ] TIRC-C11-T8 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: TIRC-REQ-F-118, TIRC-REQ-F-119, TIRC-REQ-F-120, TIRC-REQ-F-121_
  - _After: TIRC-C11-T1, TIRC-C11-T2, TIRC-C11-T3, TIRC-C11-T4, TIRC-C11-T5, TIRC-C11-T6_

## TIRC-C12 Add a transaction online (draft)

**Order of replacement:** 99 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] TIRC-C12-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y.
  - _Requirements: TIRC-REQ-F-122, TIRC-REQ-F-123, TIRC-REQ-F-124, TIRC-REQ-F-125, TIRC-REQ-F-126, TIRC-REQ-F-127, TIRC-REQ-F-128, TIRC-REQ-F-129, TIRC-REQ-F-130, TIRC-REQ-F-131, TIRC-REQ-F-132, TIRC-REQ-F-133, TIRC-REQ-F-134, TIRC-REQ-F-135, TIRC-REQ-F-136, TIRC-REQ-F-137, TIRC-REQ-F-138, TIRC-REQ-F-139_
- [ ] TIRC-C12-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TIRC-REQ-F-123, TIRC-REQ-F-124, TIRC-REQ-F-125, TIRC-REQ-F-126, TIRC-REQ-F-127, TIRC-REQ-F-128, TIRC-REQ-F-129, TIRC-REQ-F-130, TIRC-REQ-F-131, TIRC-REQ-F-132, TIRC-REQ-F-133, TIRC-REQ-F-134, TIRC-REQ-F-135, TIRC-REQ-F-136, TIRC-REQ-F-139_
  - _Rules: TIRC-BR-122, TIRC-BR-123, TIRC-BR-124, TIRC-BR-125, TIRC-BR-126, TIRC-BR-127, TIRC-BR-128, TIRC-BR-129, TIRC-BR-130, TIRC-BR-131, TIRC-BR-132, TIRC-BR-133, TIRC-BR-134, TIRC-BR-135, TIRC-BR-138_
  - _After: TIRC-C12-T1_
- [ ] TIRC-C12-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TIRC-REQ-F-137_
  - _Rules: TIRC-BR-136_
  - _After: TIRC-C12-T1_
- [ ] TIRC-C12-T4 [api] Build the services behind the screens
  - TIRC-BR-121: Handle the add request in one server-side step that validates the whole entry and then either asks for confirmation or saves the transaction.
  - _Requirements: TIRC-REQ-F-122_
  - _Rules: TIRC-BR-121_
  - _After: TIRC-C12-T1, TIRC-C12-T2, TIRC-C12-T3_
- [ ] TIRC-C12-T5 [ui-modernization] Build the screen Add transaction (S-TRANSACTION-ADD)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-ADD.
  - button "Copy last transaction"
  - text "Type code": Required: 'Type CD can NOT be empty...' Digits only: 'Type CD must be Numeric...'
  - text "Category code": Required: 'Category CD can NOT be empty...' Digits only: 'Category CD must be Numeric...'
  - date "Original date": Required: 'Orig Date can NOT be empty...' Format: 'Orig Date should be in format YYYY-MM-DD'. Real date: 'Orig Date - Not a valid date...' (dates outside the checker's supported range are accepted)
  - date "Processed date": Required: 'Proc Date can NOT be empty...' Format: 'Proc Date should be in format YYYY-MM-DD'. Real date: 'Proc Date - Not a valid date...'
  - text "Merchant ID": Required: 'Merchant ID can NOT be empty...' Digits only: 'Merchant ID must be Numeric...'
  - button "Add transaction"
  - button "Clear"
  - message "Result"
  - dialog "Add this transaction?"
  - button "Add transaction"
  - _Requirements: TIRC-REQ-F-122, TIRC-REQ-F-123, TIRC-REQ-F-124, TIRC-REQ-F-125, TIRC-REQ-F-126, TIRC-REQ-F-127, TIRC-REQ-F-128, TIRC-REQ-F-129, TIRC-REQ-F-131, TIRC-REQ-F-133, TIRC-REQ-F-134, TIRC-REQ-F-138, TIRC-REQ-F-139_
  - _Rules: TIRC-BR-121, TIRC-BR-122, TIRC-BR-123, TIRC-BR-124, TIRC-BR-125, TIRC-BR-126, TIRC-BR-127, TIRC-BR-128, TIRC-BR-130, TIRC-BR-132, TIRC-BR-133, TIRC-BR-137, TIRC-BR-138_
  - _After: TIRC-C12-T2, TIRC-C12-T3, TIRC-C12-T4_
- [ ] TIRC-C12-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 20 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C12.json: 23 cases, 16 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-122, TIRC-REQ-F-123, TIRC-REQ-F-124, TIRC-REQ-F-125, TIRC-REQ-F-126, TIRC-REQ-F-127, TIRC-REQ-F-128, TIRC-REQ-F-129, TIRC-REQ-F-130, TIRC-REQ-F-131, TIRC-REQ-F-132, TIRC-REQ-F-133, TIRC-REQ-F-134, TIRC-REQ-F-135, TIRC-REQ-F-136, TIRC-REQ-F-137, TIRC-REQ-F-138, TIRC-REQ-F-139_
  - _Criteria: TIRC-C12-AC-01, TIRC-C12-AC-02, TIRC-C12-AC-03, TIRC-C12-AC-04, TIRC-C12-AC-05, TIRC-C12-AC-06, TIRC-C12-AC-07, TIRC-C12-AC-08, TIRC-C12-AC-09, TIRC-C12-AC-10, TIRC-C12-AC-11, TIRC-C12-AC-12, TIRC-C12-AC-13, TIRC-C12-AC-14, TIRC-C12-AC-15, TIRC-C12-AC-16, TIRC-C12-AC-17, TIRC-C12-AC-18, TIRC-C12-AC-19, TIRC-C12-AC-20_
  - _Golden cases: TIRC-C12-GD-01, TIRC-C12-GD-02, TIRC-C12-GD-03, TIRC-C12-GD-04, TIRC-C12-GD-05, TIRC-C12-GD-06, TIRC-C12-GD-07, TIRC-C12-GD-08, TIRC-C12-GD-09, TIRC-C12-GD-10, TIRC-C12-GD-11, TIRC-C12-GD-12, TIRC-C12-GD-13, TIRC-C12-GD-14, TIRC-C12-GD-15, TIRC-C12-GD-16, TIRC-C12-GD-17, TIRC-C12-GD-18, TIRC-C12-GD-19, TIRC-C12-GD-20, TIRC-C12-GD-21, TIRC-C12-GD-22, TIRC-C12-GD-23_
  - _After: TIRC-C12-T1, TIRC-C12-T2, TIRC-C12-T3, TIRC-C12-T4, TIRC-C12-T5_
- [ ] TIRC-C12-T7 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: TIRC-REQ-F-122, TIRC-REQ-F-123, TIRC-REQ-F-124, TIRC-REQ-F-125, TIRC-REQ-F-126, TIRC-REQ-F-127, TIRC-REQ-F-128, TIRC-REQ-F-129, TIRC-REQ-F-130, TIRC-REQ-F-131, TIRC-REQ-F-132, TIRC-REQ-F-133, TIRC-REQ-F-134, TIRC-REQ-F-135, TIRC-REQ-F-136, TIRC-REQ-F-137, TIRC-REQ-F-138, TIRC-REQ-F-139_
  - _After: TIRC-C12-T1, TIRC-C12-T2, TIRC-C12-T3, TIRC-C12-T4, TIRC-C12-T5_

## CADFM-C01 Decide card authorization requests (draft)

**Order of replacement:** 100 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] CADFM-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
  - _Requirements: CADFM-REQ-F-001, CADFM-REQ-F-002, CADFM-REQ-F-003, CADFM-REQ-F-004, CADFM-REQ-F-005, CADFM-REQ-F-006, CADFM-REQ-F-007_
- [ ] CADFM-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CADFM-REQ-F-001, CADFM-REQ-F-002, CADFM-REQ-F-003, CADFM-REQ-F-004, CADFM-REQ-F-005, CADFM-REQ-F-006, CADFM-REQ-F-007_
  - _Rules: CADFM-BR-001, CADFM-BR-002, CADFM-BR-003, CADFM-BR-004, CADFM-BR-005, CADFM-BR-006, CADFM-BR-007_
  - _After: CADFM-C01-T1_
- [ ] CADFM-C01-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CADFM-REQ-F-001, CADFM-REQ-F-002, CADFM-REQ-F-003, CADFM-REQ-F-004, CADFM-REQ-F-005, CADFM-REQ-F-006, CADFM-REQ-F-007_
  - _Rules: CADFM-BR-001, CADFM-BR-002, CADFM-BR-003, CADFM-BR-004, CADFM-BR-005, CADFM-BR-006, CADFM-BR-007_
  - _After: CADFM-C01-T1, CADFM-C01-T2_
- [ ] CADFM-C01-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 11 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C01.json: 17 cases, 10 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CADFM-REQ-F-001, CADFM-REQ-F-002, CADFM-REQ-F-003, CADFM-REQ-F-004, CADFM-REQ-F-005, CADFM-REQ-F-006, CADFM-REQ-F-007_
  - _Criteria: CADFM-C01-AC-01, CADFM-C01-AC-02, CADFM-C01-AC-03, CADFM-C01-AC-04, CADFM-C01-AC-05, CADFM-C01-AC-06, CADFM-C01-AC-07, CADFM-C01-AC-08, CADFM-C01-AC-09, CADFM-C01-AC-10, CADFM-C01-AC-11_
  - _Golden cases: CADFM-C01-GD-01, CADFM-C01-GD-02, CADFM-C01-GD-03, CADFM-C01-GD-04, CADFM-C01-GD-05, CADFM-C01-GD-06, CADFM-C01-GD-07, CADFM-C01-GD-08, CADFM-C01-GD-09, CADFM-C01-GD-10, CADFM-C01-GD-11, CADFM-C01-GD-12, CADFM-C01-GD-13, CADFM-C01-GD-14, CADFM-C01-GD-15, CADFM-C01-GD-16, CADFM-C01-GD-17_
  - _After: CADFM-C01-T1, CADFM-C01-T2, CADFM-C01-T3_
- [ ] CADFM-C01-T5 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CADFM-REQ-F-001, CADFM-REQ-F-002, CADFM-REQ-F-003, CADFM-REQ-F-004, CADFM-REQ-F-005, CADFM-REQ-F-006, CADFM-REQ-F-007_
  - _After: CADFM-C01-T1, CADFM-C01-T2, CADFM-C01-T3_

## CADFM-C02 Look up card, account, customer and pending summary (draft)

**Order of replacement:** 101 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] CADFM-C02-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
  - _Requirements: CADFM-REQ-F-008, CADFM-REQ-F-009, CADFM-REQ-F-010, CADFM-REQ-F-011, CADFM-REQ-F-012, CADFM-REQ-F-013_
- [ ] CADFM-C02-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CADFM-REQ-F-008, CADFM-REQ-F-009, CADFM-REQ-F-010, CADFM-REQ-F-011, CADFM-REQ-F-012, CADFM-REQ-F-013_
  - _Rules: CADFM-BR-008, CADFM-BR-009, CADFM-BR-010, CADFM-BR-011_
  - _After: CADFM-C02-T1_
- [ ] CADFM-C02-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CADFM-REQ-F-008, CADFM-REQ-F-009, CADFM-REQ-F-010, CADFM-REQ-F-011, CADFM-REQ-F-012, CADFM-REQ-F-013_
  - _Rules: CADFM-BR-008, CADFM-BR-009, CADFM-BR-010, CADFM-BR-011_
  - _After: CADFM-C02-T1, CADFM-C02-T2_
- [ ] CADFM-C02-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C02.json: 7 cases, 7 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CADFM-REQ-F-008, CADFM-REQ-F-009, CADFM-REQ-F-010, CADFM-REQ-F-011, CADFM-REQ-F-012, CADFM-REQ-F-013_
  - _Criteria: CADFM-C02-AC-01, CADFM-C02-AC-02, CADFM-C02-AC-03, CADFM-C02-AC-04, CADFM-C02-AC-05, CADFM-C02-AC-06, CADFM-C02-AC-07_
  - _Golden cases: CADFM-C02-GD-01, CADFM-C02-GD-02, CADFM-C02-GD-03, CADFM-C02-GD-04, CADFM-C02-GD-05, CADFM-C02-GD-06, CADFM-C02-GD-07_
  - _After: CADFM-C02-T1, CADFM-C02-T2, CADFM-C02-T3_
- [ ] CADFM-C02-T5 [compliance] Review the handling of card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CADFM-REQ-F-008, CADFM-REQ-F-009, CADFM-REQ-F-010, CADFM-REQ-F-011, CADFM-REQ-F-012, CADFM-REQ-F-013_
  - _After: CADFM-C02-T1, CADFM-C02-T2, CADFM-C02-T3_

## CADFM-C03 Record authorization in pending summary and detail (draft)

**Order of replacement:** 102 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] CADFM-C03-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
  - _Requirements: CADFM-REQ-F-014, CADFM-REQ-F-015, CADFM-REQ-F-016, CADFM-REQ-F-017, CADFM-REQ-F-018, CADFM-REQ-F-019, CADFM-REQ-F-020, CADFM-REQ-F-021, CADFM-REQ-F-022_
- [ ] CADFM-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CADFM-REQ-F-014, CADFM-REQ-F-017, CADFM-REQ-F-018, CADFM-REQ-F-019, CADFM-REQ-F-020, CADFM-REQ-F-021_
  - _Rules: CADFM-BR-012, CADFM-BR-013, CADFM-BR-016, CADFM-BR-017, CADFM-BR-018, CADFM-BR-019, CADFM-BR-020_
  - _After: CADFM-C03-T1_
- [ ] CADFM-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CADFM-REQ-F-016_
  - _Rules: CADFM-BR-013, CADFM-BR-014, CADFM-BR-015_
  - _After: CADFM-C03-T1_
- [ ] CADFM-C03-T4 [api] Build the services behind the screens
  - CADFM-BR-013: Create the account's pending-totals row (keyed by account ID, with customer ID and zeroed totals plus this authorization) in the same transaction as the authorization record; a failed insert raises 'I003' and aborts the request.
  - CADFM-BR-014: Update the existing pending-totals row for the account in place (an upsert shared with the insert case is acceptable); a failed update raises 'I003' and aborts the request. Guard against concurrent updates to the same account's totals.
  - CADFM-BR-021: Store a full authorization timestamp (to the millisecond) on each pending authorization and index it descending per account; the inverted YYDDD/HHMMSS key is only a legacy device for newest-first ordering and need not be reproduced.
  - _Requirements: CADFM-REQ-F-015, CADFM-REQ-F-022_
  - _Rules: CADFM-BR-014, CADFM-BR-021_
  - _After: CADFM-C03-T1, CADFM-C03-T2, CADFM-C03-T3_
- [ ] CADFM-C03-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C03.json: 7 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CADFM-REQ-F-014, CADFM-REQ-F-015, CADFM-REQ-F-016, CADFM-REQ-F-017, CADFM-REQ-F-018, CADFM-REQ-F-019, CADFM-REQ-F-020, CADFM-REQ-F-021, CADFM-REQ-F-022_
  - _Criteria: CADFM-C03-AC-01, CADFM-C03-AC-02, CADFM-C03-AC-03, CADFM-C03-AC-04, CADFM-C03-AC-05, CADFM-C03-AC-06, CADFM-C03-AC-07, CADFM-C03-AC-08, CADFM-C03-AC-09, CADFM-C03-AC-10_
  - _Golden cases: CADFM-C03-GD-01, CADFM-C03-GD-02, CADFM-C03-GD-03, CADFM-C03-GD-04, CADFM-C03-GD-05, CADFM-C03-GD-06, CADFM-C03-GD-07_
  - _After: CADFM-C03-T1, CADFM-C03-T2, CADFM-C03-T3, CADFM-C03-T4_
- [ ] CADFM-C03-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CADFM-REQ-F-014, CADFM-REQ-F-015, CADFM-REQ-F-016, CADFM-REQ-F-017, CADFM-REQ-F-018, CADFM-REQ-F-019, CADFM-REQ-F-020, CADFM-REQ-F-021, CADFM-REQ-F-022_
  - _After: CADFM-C03-T1, CADFM-C03-T2, CADFM-C03-T3, CADFM-C03-T4_

## CADFM-C07 Answer account inquiry requests (draft)

**Order of replacement:** 103 of 144, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] CADFM-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y (see data-contracts.md).
  - _Requirements: CADFM-REQ-F-042, CADFM-REQ-F-043, CADFM-REQ-F-044, CADFM-REQ-F-045, CADFM-REQ-F-046, CADFM-REQ-F-047, CADFM-REQ-F-048, CADFM-REQ-F-049_
- [ ] CADFM-C07-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CADFM-REQ-F-042, CADFM-REQ-F-043, CADFM-REQ-F-044_
  - _Rules: CADFM-BR-040, CADFM-BR-041, CADFM-BR-042_
  - _After: CADFM-C07-T1_
- [ ] CADFM-C07-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CADFM-REQ-F-045, CADFM-REQ-F-046_
  - _Rules: CADFM-BR-043, CADFM-BR-044_
  - _After: CADFM-C07-T1_
- [ ] CADFM-C07-T4 [api] Build the services behind the screens
  - CADFM-BR-045: Open message-channel connections in a scoped resource (try-with-resources or equivalent) so only those actually opened are closed, on normal end and on error.
  - CADFM-BR-046: The reply destination is fixed configuration (the account reply channel, 'CARD.DEMO.REPLY.ACCT' today); the request's reply-to field is ignored.
  - CADFM-BR-047: Replies are text messages of fixed 1000-byte length carrying the request's message ID and correlation ID so the requester can match them, sent transactionally with the processing of the request.
  - _Requirements: CADFM-REQ-F-047, CADFM-REQ-F-048, CADFM-REQ-F-049_
  - _Rules: CADFM-BR-045, CADFM-BR-046, CADFM-BR-047_
  - _After: CADFM-C07-T1, CADFM-C07-T2, CADFM-C07-T3_
- [ ] CADFM-C07-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C07.json: 8 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CADFM-REQ-F-042, CADFM-REQ-F-043, CADFM-REQ-F-044, CADFM-REQ-F-045, CADFM-REQ-F-046, CADFM-REQ-F-047, CADFM-REQ-F-048, CADFM-REQ-F-049_
  - _Criteria: CADFM-C07-AC-01, CADFM-C07-AC-02, CADFM-C07-AC-03, CADFM-C07-AC-04, CADFM-C07-AC-05, CADFM-C07-AC-06, CADFM-C07-AC-07, CADFM-C07-AC-08, CADFM-C07-AC-09_
  - _Golden cases: CADFM-C07-GD-01, CADFM-C07-GD-02, CADFM-C07-GD-03, CADFM-C07-GD-04, CADFM-C07-GD-05, CADFM-C07-GD-06, CADFM-C07-GD-07, CADFM-C07-GD-08_
  - _After: CADFM-C07-T1, CADFM-C07-T2, CADFM-C07-T3, CADFM-C07-T4_
- [ ] CADFM-C07-T6 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CADFM-REQ-F-042, CADFM-REQ-F-043, CADFM-REQ-F-044, CADFM-REQ-F-045, CADFM-REQ-F-046, CADFM-REQ-F-047, CADFM-REQ-F-048, CADFM-REQ-F-049_
  - _After: CADFM-C07-T1, CADFM-C07-T2, CADFM-C07-T3, CADFM-C07-T4_

## CADFM-C09 Decide and answer card authorization requests (draft)

**Order of replacement:** 104 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] CADFM-C09-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
  - _Requirements: CADFM-REQ-F-063, CADFM-REQ-F-064, CADFM-REQ-F-065, CADFM-REQ-F-066, CADFM-REQ-F-067, CADFM-REQ-F-068, CADFM-REQ-N-001, CADFM-REQ-F-069_
- [ ] CADFM-C09-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: CADFM-BR-064.
  - _Requirements: CADFM-REQ-F-063, CADFM-REQ-F-064, CADFM-REQ-F-065, CADFM-REQ-F-066_
  - _Rules: CADFM-BR-061, CADFM-BR-062, CADFM-BR-063, CADFM-BR-064_
  - _After: CADFM-C09-T1_
- [ ] CADFM-C09-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CADFM-REQ-F-069_
  - _Rules: CADFM-BR-067_
  - _After: CADFM-C09-T1_
- [ ] CADFM-C09-T4 [api] Build the services behind the screens
  - CADFM-BR-065: Define the authorization response as a message contract: card number, transaction id, authorization id code, response code, reason code and approved amount, comma-separated with a comma after each field, for compatibility with existing requesters.
  - CADFM-BR-066: Publish the response to the request's reply-to destination with its correlation id, non-persistent with a 5-second time-to-live, and outside the request's database transaction so it is sent even if later updates roll back.
  - _Requirements: CADFM-REQ-F-067, CADFM-REQ-F-068, CADFM-REQ-N-001_
  - _Rules: CADFM-BR-065, CADFM-BR-066_
  - _After: CADFM-C09-T1, CADFM-C09-T2, CADFM-C09-T3_
- [ ] CADFM-C09-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C09.json: 14 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CADFM-REQ-F-063, CADFM-REQ-F-064, CADFM-REQ-F-065, CADFM-REQ-F-066, CADFM-REQ-F-067, CADFM-REQ-F-068, CADFM-REQ-N-001, CADFM-REQ-F-069_
  - _Criteria: CADFM-C09-AC-01, CADFM-C09-AC-02, CADFM-C09-AC-03, CADFM-C09-AC-04, CADFM-C09-AC-05, CADFM-C09-AC-06, CADFM-C09-AC-07, CADFM-C09-AC-08_
  - _Golden cases: CADFM-C09-GD-01, CADFM-C09-GD-02, CADFM-C09-GD-03, CADFM-C09-GD-04, CADFM-C09-GD-05, CADFM-C09-GD-06, CADFM-C09-GD-07, CADFM-C09-GD-08, CADFM-C09-GD-09, CADFM-C09-GD-10, CADFM-C09-GD-11, CADFM-C09-GD-12, CADFM-C09-GD-13, CADFM-C09-GD-14_
  - _After: CADFM-C09-T1, CADFM-C09-T2, CADFM-C09-T3, CADFM-C09-T4_
- [ ] CADFM-C09-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CADFM-REQ-F-063, CADFM-REQ-F-064, CADFM-REQ-F-065, CADFM-REQ-F-066, CADFM-REQ-F-067, CADFM-REQ-F-068, CADFM-REQ-N-001, CADFM-REQ-F-069_
  - _After: CADFM-C09-T1, CADFM-C09-T2, CADFM-C09-T3, CADFM-C09-T4_

## CADFM-C11 Look up an account's pending authorizations (draft)

**Order of replacement:** 105 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] CADFM-C11-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CVACT02Y.
  - _Requirements: CADFM-REQ-F-074, CADFM-REQ-F-075, CADFM-REQ-F-076, CADFM-REQ-F-077, CADFM-REQ-F-078, CADFM-REQ-F-079, CADFM-REQ-F-080, CADFM-REQ-F-081, CADFM-REQ-F-082, CADFM-REQ-F-083, CADFM-REQ-F-084, CADFM-REQ-F-085, CADFM-REQ-F-086, CADFM-REQ-F-087_
- [ ] CADFM-C11-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CADFM-REQ-F-075, CADFM-REQ-F-076, CADFM-REQ-F-077, CADFM-REQ-F-078, CADFM-REQ-F-080, CADFM-REQ-F-081_
  - _Rules: CADFM-BR-073, CADFM-BR-074, CADFM-BR-075, CADFM-BR-076, CADFM-BR-077, CADFM-BR-078, CADFM-BR-080, CADFM-BR-081_
  - _After: CADFM-C11-T1_
- [ ] CADFM-C11-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CADFM-REQ-F-082, CADFM-REQ-F-079, CADFM-REQ-F-084, CADFM-REQ-F-085_
  - _Rules: CADFM-BR-079, CADFM-BR-082, CADFM-BR-084, CADFM-BR-085_
  - _After: CADFM-C11-T1_
- [ ] CADFM-C11-T4 [api] Build the services behind the screens
  - CADFM-BR-078: A single account-view query: look up the card link by account number, then the account and customer by their keys, and return the details with the first page of pending authorizations (empty when there are none), with paging reset to the start.
  - CADFM-BR-083: A keyed lookup of the pending totals by account id; absence is a normal result (zero totals, no list), not an error.
  - _Requirements: CADFM-REQ-F-083_
  - _Rules: CADFM-BR-078, CADFM-BR-083_
  - _After: CADFM-C11-T1, CADFM-C11-T2, CADFM-C11-T3_
- [ ] CADFM-C11-T5 [ui-modernization] Build the screen Pending authorizations (S-AUTH-LIST)
  - To the prototype: ui-reference/index.html#/S-AUTH-LIST.
  - form "Find account"
  - search "Account ID": Required: 'Please enter Acct Id...'. Digits only: 'Acct Id must be Numeric ...'. Must exist: 'Account:<account> not found in XREF file.', 'Account:<account> not found in ACCT file.' or 'Customer:<customer> not found in CUST file.' Errors appear under the field, focus returns to it and the previous account's details are cleared.
  - button "Find"
  - message "Status message": Unsupported key (anything other than Enter, Main menu, Previous page or Next page): 'Invalid key pressed. Please see below...' with focus returned to Account ID and the screen redisplayed. System errors: 'Account:<key> System error while reading XREF file.' (or ACCT / CUST file) with the response and reason codes.
  - display "Customer ID"
  - display "Customer name"
  - display "Address"
  - display "Phone"
  - display "Credit limit"
  - display "Cash limit"
  - display "Credit balance"
  - display "Cash balance"
  - display "Approved"
  - display "Declined"
  - link "View details": Only a row that holds an authorization can be opened; the legacy 'Invalid selection. Valid value is S' cannot occur because there is no selection code to type.
  - _Requirements: CADFM-REQ-F-074, CADFM-REQ-F-075, CADFM-REQ-F-076, CADFM-REQ-F-077, CADFM-REQ-F-078, CADFM-REQ-F-079, CADFM-REQ-F-080, CADFM-REQ-F-081, CADFM-REQ-F-082, CADFM-REQ-F-083, CADFM-REQ-F-084, CADFM-REQ-F-085, CADFM-REQ-F-087, CADFM-REQ-F-086_
  - _Rules: CADFM-BR-072, CADFM-BR-073, CADFM-BR-074, CADFM-BR-075, CADFM-BR-076, CADFM-BR-077, CADFM-BR-078, CADFM-BR-079, CADFM-BR-080, CADFM-BR-081, CADFM-BR-082, CADFM-BR-083, CADFM-BR-084, CADFM-BR-085, CADFM-BR-086, CADFM-BR-087_
  - _After: CADFM-C11-T2, CADFM-C11-T3, CADFM-C11-T4_
- [ ] CADFM-C11-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 18 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C11.json: 14 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CADFM-REQ-F-074, CADFM-REQ-F-075, CADFM-REQ-F-076, CADFM-REQ-F-077, CADFM-REQ-F-078, CADFM-REQ-F-079, CADFM-REQ-F-080, CADFM-REQ-F-081, CADFM-REQ-F-082, CADFM-REQ-F-083, CADFM-REQ-F-084, CADFM-REQ-F-085, CADFM-REQ-F-086, CADFM-REQ-F-087_
  - _Criteria: CADFM-C11-AC-01, CADFM-C11-AC-02, CADFM-C11-AC-03, CADFM-C11-AC-04, CADFM-C11-AC-05, CADFM-C11-AC-06, CADFM-C11-AC-07, CADFM-C11-AC-08, CADFM-C11-AC-09, CADFM-C11-AC-10, CADFM-C11-AC-11, CADFM-C11-AC-12, CADFM-C11-AC-13, CADFM-C11-AC-14, CADFM-C11-AC-15, CADFM-C11-AC-16, CADFM-C11-AC-17, CADFM-C11-AC-18_
  - _Golden cases: CADFM-C11-GD-01, CADFM-C11-GD-02, CADFM-C11-GD-03, CADFM-C11-GD-04, CADFM-C11-GD-05, CADFM-C11-GD-06, CADFM-C11-GD-07, CADFM-C11-GD-08, CADFM-C11-GD-09, CADFM-C11-GD-10, CADFM-C11-GD-11, CADFM-C11-GD-12, CADFM-C11-GD-13, CADFM-C11-GD-14_
  - _After: CADFM-C11-T1, CADFM-C11-T2, CADFM-C11-T3, CADFM-C11-T4, CADFM-C11-T5_
- [ ] CADFM-C11-T7 [compliance] Review the handling of card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CADFM-REQ-F-074, CADFM-REQ-F-075, CADFM-REQ-F-076, CADFM-REQ-F-077, CADFM-REQ-F-078, CADFM-REQ-F-079, CADFM-REQ-F-080, CADFM-REQ-F-081, CADFM-REQ-F-082, CADFM-REQ-F-083, CADFM-REQ-F-084, CADFM-REQ-F-085, CADFM-REQ-F-086, CADFM-REQ-F-087_
  - _After: CADFM-C11-T1, CADFM-C11-T2, CADFM-C11-T3, CADFM-C11-T4, CADFM-C11-T5_

## CADFM-C12 Browse pending authorizations page by page (draft)

**Order of replacement:** 106 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] CADFM-C12-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CVACT02Y.
  - _Requirements: CADFM-REQ-F-088, CADFM-REQ-F-089, CADFM-REQ-F-090, CADFM-REQ-F-091, CADFM-REQ-F-092, CADFM-REQ-F-093, CADFM-REQ-F-094, CADFM-REQ-F-095, CADFM-REQ-F-096, CADFM-REQ-F-097_
- [ ] CADFM-C12-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CADFM-REQ-F-088, CADFM-REQ-F-089, CADFM-REQ-F-091_
  - _Rules: CADFM-BR-088, CADFM-BR-089, CADFM-BR-091, CADFM-BR-092_
  - _After: CADFM-C12-T1_
- [ ] CADFM-C12-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CADFM-REQ-F-090_
  - _Rules: CADFM-BR-090_
  - _After: CADFM-C12-T1_
- [ ] CADFM-C12-T4 [api] Build the services behind the screens
  - CADFM-BR-094: Keyset pagination backward: keep the first authorization key of each page shown so paging back re-queries from that key, newest first, for up to five rows.
  - CADFM-BR-097: Keyset pagination forward: query the five authorizations after the last key shown (plus one to know whether a further page exists); with no last key, start from the beginning.
  - _Requirements: CADFM-REQ-F-095_
  - _Rules: CADFM-BR-097_
  - _After: CADFM-C12-T1, CADFM-C12-T2, CADFM-C12-T3_
- [ ] CADFM-C12-T5 [ui-modernization] Build the screen Pending authorizations (S-AUTH-LIST)
  - To the prototype: ui-reference/index.html#/S-AUTH-LIST.
  - table "Pending authorizations"
  - button "Previous page": On the first page the button is disabled and announces 'You are already at the top of the page...'
  - button "Next page": On the last page the button is disabled and announces 'You are already at the bottom of the page...'
  - _Requirements: CADFM-REQ-F-088, CADFM-REQ-F-089, CADFM-REQ-F-090, CADFM-REQ-F-091, CADFM-REQ-F-092, CADFM-REQ-F-093, CADFM-REQ-F-094, CADFM-REQ-F-095, CADFM-REQ-F-096, CADFM-REQ-F-097_
  - _Rules: CADFM-BR-088, CADFM-BR-089, CADFM-BR-090, CADFM-BR-091, CADFM-BR-092, CADFM-BR-093, CADFM-BR-094, CADFM-BR-095, CADFM-BR-096, CADFM-BR-097, CADFM-BR-098, CADFM-BR-099_
  - _After: CADFM-C12-T2, CADFM-C12-T3, CADFM-C12-T4_
- [ ] CADFM-C12-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C12.json: 10 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CADFM-REQ-F-088, CADFM-REQ-F-089, CADFM-REQ-F-090, CADFM-REQ-F-091, CADFM-REQ-F-092, CADFM-REQ-F-093, CADFM-REQ-F-094, CADFM-REQ-F-095, CADFM-REQ-F-096, CADFM-REQ-F-097_
  - _Criteria: CADFM-C12-AC-01, CADFM-C12-AC-02, CADFM-C12-AC-03, CADFM-C12-AC-04, CADFM-C12-AC-05, CADFM-C12-AC-06, CADFM-C12-AC-07, CADFM-C12-AC-08, CADFM-C12-AC-09, CADFM-C12-AC-10_
  - _Golden cases: CADFM-C12-GD-01, CADFM-C12-GD-02, CADFM-C12-GD-03, CADFM-C12-GD-04, CADFM-C12-GD-05, CADFM-C12-GD-06, CADFM-C12-GD-07, CADFM-C12-GD-08, CADFM-C12-GD-09, CADFM-C12-GD-10_
  - _After: CADFM-C12-T1, CADFM-C12-T2, CADFM-C12-T3, CADFM-C12-T4, CADFM-C12-T5_
- [ ] CADFM-C12-T7 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CADFM-REQ-F-088, CADFM-REQ-F-089, CADFM-REQ-F-090, CADFM-REQ-F-091, CADFM-REQ-F-092, CADFM-REQ-F-093, CADFM-REQ-F-094, CADFM-REQ-F-095, CADFM-REQ-F-096, CADFM-REQ-F-097_
  - _After: CADFM-C12-T1, CADFM-C12-T2, CADFM-C12-T3, CADFM-C12-T4, CADFM-C12-T5_

## CADFM-C13 View an authorization's details (draft)

**Order of replacement:** 107 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] CADFM-C13-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CVACT02Y.
  - _Requirements: CADFM-REQ-F-098, CADFM-REQ-F-099, CADFM-REQ-F-100, CADFM-REQ-F-101, CADFM-REQ-F-102, CADFM-REQ-F-103, CADFM-REQ-F-104, CADFM-REQ-F-105, CADFM-REQ-F-106, CADFM-REQ-F-107, CADFM-REQ-F-108, CADFM-REQ-F-109, CADFM-REQ-F-110, CADFM-REQ-F-111, CADFM-REQ-F-112, CADFM-REQ-F-113_
- [ ] CADFM-C13-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CADFM-REQ-F-098, CADFM-REQ-F-099, CADFM-REQ-F-100, CADFM-REQ-F-102, CADFM-REQ-F-104_
  - _Rules: CADFM-BR-076, CADFM-BR-100, CADFM-BR-101, CADFM-BR-102, CADFM-BR-104, CADFM-BR-106_
  - _After: CADFM-C13-T1_
- [ ] CADFM-C13-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CADFM-REQ-F-105, CADFM-REQ-F-106, CADFM-REQ-F-101, CADFM-REQ-F-107, CADFM-REQ-F-108, CADFM-REQ-F-109, CADFM-REQ-F-110, CADFM-REQ-F-111, CADFM-REQ-F-112_
  - _Rules: CADFM-BR-103, CADFM-BR-107, CADFM-BR-108, CADFM-BR-109, CADFM-BR-110, CADFM-BR-111, CADFM-BR-112, CADFM-BR-113, CADFM-BR-114_
  - _After: CADFM-C13-T1_
- [ ] CADFM-C13-T4 [api] Build the services behind the screens
  - CADFM-BR-105: Pending authorizations are stored in two levels, a summary per account and the individual authorizations under it. Retrieval is a keyed lookup: first the account's summary by account id, then, only when the summary exists, the authorization under that account by its authorization key. Expose it as one 'get authorization (account id, authorization key)' query that returns not-found when either level is missing and a coded error for any other failure.
  - _Requirements: CADFM-REQ-F-103_
  - _Rules: CADFM-BR-105_
  - _After: CADFM-C13-T1, CADFM-C13-T2, CADFM-C13-T3_
- [ ] CADFM-C13-T5 [ui-modernization] Build the screen Pending authorizations (S-AUTH-LIST)
  - To the prototype: ui-reference/index.html#/S-AUTH-LIST.
  - link "View details": Only a row that holds an authorization can be opened; the legacy 'Invalid selection. Valid value is S' cannot occur because there is no selection code to type.
  - _Requirements: CADFM-REQ-F-098, CADFM-REQ-F-099, CADFM-REQ-F-100, CADFM-REQ-F-113_
  - _Rules: CADFM-BR-076, CADFM-BR-100, CADFM-BR-101, CADFM-BR-102, CADFM-BR-115_
  - _After: CADFM-C13-T2, CADFM-C13-T3, CADFM-C13-T4_
- [ ] CADFM-C13-T6 [ui-modernization] Build the screen Authorization details (S-AUTH-DETAIL)
  - To the prototype: ui-reference/index.html#/S-AUTH-DETAIL.
  - message "Status message": Unsupported key (anything other than Refresh, Back, Mark/Remove fraud or Next authorization): the selected authorization is reloaded, the invalid-key message is shown and the screen redisplayed. No account or no authorization selected: details stay blank and nothing is read. Read errors: ' System error while reading Auth Summary: Code:<code>', ' System error while reading Auth Details: Code:<code>', ' System error while reading next Auth: Code:<code>'.
  - button "Refresh"
  - display "Fraud status"
  - display "Card number"
  - display "Date"
  - display "Time"
  - display "Amount"
  - display "Response"
  - display "Reason"
  - display "Processing code"
  - display "Authorization type"
  - display "Transaction ID"
  - display "Match status"
  - display "POS entry mode"
  - display "Source"
  - display "Merchant category code"
  - display "Card expiry"
  - display "Merchant name"
  - display "Merchant ID"
  - display "Location"
  - _Requirements: CADFM-REQ-F-101, CADFM-REQ-F-102, CADFM-REQ-F-103, CADFM-REQ-F-104, CADFM-REQ-F-105, CADFM-REQ-F-106, CADFM-REQ-F-107, CADFM-REQ-F-108, CADFM-REQ-F-109, CADFM-REQ-F-110, CADFM-REQ-F-111, CADFM-REQ-F-112, CADFM-REQ-F-113_
  - _Rules: CADFM-BR-103, CADFM-BR-104, CADFM-BR-105, CADFM-BR-106, CADFM-BR-107, CADFM-BR-108, CADFM-BR-109, CADFM-BR-110, CADFM-BR-111, CADFM-BR-112, CADFM-BR-113, CADFM-BR-114, CADFM-BR-115_
  - _After: CADFM-C13-T2, CADFM-C13-T3, CADFM-C13-T4_
- [ ] CADFM-C13-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 23 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C13.json: 21 cases, 9 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CADFM-REQ-F-098, CADFM-REQ-F-099, CADFM-REQ-F-100, CADFM-REQ-F-101, CADFM-REQ-F-102, CADFM-REQ-F-103, CADFM-REQ-F-104, CADFM-REQ-F-105, CADFM-REQ-F-106, CADFM-REQ-F-107, CADFM-REQ-F-108, CADFM-REQ-F-109, CADFM-REQ-F-110, CADFM-REQ-F-111, CADFM-REQ-F-112, CADFM-REQ-F-113_
  - _Criteria: CADFM-C13-AC-01, CADFM-C13-AC-02, CADFM-C13-AC-03, CADFM-C13-AC-04, CADFM-C13-AC-05, CADFM-C13-AC-06, CADFM-C13-AC-07, CADFM-C13-AC-08, CADFM-C13-AC-09, CADFM-C13-AC-10, CADFM-C13-AC-11, CADFM-C13-AC-12, CADFM-C13-AC-13, CADFM-C13-AC-14, CADFM-C13-AC-15, CADFM-C13-AC-16, CADFM-C13-AC-17, CADFM-C13-AC-18, CADFM-C13-AC-19, CADFM-C13-AC-20, CADFM-C13-AC-21, CADFM-C13-AC-22, CADFM-C13-AC-23_
  - _Golden cases: CADFM-C13-GD-01, CADFM-C13-GD-02, CADFM-C13-GD-03, CADFM-C13-GD-04, CADFM-C13-GD-05, CADFM-C13-GD-06, CADFM-C13-GD-07, CADFM-C13-GD-08, CADFM-C13-GD-09, CADFM-C13-GD-10, CADFM-C13-GD-11, CADFM-C13-GD-12, CADFM-C13-GD-13, CADFM-C13-GD-14, CADFM-C13-GD-15, CADFM-C13-GD-16, CADFM-C13-GD-17, CADFM-C13-GD-18, CADFM-C13-GD-19, CADFM-C13-GD-20, CADFM-C13-GD-21_
  - _After: CADFM-C13-T1, CADFM-C13-T2, CADFM-C13-T3, CADFM-C13-T4, CADFM-C13-T5, CADFM-C13-T6_
- [ ] CADFM-C13-T8 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CADFM-REQ-F-098, CADFM-REQ-F-099, CADFM-REQ-F-100, CADFM-REQ-F-101, CADFM-REQ-F-102, CADFM-REQ-F-103, CADFM-REQ-F-104, CADFM-REQ-F-105, CADFM-REQ-F-106, CADFM-REQ-F-107, CADFM-REQ-F-108, CADFM-REQ-F-109, CADFM-REQ-F-110, CADFM-REQ-F-111, CADFM-REQ-F-112, CADFM-REQ-F-113_
  - _After: CADFM-C13-T1, CADFM-C13-T2, CADFM-C13-T3, CADFM-C13-T4, CADFM-C13-T5, CADFM-C13-T6_

## BMDEI-C01 Export the full card portfolio to one migration file (draft)

**Order of replacement:** 108 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data, security; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] BMDEI-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
  - _Requirements: BMDEI-REQ-F-001, BMDEI-REQ-F-002, BMDEI-REQ-F-003, BMDEI-REQ-F-004, BMDEI-REQ-F-005, BMDEI-REQ-F-006, BMDEI-REQ-F-007, BMDEI-REQ-F-008, BMDEI-REQ-F-009, BMDEI-REQ-F-010, BMDEI-REQ-F-011, BMDEI-REQ-F-012, BMDEI-REQ-F-013, BMDEI-REQ-N-001, BMDEI-REQ-F-014_
- [ ] BMDEI-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: BMDEI-REQ-F-005, BMDEI-REQ-F-008, BMDEI-REQ-N-001_
  - _Rules: BMDEI-BR-005, BMDEI-BR-008, BMDEI-BR-014_
  - _After: BMDEI-C01-T1_
- [ ] BMDEI-C01-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: BMDEI-REQ-F-014_
  - _Rules: BMDEI-BR-015_
  - _After: BMDEI-C01-T1_
- [ ] BMDEI-C01-T4 [api] Build the scheduled job
  - BMDEI-BR-001: Read the clock once at job start, format it as 'YYYY-MM-DD HH:MM:SS.00' and pass that value to every record writer. Do not read the clock again for each record.
  - BMDEI-BR-002: Each run writes to a new, empty migration target, either by replacing any earlier file or by writing a new versioned object. Nothing from an earlier run may be appended to or mixed into it.
  - BMDEI-BR-003: A scheduled batch job with read-only access to the customer, account, cross-reference, transaction and card stores. It must not lock out online users while it runs, and it writes its run messages to the job log.
  - BMDEI-BR-004: The job runs in fixed steps (prepare, then customers, accounts, cross-references, transactions, cards) into one output, so record types appear in that order in the file.
  - BMDEI-BR-006: One run-wide counter, starting at 1, held by the job and shared by all record-type writers. It is never reset between record types.
  - BMDEI-BR-007: Each output record carries a common header: the run timestamp taken at start and the next value of the shared sequence counter.
  - BMDEI-BR-009: Read every customer in full and map it to a type 'C' migration record with the listed fields, one output record per customer.
  - BMDEI-BR-010: Read every account in full and map it to a type 'A' migration record with the listed fields, one output record per account.
  - BMDEI-BR-011: Read every card cross-reference in full and map it to a type 'X' migration record (card number, customer id, account id).
  - BMDEI-BR-012: Read every transaction in full and map it to a type 'T' migration record with the listed fields, one output record per transaction.
  - BMDEI-BR-013: Read every card in full and map it to a type 'D' migration record with the common header (run timestamp, sequence, branch '0001', region 'NORTH') and the card fields.
  - _Requirements: BMDEI-REQ-F-001, BMDEI-REQ-F-002, BMDEI-REQ-F-003, BMDEI-REQ-F-004, BMDEI-REQ-F-006, BMDEI-REQ-F-007, BMDEI-REQ-F-009, BMDEI-REQ-F-010, BMDEI-REQ-F-011, BMDEI-REQ-F-012, BMDEI-REQ-F-013_
  - _Rules: BMDEI-BR-001, BMDEI-BR-002, BMDEI-BR-003, BMDEI-BR-004, BMDEI-BR-006, BMDEI-BR-007, BMDEI-BR-009, BMDEI-BR-010, BMDEI-BR-011, BMDEI-BR-012, BMDEI-BR-013_
  - _After: BMDEI-C01-T1, BMDEI-C01-T2, BMDEI-C01-T3_
- [ ] BMDEI-C01-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 19 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/BMDEI-C01.json: 7 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: BMDEI-REQ-F-001, BMDEI-REQ-F-002, BMDEI-REQ-F-003, BMDEI-REQ-F-004, BMDEI-REQ-F-005, BMDEI-REQ-F-006, BMDEI-REQ-F-007, BMDEI-REQ-F-008, BMDEI-REQ-F-009, BMDEI-REQ-F-010, BMDEI-REQ-F-011, BMDEI-REQ-F-012, BMDEI-REQ-F-013, BMDEI-REQ-N-001, BMDEI-REQ-F-014_
  - _Criteria: BMDEI-C01-AC-01, BMDEI-C01-AC-02, BMDEI-C01-AC-03, BMDEI-C01-AC-04, BMDEI-C01-AC-05, BMDEI-C01-AC-06, BMDEI-C01-AC-07, BMDEI-C01-AC-08, BMDEI-C01-AC-09, BMDEI-C01-AC-10, BMDEI-C01-AC-11, BMDEI-C01-AC-12, BMDEI-C01-AC-13, BMDEI-C01-AC-14, BMDEI-C01-AC-15, BMDEI-C01-AC-16, BMDEI-C01-AC-17, BMDEI-C01-AC-18, BMDEI-C01-AC-19_
  - _Golden cases: BMDEI-C01-GD-01, BMDEI-C01-GD-02, BMDEI-C01-GD-03, BMDEI-C01-GD-04, BMDEI-C01-GD-05, BMDEI-C01-GD-06, BMDEI-C01-GD-07_
  - _After: BMDEI-C01-T1, BMDEI-C01-T2, BMDEI-C01-T3, BMDEI-C01-T4_
- [ ] BMDEI-C01-T6 [compliance] Review the handling of card data, money, personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: BMDEI-REQ-F-001, BMDEI-REQ-F-002, BMDEI-REQ-F-003, BMDEI-REQ-F-004, BMDEI-REQ-F-005, BMDEI-REQ-F-006, BMDEI-REQ-F-007, BMDEI-REQ-F-008, BMDEI-REQ-F-009, BMDEI-REQ-F-010, BMDEI-REQ-F-011, BMDEI-REQ-F-012, BMDEI-REQ-F-013, BMDEI-REQ-N-001, BMDEI-REQ-F-014_
  - _After: BMDEI-C01-T1, BMDEI-C01-T2, BMDEI-C01-T3, BMDEI-C01-T4_

## BMDEI-C03 Import the migration file into normalized target files (draft)

**Order of replacement:** 109 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] BMDEI-C03-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
  - _Requirements: BMDEI-REQ-F-018, BMDEI-REQ-F-019, BMDEI-REQ-F-020, BMDEI-REQ-F-021, BMDEI-REQ-F-022, BMDEI-REQ-F-023, BMDEI-REQ-F-024, BMDEI-REQ-F-025, BMDEI-REQ-F-026, BMDEI-REQ-F-027, BMDEI-REQ-N-002, BMDEI-REQ-F-028, BMDEI-REQ-F-029, BMDEI-REQ-F-030, BMDEI-REQ-F-031_
- [ ] BMDEI-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: BMDEI-BR-036.
  - _Requirements: BMDEI-REQ-N-002, BMDEI-REQ-F-028, BMDEI-REQ-F-022, BMDEI-REQ-F-023, BMDEI-REQ-F-029, BMDEI-REQ-F-030, BMDEI-REQ-F-031_
  - _Rules: BMDEI-BR-024, BMDEI-BR-025, BMDEI-BR-026, BMDEI-BR-028, BMDEI-BR-032, BMDEI-BR-033, BMDEI-BR-034, BMDEI-BR-035, BMDEI-BR-036_
  - _After: BMDEI-C03-T1_
- [ ] BMDEI-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: BMDEI-REQ-F-020, BMDEI-REQ-F-021_
  - _Rules: BMDEI-BR-022, BMDEI-BR-023_
  - _After: BMDEI-C03-T1_
- [ ] BMDEI-C03-T4 [api] Build the scheduled job
  - BMDEI-BR-019: Before loading, create new, empty target stores for customers, accounts, card cross-references and transactions, dedicated to this import run (for example, staging tables or files per run).
  - BMDEI-BR-020: Also create a new import error log for the run, holding one entry per rejected record.
  - BMDEI-BR-021: A scheduled batch job that takes the migration file produced by the export job as read-only input and writes to the target stores and error log.
  - BMDEI-BR-024: Read the migration file sequentially in sequence-number order until end of data, adding 1 to a run-level 'total read' counter for each record before dispatching it.
  - BMDEI-BR-026: Dispatch on the record-type code: 'C', 'A', 'X', 'T', 'D' go to their mappers and any other code goes to the unknown-record handler.
  - BMDEI-BR-027: Map a type 'C' record field by field onto a newly initialised customer and insert it into the customer target store.
  - BMDEI-BR-028: Map a type 'A' record field by field onto a newly initialised account, insert it into the account target store and add 1 to Accounts Imported once the insert succeeds.
  - BMDEI-BR-029: Type 'A' records are written to the account target store, using the field mapping of the account mapper.
  - BMDEI-BR-030: Map a type 'X' record onto a newly initialised cross-reference (card number, customer id, account id) and insert it into the cross-reference target store.
  - BMDEI-BR-031: Map a type 'T' record field by field onto a newly initialised transaction and insert it into the transaction target store.
  - _Requirements: BMDEI-REQ-F-018, BMDEI-REQ-F-019, BMDEI-REQ-F-024, BMDEI-REQ-F-025, BMDEI-REQ-F-026, BMDEI-REQ-F-027_
  - _Rules: BMDEI-BR-019, BMDEI-BR-020, BMDEI-BR-021, BMDEI-BR-027, BMDEI-BR-028, BMDEI-BR-029, BMDEI-BR-030, BMDEI-BR-031_
  - _After: BMDEI-C03-T1, BMDEI-C03-T2, BMDEI-C03-T3_
- [ ] BMDEI-C03-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 21 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/BMDEI-C03.json: 15 cases, 10 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: BMDEI-REQ-F-018, BMDEI-REQ-F-019, BMDEI-REQ-F-020, BMDEI-REQ-F-021, BMDEI-REQ-F-022, BMDEI-REQ-F-023, BMDEI-REQ-F-024, BMDEI-REQ-F-025, BMDEI-REQ-F-026, BMDEI-REQ-F-027, BMDEI-REQ-N-002, BMDEI-REQ-F-028, BMDEI-REQ-F-029, BMDEI-REQ-F-030, BMDEI-REQ-F-031_
  - _Criteria: BMDEI-C03-AC-01, BMDEI-C03-AC-02, BMDEI-C03-AC-03, BMDEI-C03-AC-04, BMDEI-C03-AC-05, BMDEI-C03-AC-06, BMDEI-C03-AC-07, BMDEI-C03-AC-08, BMDEI-C03-AC-09, BMDEI-C03-AC-10, BMDEI-C03-AC-11, BMDEI-C03-AC-12, BMDEI-C03-AC-13, BMDEI-C03-AC-14, BMDEI-C03-AC-15, BMDEI-C03-AC-16, BMDEI-C03-AC-17, BMDEI-C03-AC-18, BMDEI-C03-AC-19, BMDEI-C03-AC-20, BMDEI-C03-AC-21_
  - _Golden cases: BMDEI-C03-GD-01, BMDEI-C03-GD-02, BMDEI-C03-GD-03, BMDEI-C03-GD-04, BMDEI-C03-GD-05, BMDEI-C03-GD-06, BMDEI-C03-GD-07, BMDEI-C03-GD-08, BMDEI-C03-GD-09, BMDEI-C03-GD-10, BMDEI-C03-GD-11, BMDEI-C03-GD-12, BMDEI-C03-GD-13, BMDEI-C03-GD-14, BMDEI-C03-GD-15_
  - _After: BMDEI-C03-T1, BMDEI-C03-T2, BMDEI-C03-T3, BMDEI-C03-T4_
- [ ] BMDEI-C03-T6 [compliance] Review the handling of card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: BMDEI-REQ-F-018, BMDEI-REQ-F-019, BMDEI-REQ-F-020, BMDEI-REQ-F-021, BMDEI-REQ-F-022, BMDEI-REQ-F-023, BMDEI-REQ-F-024, BMDEI-REQ-F-025, BMDEI-REQ-F-026, BMDEI-REQ-F-027, BMDEI-REQ-N-002, BMDEI-REQ-F-028, BMDEI-REQ-F-029, BMDEI-REQ-F-030, BMDEI-REQ-F-031_
  - _After: BMDEI-C03-T1, BMDEI-C03-T2, BMDEI-C03-T3, BMDEI-C03-T4_

## BMDEI-C04 Log unknown record types during import (draft)

**Order of replacement:** 110 of 144, money, security and audit. Money, security or audit, so last: it touches audit; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] BMDEI-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
  - _Requirements: BMDEI-REQ-F-032, BMDEI-REQ-F-033, BMDEI-REQ-F-034_
- [ ] BMDEI-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: BMDEI-REQ-F-033_
  - _Rules: BMDEI-BR-025_
  - _After: BMDEI-C04-T1_
- [ ] BMDEI-C04-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: BMDEI-REQ-F-032, BMDEI-REQ-F-034_
  - _Rules: BMDEI-BR-026, BMDEI-BR-037, BMDEI-BR-038_
  - _After: BMDEI-C04-T1_
- [ ] BMDEI-C04-T4 [api] Build the scheduled job
  - BMDEI-BR-026: The import's type dispatch sends any code other than 'C', 'A', 'X', 'T' or 'D' to the unknown-record handler, which writes the error log entry and updates the unknown and error counters.
  - _Requirements: BMDEI-REQ-F-032, BMDEI-REQ-F-033, BMDEI-REQ-F-034_
  - _Rules: BMDEI-BR-025, BMDEI-BR-026, BMDEI-BR-037, BMDEI-BR-038_
  - _After: BMDEI-C04-T1, BMDEI-C04-T2, BMDEI-C04-T3_
- [ ] BMDEI-C04-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/BMDEI-C04.json: 5 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: BMDEI-REQ-F-032, BMDEI-REQ-F-033, BMDEI-REQ-F-034_
  - _Criteria: BMDEI-C04-AC-01, BMDEI-C04-AC-02, BMDEI-C04-AC-03, BMDEI-C04-AC-04, BMDEI-C04-AC-05, BMDEI-C04-AC-06, BMDEI-C04-AC-07, BMDEI-C04-AC-08_
  - _Golden cases: BMDEI-C04-GD-01, BMDEI-C04-GD-02, BMDEI-C04-GD-03, BMDEI-C04-GD-04, BMDEI-C04-GD-05_
  - _After: BMDEI-C04-T1, BMDEI-C04-T2, BMDEI-C04-T3, BMDEI-C04-T4_
- [ ] BMDEI-C04-T6 [compliance] Review the handling of audit
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: BMDEI-REQ-F-032, BMDEI-REQ-F-033, BMDEI-REQ-F-034_
  - _After: BMDEI-C04-T1, BMDEI-C04-T2, BMDEI-C04-T3, BMDEI-C04-T4_

## TIRC-C01 Produce the daily transaction report (draft)

**Order of replacement:** 111 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, reporting only; high risk. Follows Calculate and post monthly interest: they share CVACT03Y, CVTRA05Y.

- [ ] TIRC-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA03Y, CVTRA04Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: CVTRA07Y.
  - _Requirements: TIRC-REQ-F-001, TIRC-REQ-F-002, TIRC-REQ-F-003, TIRC-REQ-F-004, TIRC-REQ-F-005, TIRC-REQ-F-006, TIRC-REQ-F-007, TIRC-REQ-F-008, TIRC-REQ-F-009, TIRC-REQ-F-010, TIRC-REQ-F-011, TIRC-REQ-F-012, TIRC-REQ-F-013, TIRC-REQ-F-014_
- [ ] TIRC-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TIRC-REQ-F-003, TIRC-REQ-F-007, TIRC-REQ-F-008, TIRC-REQ-F-011, TIRC-REQ-F-012_
  - _Rules: TIRC-BR-003, TIRC-BR-006, TIRC-BR-007, TIRC-BR-010, TIRC-BR-011_
  - _After: TIRC-C01-T1_
- [ ] TIRC-C01-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TIRC-REQ-F-002, TIRC-REQ-F-004, TIRC-REQ-F-005, TIRC-REQ-F-013, TIRC-REQ-F-014, TIRC-REQ-F-006, TIRC-REQ-F-009, TIRC-REQ-F-010_
  - _Rules: TIRC-BR-002, TIRC-BR-004, TIRC-BR-005, TIRC-BR-008, TIRC-BR-009, TIRC-BR-012, TIRC-BR-013_
  - _After: TIRC-C01-T1_
- [ ] TIRC-C01-T4 [api] Build the scheduled job
  - TIRC-BR-001: Run as a scheduled batch job that takes the reporting date range as a parameter, streams the transactions in order, resolves account, type and category by keyed lookups against the reference data, and writes the report as an output document.
  - _Requirements: TIRC-REQ-F-001_
  - _Rules: TIRC-BR-001_
  - _After: TIRC-C01-T1, TIRC-C01-T2, TIRC-C01-T3_
- [ ] TIRC-C01-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 18 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C01.json: 17 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-001, TIRC-REQ-F-002, TIRC-REQ-F-003, TIRC-REQ-F-004, TIRC-REQ-F-005, TIRC-REQ-F-006, TIRC-REQ-F-007, TIRC-REQ-F-008, TIRC-REQ-F-009, TIRC-REQ-F-010, TIRC-REQ-F-011, TIRC-REQ-F-012, TIRC-REQ-F-013, TIRC-REQ-F-014_
  - _Criteria: TIRC-C01-AC-01, TIRC-C01-AC-02, TIRC-C01-AC-03, TIRC-C01-AC-04, TIRC-C01-AC-05, TIRC-C01-AC-06, TIRC-C01-AC-07, TIRC-C01-AC-08, TIRC-C01-AC-09, TIRC-C01-AC-10, TIRC-C01-AC-11, TIRC-C01-AC-12, TIRC-C01-AC-13, TIRC-C01-AC-14, TIRC-C01-AC-15, TIRC-C01-AC-16, TIRC-C01-AC-17, TIRC-C01-AC-18_
  - _Golden cases: TIRC-C01-GD-01, TIRC-C01-GD-02, TIRC-C01-GD-03, TIRC-C01-GD-04, TIRC-C01-GD-05, TIRC-C01-GD-06, TIRC-C01-GD-07, TIRC-C01-GD-08, TIRC-C01-GD-09, TIRC-C01-GD-10, TIRC-C01-GD-11, TIRC-C01-GD-12, TIRC-C01-GD-13, TIRC-C01-GD-14, TIRC-C01-GD-15, TIRC-C01-GD-16, TIRC-C01-GD-17_
  - _After: TIRC-C01-T1, TIRC-C01-T2, TIRC-C01-T3, TIRC-C01-T4_
- [ ] TIRC-C01-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: TIRC-REQ-F-001, TIRC-REQ-F-002, TIRC-REQ-F-003, TIRC-REQ-F-004, TIRC-REQ-F-005, TIRC-REQ-F-006, TIRC-REQ-F-007, TIRC-REQ-F-008, TIRC-REQ-F-009, TIRC-REQ-F-010, TIRC-REQ-F-011, TIRC-REQ-F-012, TIRC-REQ-F-013, TIRC-REQ-F-014_
  - _After: TIRC-C01-T1, TIRC-C01-T2, TIRC-C01-T3, TIRC-C01-T4_

## TIRC-C03 Request a transaction report for a period (draft)

**Order of replacement:** 112 of 144, money, security and audit. Money, security or audit, so last: it touches reporting only, security; high risk. Follows Calculate and post monthly interest: they share CVTRA05Y.

- [ ] TIRC-C03-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVTRA05Y.
  - _Requirements: TIRC-REQ-F-019, TIRC-REQ-F-020, TIRC-REQ-F-021, TIRC-REQ-F-022, TIRC-REQ-F-023, TIRC-REQ-F-024, TIRC-REQ-F-025, TIRC-REQ-F-026, TIRC-REQ-F-027, TIRC-REQ-F-028, TIRC-REQ-F-029, TIRC-REQ-F-030, TIRC-REQ-F-031, TIRC-REQ-F-032, TIRC-REQ-F-033, TIRC-REQ-F-034, TIRC-REQ-F-035_
- [ ] TIRC-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TIRC-REQ-F-019, TIRC-REQ-F-024, TIRC-REQ-F-025, TIRC-REQ-F-026, TIRC-REQ-F-027, TIRC-REQ-F-029, TIRC-REQ-F-031, TIRC-REQ-F-032, TIRC-REQ-F-033, TIRC-REQ-F-034, TIRC-REQ-F-035_
  - _Rules: TIRC-BR-017, TIRC-BR-021, TIRC-BR-022, TIRC-BR-023, TIRC-BR-024, TIRC-BR-027, TIRC-BR-029, TIRC-BR-030, TIRC-BR-031, TIRC-BR-032, TIRC-BR-033_
  - _After: TIRC-C03-T1_
- [ ] TIRC-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TIRC-REQ-F-020_
  - _Rules: TIRC-BR-018_
  - _After: TIRC-C03-T1_
- [ ] TIRC-C03-T4 [api] Build the services behind the screens
  - TIRC-BR-025: Pass the computed Monthly start and end dates (YYYY-MM-DD) as parameters of the report request that goes to confirmation and is then queued as the report job.
  - TIRC-BR-026: Pass the computed Yearly start and end dates (YYYY-MM-DD) as parameters of the report request that goes to confirmation and is then queued as the report job.
  - TIRC-BR-028: Normalise the custom date parts to numbers before validation, and show them back as two-digit month and day and four-digit year. Typed date inputs that parse to integers do this.
  - _Requirements: TIRC-REQ-F-028, TIRC-REQ-F-030_
  - _Rules: TIRC-BR-025, TIRC-BR-026, TIRC-BR-028_
  - _After: TIRC-C03-T1, TIRC-C03-T2, TIRC-C03-T3_
- [ ] TIRC-C03-T5 [ui-modernization] Build the screen Transaction reports (S-REPORT-REQUEST)
  - To the prototype: ui-reference/index.html#/S-REPORT-REQUEST.
  - radio "Report period": One must be chosen: 'Select a report type to print report...'
  - date "Start date": Required for Custom: each missing part is reported ('Start Date - Month can NOT be empty...', likewise Day and Year). Month 1-12, day 1-31, numeric year: 'Start Date - Not a valid Month...', likewise Day and Year. Real calendar date: 'Start Date - Not a valid date...'
  - date "End date": Required for Custom: each missing part is reported ('End Date - Month can NOT be empty...', likewise Day and Year). Month 1-12, day 1-31, numeric year: 'End Date - Not a valid Month...', likewise Day and Year. Real calendar date: 'End Date - Not a valid date...'
  - button "Submit report"
  - message "Result"
  - button "Submit"
  - _Requirements: TIRC-REQ-F-020, TIRC-REQ-F-021, TIRC-REQ-F-023, TIRC-REQ-F-024, TIRC-REQ-F-025, TIRC-REQ-F-029, TIRC-REQ-F-030, TIRC-REQ-F-031, TIRC-REQ-F-033, TIRC-REQ-F-035, TIRC-REQ-F-022_
  - _Rules: TIRC-BR-018, TIRC-BR-019, TIRC-BR-020, TIRC-BR-021, TIRC-BR-022, TIRC-BR-027, TIRC-BR-028, TIRC-BR-029, TIRC-BR-031, TIRC-BR-033_
  - _After: TIRC-C03-T2, TIRC-C03-T3, TIRC-C03-T4_
- [ ] TIRC-C03-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - display "Signed in as"
  - _Requirements: TIRC-REQ-F-019_
  - _Rules: TIRC-BR-017_
  - _After: TIRC-C03-T2, TIRC-C03-T3, TIRC-C03-T4_
- [ ] TIRC-C03-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 20 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C03.json: 27 cases, 11 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-019, TIRC-REQ-F-020, TIRC-REQ-F-021, TIRC-REQ-F-022, TIRC-REQ-F-023, TIRC-REQ-F-024, TIRC-REQ-F-025, TIRC-REQ-F-026, TIRC-REQ-F-027, TIRC-REQ-F-028, TIRC-REQ-F-029, TIRC-REQ-F-030, TIRC-REQ-F-031, TIRC-REQ-F-032, TIRC-REQ-F-033, TIRC-REQ-F-034, TIRC-REQ-F-035_
  - _Criteria: TIRC-C03-AC-01, TIRC-C03-AC-02, TIRC-C03-AC-03, TIRC-C03-AC-04, TIRC-C03-AC-05, TIRC-C03-AC-06, TIRC-C03-AC-07, TIRC-C03-AC-08, TIRC-C03-AC-09, TIRC-C03-AC-10, TIRC-C03-AC-11, TIRC-C03-AC-12, TIRC-C03-AC-13, TIRC-C03-AC-14, TIRC-C03-AC-15, TIRC-C03-AC-16, TIRC-C03-AC-17, TIRC-C03-AC-18, TIRC-C03-AC-19, TIRC-C03-AC-20_
  - _Golden cases: TIRC-C03-GD-01, TIRC-C03-GD-02, TIRC-C03-GD-03, TIRC-C03-GD-04, TIRC-C03-GD-05, TIRC-C03-GD-06, TIRC-C03-GD-07, TIRC-C03-GD-08, TIRC-C03-GD-09, TIRC-C03-GD-10, TIRC-C03-GD-11, TIRC-C03-GD-12, TIRC-C03-GD-13, TIRC-C03-GD-14, TIRC-C03-GD-15, TIRC-C03-GD-16, TIRC-C03-GD-17, TIRC-C03-GD-18, TIRC-C03-GD-19, TIRC-C03-GD-20, TIRC-C03-GD-21, TIRC-C03-GD-22, TIRC-C03-GD-23, TIRC-C03-GD-24, TIRC-C03-GD-25, TIRC-C03-GD-26, TIRC-C03-GD-27_
  - _After: TIRC-C03-T1, TIRC-C03-T2, TIRC-C03-T3, TIRC-C03-T4, TIRC-C03-T5, TIRC-C03-T6_
- [ ] TIRC-C03-T8 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: TIRC-REQ-F-019, TIRC-REQ-F-020, TIRC-REQ-F-021, TIRC-REQ-F-022, TIRC-REQ-F-023, TIRC-REQ-F-024, TIRC-REQ-F-025, TIRC-REQ-F-026, TIRC-REQ-F-027, TIRC-REQ-F-028, TIRC-REQ-F-029, TIRC-REQ-F-030, TIRC-REQ-F-031, TIRC-REQ-F-032, TIRC-REQ-F-033, TIRC-REQ-F-034, TIRC-REQ-F-035_
  - _After: TIRC-C03-T1, TIRC-C03-T2, TIRC-C03-T3, TIRC-C03-T4, TIRC-C03-T5, TIRC-C03-T6_

## TIRC-C05 Browse the transaction list (draft)

**Order of replacement:** 113 of 144, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk. Follows Calculate and post monthly interest: they share CVTRA05Y.

- [ ] TIRC-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: TIRC-REQ-F-044, TIRC-REQ-F-045, TIRC-REQ-F-046, TIRC-REQ-F-047, TIRC-REQ-F-048, TIRC-REQ-F-049, TIRC-REQ-F-050, TIRC-REQ-F-051, TIRC-REQ-F-052, TIRC-REQ-F-053, TIRC-REQ-F-054, TIRC-REQ-F-055, TIRC-REQ-F-056, TIRC-REQ-F-057, TIRC-REQ-F-058, TIRC-REQ-F-059, TIRC-REQ-F-060, TIRC-REQ-F-061, TIRC-REQ-F-062_
- [ ] TIRC-C05-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TIRC-REQ-F-044, TIRC-REQ-F-045, TIRC-REQ-F-046, TIRC-REQ-F-048, TIRC-REQ-F-049, TIRC-REQ-F-054, TIRC-REQ-F-055, TIRC-REQ-F-059_
  - _Rules: TIRC-BR-042, TIRC-BR-043, TIRC-BR-044, TIRC-BR-046, TIRC-BR-047, TIRC-BR-052, TIRC-BR-053, TIRC-BR-054, TIRC-BR-057_
  - _After: TIRC-C05-T1_
- [ ] TIRC-C05-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TIRC-REQ-F-061, TIRC-REQ-F-062, TIRC-REQ-F-047, TIRC-REQ-F-051, TIRC-REQ-F-056_
  - _Rules: TIRC-BR-045, TIRC-BR-048, TIRC-BR-049, TIRC-BR-054, TIRC-BR-059, TIRC-BR-060_
  - _After: TIRC-C05-T1_
- [ ] TIRC-C05-T4 [api] Build the services behind the screens
  - TIRC-BR-050: Keep the first and last transaction IDs of the current page in the paging state (keyset or cursor pagination), so the previous page is read backward from the first ID and the next page forward from the last ID.
  - _Requirements: TIRC-REQ-F-052_
  - _Rules: TIRC-BR-050_
  - _After: TIRC-C05-T1, TIRC-C05-T2, TIRC-C05-T3_
- [ ] TIRC-C05-T5 [ui-modernization] Build the screen Transactions (S-TRANSACTION-LIST)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-LIST.
  - search "Start at transaction ID": Digits only: 'Tran ID must be Numeric ...'. If no transaction is at or after it: 'You are at the top of the page...'
  - button "Go"
  - table "Transactions"
  - link "View"
  - button "Previous page / Next page"
  - message "Message"
  - _Requirements: TIRC-REQ-F-044, TIRC-REQ-F-045, TIRC-REQ-F-046, TIRC-REQ-F-047, TIRC-REQ-F-048, TIRC-REQ-F-049, TIRC-REQ-F-050, TIRC-REQ-F-051, TIRC-REQ-F-052, TIRC-REQ-F-053, TIRC-REQ-F-054, TIRC-REQ-F-055, TIRC-REQ-F-062, TIRC-REQ-F-057, TIRC-REQ-F-058, TIRC-REQ-F-060_
  - _Rules: TIRC-BR-042, TIRC-BR-043, TIRC-BR-044, TIRC-BR-045, TIRC-BR-046, TIRC-BR-047, TIRC-BR-048, TIRC-BR-049, TIRC-BR-050, TIRC-BR-051, TIRC-BR-052, TIRC-BR-053, TIRC-BR-054, TIRC-BR-055, TIRC-BR-056, TIRC-BR-058, TIRC-BR-060_
  - _After: TIRC-C05-T2, TIRC-C05-T3, TIRC-C05-T4_
- [ ] TIRC-C05-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 19 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C05.json: 20 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-044, TIRC-REQ-F-045, TIRC-REQ-F-046, TIRC-REQ-F-047, TIRC-REQ-F-048, TIRC-REQ-F-049, TIRC-REQ-F-050, TIRC-REQ-F-051, TIRC-REQ-F-052, TIRC-REQ-F-053, TIRC-REQ-F-054, TIRC-REQ-F-055, TIRC-REQ-F-056, TIRC-REQ-F-057, TIRC-REQ-F-058, TIRC-REQ-F-059, TIRC-REQ-F-060, TIRC-REQ-F-061, TIRC-REQ-F-062_
  - _Criteria: TIRC-C05-AC-01, TIRC-C05-AC-02, TIRC-C05-AC-03, TIRC-C05-AC-04, TIRC-C05-AC-05, TIRC-C05-AC-06, TIRC-C05-AC-07, TIRC-C05-AC-08, TIRC-C05-AC-09, TIRC-C05-AC-10, TIRC-C05-AC-11, TIRC-C05-AC-12, TIRC-C05-AC-13, TIRC-C05-AC-14, TIRC-C05-AC-15, TIRC-C05-AC-16, TIRC-C05-AC-17, TIRC-C05-AC-18, TIRC-C05-AC-19_
  - _Golden cases: TIRC-C05-GD-01, TIRC-C05-GD-02, TIRC-C05-GD-03, TIRC-C05-GD-04, TIRC-C05-GD-05, TIRC-C05-GD-06, TIRC-C05-GD-07, TIRC-C05-GD-08, TIRC-C05-GD-09, TIRC-C05-GD-10, TIRC-C05-GD-11, TIRC-C05-GD-12, TIRC-C05-GD-13, TIRC-C05-GD-14, TIRC-C05-GD-15, TIRC-C05-GD-16, TIRC-C05-GD-17, TIRC-C05-GD-18, TIRC-C05-GD-19, TIRC-C05-GD-20_
  - _After: TIRC-C05-T1, TIRC-C05-T2, TIRC-C05-T3, TIRC-C05-T4, TIRC-C05-T5_
- [ ] TIRC-C05-T7 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: TIRC-REQ-F-044, TIRC-REQ-F-045, TIRC-REQ-F-046, TIRC-REQ-F-047, TIRC-REQ-F-048, TIRC-REQ-F-049, TIRC-REQ-F-050, TIRC-REQ-F-051, TIRC-REQ-F-052, TIRC-REQ-F-053, TIRC-REQ-F-054, TIRC-REQ-F-055, TIRC-REQ-F-056, TIRC-REQ-F-057, TIRC-REQ-F-058, TIRC-REQ-F-059, TIRC-REQ-F-060, TIRC-REQ-F-061, TIRC-REQ-F-062_
  - _After: TIRC-C05-T1, TIRC-C05-T2, TIRC-C05-T3, TIRC-C05-T4, TIRC-C05-T5_

## TIRC-C06 Browse and select transactions from the transaction list (draft)

**Order of replacement:** 114 of 144, money, security and audit. Money, security or audit, so last: it touches card data, security; high risk. Follows Calculate and post monthly interest: they share CVTRA05Y.

- [ ] TIRC-C06-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: TIRC-REQ-F-063, TIRC-REQ-F-064, TIRC-REQ-F-065, TIRC-REQ-F-066, TIRC-REQ-F-067, TIRC-REQ-F-068, TIRC-REQ-F-069, TIRC-REQ-F-070, TIRC-REQ-F-071, TIRC-REQ-F-072, TIRC-REQ-F-073, TIRC-REQ-F-074, TIRC-REQ-N-001_
- [ ] TIRC-C06-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TIRC-REQ-F-063, TIRC-REQ-F-068, TIRC-REQ-F-072, TIRC-REQ-F-074_
  - _Rules: TIRC-BR-061, TIRC-BR-064, TIRC-BR-068, TIRC-BR-070_
  - _After: TIRC-C06-T1_
- [ ] TIRC-C06-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TIRC-REQ-F-064_
  - _Rules: TIRC-BR-062_
  - _After: TIRC-C06-T1_
- [ ] TIRC-C06-T4 [api] Build the services behind the screens
  - TIRC-BR-069: Hold the selected row and transaction ID only for the current request, and clear them from the screen state when no row is marked, so a stale selection never opens a transaction.
  - TIRC-BR-071: Keep the list's paging state (page number, first and last IDs, next-page flag) in the user's session or the client between requests, so the screen stays stateful across interactions.
  - _Requirements: TIRC-REQ-F-073, TIRC-REQ-N-001_
  - _Rules: TIRC-BR-069, TIRC-BR-071_
  - _After: TIRC-C06-T1, TIRC-C06-T2, TIRC-C06-T3_
- [ ] TIRC-C06-T5 [ui-modernization] Build the screen Transactions (S-TRANSACTION-LIST)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-LIST.
  - search "Start at transaction ID": Digits only: 'Tran ID must be Numeric ...'. If no transaction is at or after it: 'You are at the top of the page...'
  - button "Go"
  - link "View"
  - button "Previous page / Next page"
  - message "Message"
  - _Requirements: TIRC-REQ-F-064, TIRC-REQ-F-065, TIRC-REQ-F-071, TIRC-REQ-F-072, TIRC-REQ-F-066, TIRC-REQ-F-067, TIRC-REQ-F-069, TIRC-REQ-F-070_
  - _Rules: TIRC-BR-062, TIRC-BR-063, TIRC-BR-065, TIRC-BR-066, TIRC-BR-067, TIRC-BR-068_
  - _After: TIRC-C06-T2, TIRC-C06-T3, TIRC-C06-T4_
- [ ] TIRC-C06-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - display "Signed in as"
  - _Requirements: TIRC-REQ-F-063_
  - _Rules: TIRC-BR-061_
  - _After: TIRC-C06-T2, TIRC-C06-T3, TIRC-C06-T4_
- [ ] TIRC-C06-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C06.json: 17 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-063, TIRC-REQ-F-064, TIRC-REQ-F-065, TIRC-REQ-F-066, TIRC-REQ-F-067, TIRC-REQ-F-068, TIRC-REQ-F-069, TIRC-REQ-F-070, TIRC-REQ-F-071, TIRC-REQ-F-072, TIRC-REQ-F-073, TIRC-REQ-F-074, TIRC-REQ-N-001_
  - _Criteria: TIRC-C06-AC-01, TIRC-C06-AC-02, TIRC-C06-AC-03, TIRC-C06-AC-04, TIRC-C06-AC-05, TIRC-C06-AC-06, TIRC-C06-AC-07, TIRC-C06-AC-08, TIRC-C06-AC-09_
  - _Golden cases: TIRC-C06-GD-01, TIRC-C06-GD-02, TIRC-C06-GD-03, TIRC-C06-GD-04, TIRC-C06-GD-05, TIRC-C06-GD-06, TIRC-C06-GD-07, TIRC-C06-GD-08, TIRC-C06-GD-09, TIRC-C06-GD-10, TIRC-C06-GD-11, TIRC-C06-GD-12, TIRC-C06-GD-13, TIRC-C06-GD-14, TIRC-C06-GD-15, TIRC-C06-GD-16, TIRC-C06-GD-17_
  - _After: TIRC-C06-T1, TIRC-C06-T2, TIRC-C06-T3, TIRC-C06-T4, TIRC-C06-T5, TIRC-C06-T6_
- [ ] TIRC-C06-T8 [compliance] Review the handling of card data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: TIRC-REQ-F-063, TIRC-REQ-F-064, TIRC-REQ-F-065, TIRC-REQ-F-066, TIRC-REQ-F-067, TIRC-REQ-F-068, TIRC-REQ-F-069, TIRC-REQ-F-070, TIRC-REQ-F-071, TIRC-REQ-F-072, TIRC-REQ-F-073, TIRC-REQ-F-074, TIRC-REQ-N-001_
  - _After: TIRC-C06-T1, TIRC-C06-T2, TIRC-C06-T3, TIRC-C06-T4, TIRC-C06-T5, TIRC-C06-T6_

## TIRC-C07 View a transaction's details (draft)

**Order of replacement:** 115 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, security; high risk. Follows Calculate and post monthly interest: they share CVTRA05Y.

- [ ] TIRC-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: TIRC-REQ-F-075, TIRC-REQ-F-076, TIRC-REQ-F-077, TIRC-REQ-F-078, TIRC-REQ-F-079, TIRC-REQ-F-080, TIRC-REQ-F-081, TIRC-REQ-F-082, TIRC-REQ-F-083, TIRC-REQ-F-084, TIRC-REQ-F-085, TIRC-REQ-F-086, TIRC-REQ-F-087, TIRC-REQ-F-088, TIRC-REQ-N-002, TIRC-REQ-N-003_
- [ ] TIRC-C07-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TIRC-REQ-F-075, TIRC-REQ-F-077, TIRC-REQ-F-078, TIRC-REQ-F-079, TIRC-REQ-F-081_
  - _Rules: TIRC-BR-072, TIRC-BR-074, TIRC-BR-075, TIRC-BR-076, TIRC-BR-078_
  - _After: TIRC-C07-T1_
- [ ] TIRC-C07-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TIRC-REQ-F-082, TIRC-REQ-F-083, TIRC-REQ-F-084, TIRC-REQ-F-086_
  - _Rules: TIRC-BR-079, TIRC-BR-080, TIRC-BR-081, TIRC-BR-083_
  - _After: TIRC-C07-T1_
- [ ] TIRC-C07-T4 [api] Build the services behind the screens
  - TIRC-BR-077: Get the transaction by its primary key (transaction ID) with a single read-only lookup, and clear the previous result before showing the new one.
  - TIRC-BR-086: Read the transaction without any lock. The legacy update lock is never used to change the record, so a plain read-only query is enough.
  - TIRC-BR-087: Keep the user's session (signed-on user, calling screen, selected transaction) between requests, so each interaction returns to the same view.
  - _Requirements: TIRC-REQ-F-080, TIRC-REQ-N-002, TIRC-REQ-N-003_
  - _Rules: TIRC-BR-077, TIRC-BR-086, TIRC-BR-087_
  - _After: TIRC-C07-T1, TIRC-C07-T2, TIRC-C07-T3_
- [ ] TIRC-C07-T5 [ui-modernization] Build the screen Transaction (S-TRANSACTION-VIEW)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-VIEW.
  - search "Transaction ID": Required: 'Tran ID can NOT be empty...' Must exist: 'Transaction ID NOT found...'
  - button "Show transaction"
  - button "Clear"
  - link "Back to transactions"
  - message "Message"
  - display "Transaction ID"
  - display "Amount"
  - _Requirements: TIRC-REQ-F-076, TIRC-REQ-F-077, TIRC-REQ-F-078, TIRC-REQ-F-079, TIRC-REQ-F-080, TIRC-REQ-F-081, TIRC-REQ-F-082, TIRC-REQ-F-083, TIRC-REQ-F-084, TIRC-REQ-F-086, TIRC-REQ-F-087, TIRC-REQ-F-088, TIRC-REQ-N-002, TIRC-REQ-F-085_
  - _Rules: TIRC-BR-073, TIRC-BR-074, TIRC-BR-075, TIRC-BR-076, TIRC-BR-077, TIRC-BR-078, TIRC-BR-079, TIRC-BR-080, TIRC-BR-081, TIRC-BR-082, TIRC-BR-083, TIRC-BR-084, TIRC-BR-085, TIRC-BR-086_
  - _After: TIRC-C07-T2, TIRC-C07-T3, TIRC-C07-T4_
- [ ] TIRC-C07-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - display "Signed in as"
  - nav "Main navigation"
  - _Requirements: TIRC-REQ-F-075, TIRC-REQ-F-085_
  - _Rules: TIRC-BR-072, TIRC-BR-082_
  - _After: TIRC-C07-T2, TIRC-C07-T3, TIRC-C07-T4_
- [ ] TIRC-C07-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C07.json: 18 cases, 9 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-075, TIRC-REQ-F-076, TIRC-REQ-F-077, TIRC-REQ-F-078, TIRC-REQ-F-079, TIRC-REQ-F-080, TIRC-REQ-F-081, TIRC-REQ-F-082, TIRC-REQ-F-083, TIRC-REQ-F-084, TIRC-REQ-F-085, TIRC-REQ-F-086, TIRC-REQ-F-087, TIRC-REQ-F-088, TIRC-REQ-N-002, TIRC-REQ-N-003_
  - _Criteria: TIRC-C07-AC-01, TIRC-C07-AC-02, TIRC-C07-AC-03, TIRC-C07-AC-04, TIRC-C07-AC-05, TIRC-C07-AC-06, TIRC-C07-AC-07, TIRC-C07-AC-08, TIRC-C07-AC-09, TIRC-C07-AC-10, TIRC-C07-AC-11, TIRC-C07-AC-12, TIRC-C07-AC-13_
  - _Golden cases: TIRC-C07-GD-01, TIRC-C07-GD-02, TIRC-C07-GD-03, TIRC-C07-GD-04, TIRC-C07-GD-05, TIRC-C07-GD-06, TIRC-C07-GD-07, TIRC-C07-GD-08, TIRC-C07-GD-09, TIRC-C07-GD-10, TIRC-C07-GD-11, TIRC-C07-GD-12, TIRC-C07-GD-13, TIRC-C07-GD-14, TIRC-C07-GD-15, TIRC-C07-GD-16, TIRC-C07-GD-17, TIRC-C07-GD-18_
  - _After: TIRC-C07-T1, TIRC-C07-T2, TIRC-C07-T3, TIRC-C07-T4, TIRC-C07-T5, TIRC-C07-T6_
- [ ] TIRC-C07-T8 [compliance] Review the handling of card data, money, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: TIRC-REQ-F-075, TIRC-REQ-F-076, TIRC-REQ-F-077, TIRC-REQ-F-078, TIRC-REQ-F-079, TIRC-REQ-F-080, TIRC-REQ-F-081, TIRC-REQ-F-082, TIRC-REQ-F-083, TIRC-REQ-F-084, TIRC-REQ-F-085, TIRC-REQ-F-086, TIRC-REQ-F-087, TIRC-REQ-F-088, TIRC-REQ-N-002, TIRC-REQ-N-003_
  - _After: TIRC-C07-T1, TIRC-C07-T2, TIRC-C07-T3, TIRC-C07-T4, TIRC-C07-T5, TIRC-C07-T6_

## CCRM-C01 Find cards in the card list (draft)

**Order of replacement:** 116 of 144, money, security and audit. Money, security or audit, so last: it touches card data, security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] CCRM-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
  - _Requirements: CCRM-REQ-F-001, CCRM-REQ-F-002, CCRM-REQ-F-003, CCRM-REQ-F-004, CCRM-REQ-F-005, CCRM-REQ-F-006, CCRM-REQ-F-007, CCRM-REQ-F-008, CCRM-REQ-F-009, CCRM-REQ-F-010, CCRM-REQ-F-011, CCRM-REQ-F-012, CCRM-REQ-N-001, CCRM-REQ-F-013, CCRM-REQ-F-014, CCRM-REQ-F-015, CCRM-REQ-F-016, CCRM-REQ-F-017, CCRM-REQ-F-018, CCRM-REQ-F-019, CCRM-REQ-F-020, CCRM-REQ-F-021, CCRM-REQ-F-022_
- [ ] CCRM-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-001, CCRM-REQ-F-002, CCRM-REQ-F-003, CCRM-REQ-F-004, CCRM-REQ-F-005, CCRM-REQ-F-006, CCRM-REQ-F-007, CCRM-REQ-F-008, CCRM-REQ-F-011, CCRM-REQ-F-012, CCRM-REQ-N-001_
  - _Rules: CCRM-BR-001, CCRM-BR-002, CCRM-BR-003, CCRM-BR-004, CCRM-BR-005, CCRM-BR-006, CCRM-BR-007, CCRM-BR-008, CCRM-BR-011, CCRM-BR-012, CCRM-BR-013_
  - _After: CCRM-C01-T1_
- [ ] CCRM-C01-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-013, CCRM-REQ-F-014, CCRM-REQ-F-015, CCRM-REQ-F-020, CCRM-REQ-F-021, CCRM-REQ-F-022_
  - _Rules: CCRM-BR-014, CCRM-BR-015, CCRM-BR-016, CCRM-BR-021, CCRM-BR-022, CCRM-BR-023_
  - _After: CCRM-C01-T1_
- [ ] CCRM-C01-T4 [api] Build the services behind the screens
  - CCRM-BR-010: Opening the list with no carried context creates a new browse session for the user with these defaults: regular user, page 1, and 'last page shown' set to false. Keep this browse state (page number, first and next-page cards, filters) per user session on the server, not in the page.
  - _Requirements: CCRM-REQ-F-010_
  - _Rules: CCRM-BR-010_
  - _After: CCRM-C01-T1, CCRM-C01-T2, CCRM-C01-T3_
- [ ] CCRM-C01-T5 [ui-modernization] Build the screen Credit cards (S-CARD-LIST)
  - To the prototype: ui-reference/index.html#/S-CARD-LIST.
  - page "Credit cards"
  - form "Filter cards"
  - text "Account number": Optional; blank or all zeros means no account filter. If supplied and not an 11-digit number: 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER', shown under the field, which is marked invalid and focused; the list is not re-read. Enter all 11 digits or clear the field.
  - text "Card number": Optional; blank or all zeros means no card number filter. If supplied and not a 16-digit number: 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER', shown under the field, which is marked invalid; the list is not re-read (the account message leads the summary if both fail). Enter all 16 digits or clear the field.
  - button "Apply filter"
  - button "Clear filters"
  - message "Filter error"
  - table "Cards"
  - button "View"
  - message "List status"
  - _Requirements: CCRM-REQ-F-001, CCRM-REQ-F-002, CCRM-REQ-F-003, CCRM-REQ-F-004, CCRM-REQ-F-005, CCRM-REQ-F-006, CCRM-REQ-F-007, CCRM-REQ-F-008, CCRM-REQ-F-009, CCRM-REQ-F-010, CCRM-REQ-F-011, CCRM-REQ-F-012, CCRM-REQ-N-001, CCRM-REQ-F-013, CCRM-REQ-F-014, CCRM-REQ-F-015, CCRM-REQ-F-016, CCRM-REQ-F-017, CCRM-REQ-F-018, CCRM-REQ-F-019, CCRM-REQ-F-020, CCRM-REQ-F-021, CCRM-REQ-F-022_
  - _Rules: CCRM-BR-001, CCRM-BR-002, CCRM-BR-003, CCRM-BR-004, CCRM-BR-005, CCRM-BR-006, CCRM-BR-007, CCRM-BR-008, CCRM-BR-009, CCRM-BR-010, CCRM-BR-011, CCRM-BR-012, CCRM-BR-013, CCRM-BR-014, CCRM-BR-015, CCRM-BR-016, CCRM-BR-017, CCRM-BR-018, CCRM-BR-019, CCRM-BR-020, CCRM-BR-021, CCRM-BR-022, CCRM-BR-023_
  - _After: CCRM-C01-T2, CCRM-C01-T3, CCRM-C01-T4_
- [ ] CCRM-C01-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Card list"
  - _Requirements: CCRM-REQ-F-011_
  - _Rules: CCRM-BR-011_
  - _After: CCRM-C01-T2, CCRM-C01-T3, CCRM-C01-T4_
- [ ] CCRM-C01-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 28 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C01.json: 33 cases, 13 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-001, CCRM-REQ-F-002, CCRM-REQ-F-003, CCRM-REQ-F-004, CCRM-REQ-F-005, CCRM-REQ-F-006, CCRM-REQ-F-007, CCRM-REQ-F-008, CCRM-REQ-F-009, CCRM-REQ-F-010, CCRM-REQ-F-011, CCRM-REQ-F-012, CCRM-REQ-N-001, CCRM-REQ-F-013, CCRM-REQ-F-014, CCRM-REQ-F-015, CCRM-REQ-F-016, CCRM-REQ-F-017, CCRM-REQ-F-018, CCRM-REQ-F-019, CCRM-REQ-F-020, CCRM-REQ-F-021, CCRM-REQ-F-022_
  - _Criteria: CCRM-C01-AC-01, CCRM-C01-AC-02, CCRM-C01-AC-03, CCRM-C01-AC-04, CCRM-C01-AC-05, CCRM-C01-AC-06, CCRM-C01-AC-07, CCRM-C01-AC-08, CCRM-C01-AC-09, CCRM-C01-AC-10, CCRM-C01-AC-11, CCRM-C01-AC-12, CCRM-C01-AC-13, CCRM-C01-AC-14, CCRM-C01-AC-15, CCRM-C01-AC-16, CCRM-C01-AC-17, CCRM-C01-AC-18, CCRM-C01-AC-19, CCRM-C01-AC-20, CCRM-C01-AC-21, CCRM-C01-AC-22, CCRM-C01-AC-23, CCRM-C01-AC-24, CCRM-C01-AC-25, CCRM-C01-AC-26, CCRM-C01-AC-27, CCRM-C01-AC-28_
  - _Golden cases: CCRM-C01-GD-01, CCRM-C01-GD-02, CCRM-C01-GD-03, CCRM-C01-GD-04, CCRM-C01-GD-05, CCRM-C01-GD-06, CCRM-C01-GD-07, CCRM-C01-GD-08, CCRM-C01-GD-09, CCRM-C01-GD-10, CCRM-C01-GD-11, CCRM-C01-GD-12, CCRM-C01-GD-13, CCRM-C01-GD-14, CCRM-C01-GD-15, CCRM-C01-GD-16, CCRM-C01-GD-17, CCRM-C01-GD-18, CCRM-C01-GD-19, CCRM-C01-GD-20, CCRM-C01-GD-21, CCRM-C01-GD-22, CCRM-C01-GD-23, CCRM-C01-GD-24, CCRM-C01-GD-25, CCRM-C01-GD-26, CCRM-C01-GD-27, CCRM-C01-GD-28, CCRM-C01-GD-29, CCRM-C01-GD-30, CCRM-C01-GD-31, CCRM-C01-GD-32, CCRM-C01-GD-33_
  - _After: CCRM-C01-T1, CCRM-C01-T2, CCRM-C01-T3, CCRM-C01-T4, CCRM-C01-T5, CCRM-C01-T6_
- [ ] CCRM-C01-T8 [compliance] Review the handling of card data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-001, CCRM-REQ-F-002, CCRM-REQ-F-003, CCRM-REQ-F-004, CCRM-REQ-F-005, CCRM-REQ-F-006, CCRM-REQ-F-007, CCRM-REQ-F-008, CCRM-REQ-F-009, CCRM-REQ-F-010, CCRM-REQ-F-011, CCRM-REQ-F-012, CCRM-REQ-N-001, CCRM-REQ-F-013, CCRM-REQ-F-014, CCRM-REQ-F-015, CCRM-REQ-F-016, CCRM-REQ-F-017, CCRM-REQ-F-018, CCRM-REQ-F-019, CCRM-REQ-F-020, CCRM-REQ-F-021, CCRM-REQ-F-022_
  - _After: CCRM-C01-T1, CCRM-C01-T2, CCRM-C01-T3, CCRM-C01-T4, CCRM-C01-T5, CCRM-C01-T6_

## CCRM-C05 View card details (draft)

**Order of replacement:** 117 of 144, money, security and audit. Money, security or audit, so last: it touches card data, personal data, security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] CCRM-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-044, CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047, CCRM-REQ-F-048, CCRM-REQ-F-049, CCRM-REQ-F-050, CCRM-REQ-F-051, CCRM-REQ-F-052, CCRM-REQ-F-053, CCRM-REQ-F-054, CCRM-REQ-F-055_
- [ ] CCRM-C05-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-044, CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047, CCRM-REQ-F-048, CCRM-REQ-F-049, CCRM-REQ-F-050, CCRM-REQ-F-051_
  - _Rules: CCRM-BR-048, CCRM-BR-049, CCRM-BR-050, CCRM-BR-051, CCRM-BR-052, CCRM-BR-053, CCRM-BR-054, CCRM-BR-055_
  - _After: CCRM-C05-T1_
- [ ] CCRM-C05-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-052, CCRM-REQ-F-053, CCRM-REQ-F-054, CCRM-REQ-F-055_
  - _Rules: CCRM-BR-056, CCRM-BR-057, CCRM-BR-058, CCRM-BR-059, CCRM-BR-060_
  - _After: CCRM-C05-T1_
- [ ] CCRM-C05-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CCRM-REQ-F-044, CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047, CCRM-REQ-F-048, CCRM-REQ-F-049, CCRM-REQ-F-050, CCRM-REQ-F-051, CCRM-REQ-F-052, CCRM-REQ-F-053, CCRM-REQ-F-054, CCRM-REQ-F-055_
  - _Rules: CCRM-BR-048, CCRM-BR-049, CCRM-BR-050, CCRM-BR-051, CCRM-BR-052, CCRM-BR-053, CCRM-BR-054, CCRM-BR-055, CCRM-BR-056, CCRM-BR-057, CCRM-BR-058, CCRM-BR-059, CCRM-BR-060_
  - _After: CCRM-C05-T1, CCRM-C05-T2, CCRM-C05-T3_
- [ ] CCRM-C05-T5 [ui-modernization] Build the screen Card details (S-CARD-DETAIL)
  - To the prototype: ui-reference/index.html#/S-CARD-DETAIL.
  - page "Card details"
  - form "Find a card"
  - text "Account number": Required. Blank, '*' or all zeros: 'Account number not provided'. Not an 11-digit number: 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. The field is marked invalid and focused; enter the 11-digit account number.
  - text "Card number": Required. Blank, '*' or all zeros: 'Card number not provided'. Not a 16-digit number: 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'. The field is marked invalid; the summary shows the first failing message, account first; enter the 16-digit card number.
  - button "Find card": Both blank, '*' or zero: 'No input received' and no lookup; enter the account number and card number. Card not on file: 'Did not find cards for this search condition', both fields marked invalid; check both numbers.
  - message "Status message"
  - display "Name on card"
  - display "Expiry date"
  - display "Status"
  - _Requirements: CCRM-REQ-F-044, CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047, CCRM-REQ-F-048, CCRM-REQ-F-049, CCRM-REQ-F-050, CCRM-REQ-F-051, CCRM-REQ-F-052, CCRM-REQ-F-053, CCRM-REQ-F-054, CCRM-REQ-F-055_
  - _Rules: CCRM-BR-048, CCRM-BR-049, CCRM-BR-050, CCRM-BR-051, CCRM-BR-052, CCRM-BR-053, CCRM-BR-054, CCRM-BR-055, CCRM-BR-056, CCRM-BR-057, CCRM-BR-058, CCRM-BR-059, CCRM-BR-060_
  - _After: CCRM-C05-T2, CCRM-C05-T3, CCRM-C05-T4_
- [ ] CCRM-C05-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 22 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C05.json: 28 cases, 21 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-044, CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047, CCRM-REQ-F-048, CCRM-REQ-F-049, CCRM-REQ-F-050, CCRM-REQ-F-051, CCRM-REQ-F-052, CCRM-REQ-F-053, CCRM-REQ-F-054, CCRM-REQ-F-055_
  - _Criteria: CCRM-C05-AC-01, CCRM-C05-AC-02, CCRM-C05-AC-03, CCRM-C05-AC-04, CCRM-C05-AC-05, CCRM-C05-AC-06, CCRM-C05-AC-07, CCRM-C05-AC-08, CCRM-C05-AC-09, CCRM-C05-AC-10, CCRM-C05-AC-11, CCRM-C05-AC-12, CCRM-C05-AC-13, CCRM-C05-AC-14, CCRM-C05-AC-15, CCRM-C05-AC-16, CCRM-C05-AC-17, CCRM-C05-AC-18, CCRM-C05-AC-19, CCRM-C05-AC-20, CCRM-C05-AC-21, CCRM-C05-AC-22_
  - _Golden cases: CCRM-C05-GD-01, CCRM-C05-GD-02, CCRM-C05-GD-03, CCRM-C05-GD-04, CCRM-C05-GD-05, CCRM-C05-GD-06, CCRM-C05-GD-07, CCRM-C05-GD-08, CCRM-C05-GD-09, CCRM-C05-GD-10, CCRM-C05-GD-11, CCRM-C05-GD-12, CCRM-C05-GD-13, CCRM-C05-GD-14, CCRM-C05-GD-15, CCRM-C05-GD-16, CCRM-C05-GD-17, CCRM-C05-GD-18, CCRM-C05-GD-19, CCRM-C05-GD-20, CCRM-C05-GD-21, CCRM-C05-GD-22, CCRM-C05-GD-23, CCRM-C05-GD-24, CCRM-C05-GD-25, CCRM-C05-GD-26, CCRM-C05-GD-27, CCRM-C05-GD-28_
  - _After: CCRM-C05-T1, CCRM-C05-T2, CCRM-C05-T3, CCRM-C05-T4, CCRM-C05-T5_
- [ ] CCRM-C05-T7 [compliance] Review the handling of card data, personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-044, CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047, CCRM-REQ-F-048, CCRM-REQ-F-049, CCRM-REQ-F-050, CCRM-REQ-F-051, CCRM-REQ-F-052, CCRM-REQ-F-053, CCRM-REQ-F-054, CCRM-REQ-F-055_
  - _After: CCRM-C05-T1, CCRM-C05-T2, CCRM-C05-T3, CCRM-C05-T4, CCRM-C05-T5_

## AMS-C01 Sign on to CardDemo and be routed by user type (draft)

**Order of replacement:** 118 of 144, money, security and audit. Money, security or audit, so last: it touches personal data, security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] AMS-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: AMS-REQ-F-001, AMS-REQ-F-002, AMS-REQ-F-003, AMS-REQ-F-004, AMS-REQ-F-005, AMS-REQ-F-006, AMS-REQ-F-007, AMS-REQ-F-008, AMS-REQ-F-009, AMS-REQ-F-010, AMS-REQ-F-011, AMS-REQ-F-012, AMS-REQ-F-013, AMS-REQ-F-014_
- [ ] AMS-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: AMS-REQ-F-002, AMS-REQ-F-003, AMS-REQ-F-004, AMS-REQ-F-005, AMS-REQ-F-006, AMS-REQ-F-007, AMS-REQ-F-008, AMS-REQ-F-010, AMS-REQ-F-011, AMS-REQ-F-012_
  - _Rules: AMS-BR-002, AMS-BR-003, AMS-BR-004, AMS-BR-005, AMS-BR-006, AMS-BR-007, AMS-BR-008, AMS-BR-009, AMS-BR-011, AMS-BR-012, AMS-BR-013_
  - _After: AMS-C01-T1_
- [ ] AMS-C01-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: AMS-REQ-F-009, AMS-REQ-F-001_
  - _Rules: AMS-BR-001, AMS-BR-010_
  - _After: AMS-C01-T1_
- [ ] AMS-C01-T4 [api] Build the services and the scheduled job
  - AMS-BR-015: The sign-on page stays open and accepts the next submission until the user signs on or leaves. Each submission is handled as its own request, and the only thing kept between requests is the session (no state on the server per screen).
  - _Requirements: AMS-REQ-F-014_
  - _Rules: AMS-BR-015_
  - _After: AMS-C01-T1, AMS-C01-T2, AMS-C01-T3_
- [ ] AMS-C01-T5 [ui-modernization] Build the screen Sign in to CardDemo (S-SIGN-ON)
  - To the prototype: ui-reference/index.html#/S-SIGN-ON.
  - form "Sign in"
  - text "User ID": Required. If blank: 'Please enter User ID ...', focus returns to User ID and the user is not looked up. If no user has this ID: 'User not found. Try again ...' and focus returns to User ID.
  - password "Password": Required when a User ID is given. If blank: 'Please enter Password ...', focus moves to Password and the user is not looked up. If it does not match the stored password: 'Wrong Password. Try again ...' and focus moves to Password.
  - button "Sign in"
  - message "Sign-in problem": Shows the message of the sign-in check that failed. Empty when the page first opens.
  - button "Exit CardDemo"
  - _Requirements: AMS-REQ-F-001, AMS-REQ-F-002, AMS-REQ-F-003, AMS-REQ-F-004, AMS-REQ-F-005, AMS-REQ-F-006, AMS-REQ-F-007, AMS-REQ-F-008, AMS-REQ-F-009, AMS-REQ-F-010, AMS-REQ-F-011, AMS-REQ-F-012, AMS-REQ-F-013, AMS-REQ-F-014_
  - _Rules: AMS-BR-001, AMS-BR-002, AMS-BR-003, AMS-BR-004, AMS-BR-005, AMS-BR-006, AMS-BR-007, AMS-BR-008, AMS-BR-009, AMS-BR-010, AMS-BR-011, AMS-BR-012, AMS-BR-013, AMS-BR-014, AMS-BR-015_
  - _After: AMS-C01-T2, AMS-C01-T3, AMS-C01-T4_
- [ ] AMS-C01-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 15 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/AMS-C01.json: 23 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: AMS-REQ-F-001, AMS-REQ-F-002, AMS-REQ-F-003, AMS-REQ-F-004, AMS-REQ-F-005, AMS-REQ-F-006, AMS-REQ-F-007, AMS-REQ-F-008, AMS-REQ-F-009, AMS-REQ-F-010, AMS-REQ-F-011, AMS-REQ-F-012, AMS-REQ-F-013, AMS-REQ-F-014_
  - _Criteria: AMS-C01-AC-01, AMS-C01-AC-02, AMS-C01-AC-03, AMS-C01-AC-04, AMS-C01-AC-05, AMS-C01-AC-06, AMS-C01-AC-07, AMS-C01-AC-08, AMS-C01-AC-09, AMS-C01-AC-10, AMS-C01-AC-11, AMS-C01-AC-12, AMS-C01-AC-13, AMS-C01-AC-14, AMS-C01-AC-15_
  - _Golden cases: AMS-C01-GD-01, AMS-C01-GD-02, AMS-C01-GD-03, AMS-C01-GD-04, AMS-C01-GD-05, AMS-C01-GD-06, AMS-C01-GD-07, AMS-C01-GD-08, AMS-C01-GD-09, AMS-C01-GD-10, AMS-C01-GD-11, AMS-C01-GD-12, AMS-C01-GD-13, AMS-C01-GD-14, AMS-C01-GD-15, AMS-C01-GD-16, AMS-C01-GD-17, AMS-C01-GD-18, AMS-C01-GD-19, AMS-C01-GD-20, AMS-C01-GD-21, AMS-C01-GD-22, AMS-C01-GD-23_
  - _After: AMS-C01-T1, AMS-C01-T2, AMS-C01-T3, AMS-C01-T4, AMS-C01-T5_
- [ ] AMS-C01-T7 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: AMS-REQ-F-001, AMS-REQ-F-002, AMS-REQ-F-003, AMS-REQ-F-004, AMS-REQ-F-005, AMS-REQ-F-006, AMS-REQ-F-007, AMS-REQ-F-008, AMS-REQ-F-009, AMS-REQ-F-010, AMS-REQ-F-011, AMS-REQ-F-012, AMS-REQ-F-013, AMS-REQ-F-014_
  - _After: AMS-C01-T1, AMS-C01-T2, AMS-C01-T3, AMS-C01-T4, AMS-C01-T5_

## AMS-C02 Choose a function from the main menu (draft)

**Order of replacement:** 119 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] AMS-C02-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: COCOM01Y, COMEN02Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
  - _Requirements: AMS-REQ-N-001, AMS-REQ-F-015, AMS-REQ-F-016, AMS-REQ-F-017, AMS-REQ-F-018, AMS-REQ-F-019, AMS-REQ-F-020, AMS-REQ-N-002, AMS-REQ-F-021, AMS-REQ-F-022, AMS-REQ-F-023, AMS-REQ-F-024, AMS-REQ-F-025, AMS-REQ-F-026_
- [ ] AMS-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: AMS-BR-028.
  - _Requirements: AMS-REQ-F-020, AMS-REQ-N-002, AMS-REQ-F-022, AMS-REQ-F-025_
  - _Rules: AMS-BR-022, AMS-BR-023, AMS-BR-025, AMS-BR-028_
  - _After: AMS-C02-T1_
- [ ] AMS-C02-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: AMS-REQ-F-024, AMS-REQ-F-018_
  - _Rules: AMS-BR-020, AMS-BR-027_
  - _After: AMS-C02-T1_
- [ ] AMS-C02-T4 [api] Build the services behind the screens
  - AMS-BR-017: Treat the first request for the menu (arrival from sign-on or from a function) differently from a submitted form: on arrival, show the menu with no message and no input to check.
  - AMS-BR-018: Handle a submitted menu form by its action: 'select' checks and dispatches the option, 'back/exit' goes to the sign-on screen, and any other action is rejected with the invalid-key message.
  - AMS-BR-021: Turn the option field into a two-digit number before checking it (trim it, pad with leading zeros so '3' becomes '03') and show the result back in the field. A numeric input of up to two digits does the same job.
  - AMS-BR-029: When no function is opened, keep the signed-on session and the menu as the current page, so the user's next action is handled by the main menu.
  - _Requirements: AMS-REQ-F-015, AMS-REQ-F-016, AMS-REQ-F-019, AMS-REQ-F-026_
  - _Rules: AMS-BR-017, AMS-BR-018, AMS-BR-021, AMS-BR-029_
  - _After: AMS-C02-T1, AMS-C02-T2, AMS-C02-T3_
- [ ] AMS-C02-T5 [ui-modernization] Build the screen Home (S-HOME)
  - To the prototype: ui-reference/index.html#/S-HOME.
  - section "Accounts"
  - link "View account"
  - link "Update account"
  - link "Pay bill"
  - link "Credit cards"
  - link "View card"
  - link "Update card"
  - link "Pending authorizations"
  - link "Transactions"
  - link "View transaction"
  - link "Add transaction"
  - link "Transaction reports"
  - message "Function not available": Only listed, installed functions for the user's type open. A regular user asking for an admin-only function is refused with 'No access - Admin Only option... '. An option that is not numeric, is zero or is greater than 11 gives 'Please enter a valid option number...' and opens nothing. An unsupported key gives 'Invalid key pressed. Please see below...' and does nothing else.
  - button "Sign out"
  - _Requirements: AMS-REQ-N-001, AMS-REQ-F-015, AMS-REQ-F-016, AMS-REQ-F-017, AMS-REQ-F-018, AMS-REQ-F-019, AMS-REQ-F-020, AMS-REQ-N-002, AMS-REQ-F-021, AMS-REQ-F-022, AMS-REQ-F-023, AMS-REQ-F-024, AMS-REQ-F-025, AMS-REQ-F-026_
  - _Rules: AMS-BR-016, AMS-BR-017, AMS-BR-018, AMS-BR-019, AMS-BR-020, AMS-BR-021, AMS-BR-022, AMS-BR-023, AMS-BR-024, AMS-BR-025, AMS-BR-026, AMS-BR-027, AMS-BR-028, AMS-BR-029_
  - _After: AMS-C02-T2, AMS-C02-T3, AMS-C02-T4_
- [ ] AMS-C02-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 15 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/AMS-C02.json: 17 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: AMS-REQ-N-001, AMS-REQ-F-015, AMS-REQ-F-016, AMS-REQ-F-017, AMS-REQ-F-018, AMS-REQ-F-019, AMS-REQ-F-020, AMS-REQ-N-002, AMS-REQ-F-021, AMS-REQ-F-022, AMS-REQ-F-023, AMS-REQ-F-024, AMS-REQ-F-025, AMS-REQ-F-026_
  - _Criteria: AMS-C02-AC-01, AMS-C02-AC-02, AMS-C02-AC-03, AMS-C02-AC-04, AMS-C02-AC-05, AMS-C02-AC-06, AMS-C02-AC-07, AMS-C02-AC-08, AMS-C02-AC-09, AMS-C02-AC-10, AMS-C02-AC-11, AMS-C02-AC-12, AMS-C02-AC-13, AMS-C02-AC-14, AMS-C02-AC-15_
  - _Golden cases: AMS-C02-GD-01, AMS-C02-GD-02, AMS-C02-GD-03, AMS-C02-GD-04, AMS-C02-GD-05, AMS-C02-GD-06, AMS-C02-GD-07, AMS-C02-GD-08, AMS-C02-GD-09, AMS-C02-GD-10, AMS-C02-GD-11, AMS-C02-GD-12, AMS-C02-GD-13, AMS-C02-GD-14, AMS-C02-GD-15, AMS-C02-GD-16, AMS-C02-GD-17_
  - _After: AMS-C02-T1, AMS-C02-T2, AMS-C02-T3, AMS-C02-T4, AMS-C02-T5_
- [ ] AMS-C02-T7 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: AMS-REQ-N-001, AMS-REQ-F-015, AMS-REQ-F-016, AMS-REQ-F-017, AMS-REQ-F-018, AMS-REQ-F-019, AMS-REQ-F-020, AMS-REQ-N-002, AMS-REQ-F-021, AMS-REQ-F-022, AMS-REQ-F-023, AMS-REQ-F-024, AMS-REQ-F-025, AMS-REQ-F-026_
  - _After: AMS-C02-T1, AMS-C02-T2, AMS-C02-T3, AMS-C02-T4, AMS-C02-T5_

## AMS-C03 Choose an administrator function from the admin menu (draft)

**Order of replacement:** 120 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] AMS-C03-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: COADM02Y, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
  - _Requirements: AMS-REQ-F-027, AMS-REQ-F-028, AMS-REQ-F-029, AMS-REQ-F-030, AMS-REQ-F-031, AMS-REQ-F-032, AMS-REQ-F-033, AMS-REQ-F-034, AMS-REQ-F-035, AMS-REQ-N-003_
- [ ] AMS-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: AMS-BR-036.
  - _Requirements: AMS-REQ-F-028, AMS-REQ-F-030, AMS-REQ-F-031, AMS-REQ-N-003, AMS-REQ-F-033_
  - _Rules: AMS-BR-031, AMS-BR-033, AMS-BR-034, AMS-BR-036, AMS-BR-039_
  - _After: AMS-C03-T1_
- [ ] AMS-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: AMS-REQ-F-032, AMS-REQ-F-027_
  - _Rules: AMS-BR-030, AMS-BR-035_
  - _After: AMS-C03-T1_
- [ ] AMS-C03-T4 [api] Build the services behind the screens
  - AMS-BR-032: Turn the admin option field into a two-digit number before checking it (trim it, pad with leading zeros) and show the result back in the field. A numeric input of up to two digits does the same job.
  - _Requirements: AMS-REQ-F-029_
  - _Rules: AMS-BR-032_
  - _After: AMS-C03-T1, AMS-C03-T2, AMS-C03-T3_
- [ ] AMS-C03-T5 [ui-modernization] Build the screen Administration (S-ADMIN-HOME)
  - To the prototype: ui-reference/index.html#/S-ADMIN-HOME.
  - section "User security"
  - link "Users"
  - link "Add user"
  - link "Update user"
  - link "Delete user"
  - link "Transaction types"
  - link "Maintain transaction type"
  - message "Function not available": An option that is not a number, is zero or is greater than 6 gives 'Please enter a valid option number...' and opens nothing. An unsupported key gives 'Invalid key pressed. Please see below...'. A function that is not installed gives 'This option is not installed ...'.
  - button "Sign out"
  - _Requirements: AMS-REQ-F-027, AMS-REQ-F-028, AMS-REQ-F-029, AMS-REQ-F-030, AMS-REQ-F-031, AMS-REQ-F-032, AMS-REQ-F-033, AMS-REQ-F-034, AMS-REQ-F-035, AMS-REQ-N-003_
  - _Rules: AMS-BR-030, AMS-BR-031, AMS-BR-032, AMS-BR-033, AMS-BR-034, AMS-BR-035, AMS-BR-036, AMS-BR-037, AMS-BR-038, AMS-BR-039_
  - _After: AMS-C03-T2, AMS-C03-T3, AMS-C03-T4_
- [ ] AMS-C03-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/AMS-C03.json: 14 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: AMS-REQ-F-027, AMS-REQ-F-028, AMS-REQ-F-029, AMS-REQ-F-030, AMS-REQ-F-031, AMS-REQ-F-032, AMS-REQ-F-033, AMS-REQ-F-034, AMS-REQ-F-035, AMS-REQ-N-003_
  - _Criteria: AMS-C03-AC-01, AMS-C03-AC-02, AMS-C03-AC-03, AMS-C03-AC-04, AMS-C03-AC-05, AMS-C03-AC-06, AMS-C03-AC-07, AMS-C03-AC-08, AMS-C03-AC-09, AMS-C03-AC-10, AMS-C03-AC-11, AMS-C03-AC-12_
  - _Golden cases: AMS-C03-GD-01, AMS-C03-GD-02, AMS-C03-GD-03, AMS-C03-GD-04, AMS-C03-GD-05, AMS-C03-GD-06, AMS-C03-GD-07, AMS-C03-GD-08, AMS-C03-GD-09, AMS-C03-GD-10, AMS-C03-GD-11, AMS-C03-GD-12, AMS-C03-GD-13, AMS-C03-GD-14_
  - _After: AMS-C03-T1, AMS-C03-T2, AMS-C03-T3, AMS-C03-T4, AMS-C03-T5_
- [ ] AMS-C03-T7 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: AMS-REQ-F-027, AMS-REQ-F-028, AMS-REQ-F-029, AMS-REQ-F-030, AMS-REQ-F-031, AMS-REQ-F-032, AMS-REQ-F-033, AMS-REQ-F-034, AMS-REQ-F-035, AMS-REQ-N-003_
  - _After: AMS-C03-T1, AMS-C03-T2, AMS-C03-T3, AMS-C03-T4, AMS-C03-T5_

## TTRDM-C11 Leave transaction type maintenance (draft)

**Order of replacement:** 121 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.

- [ ] TTRDM-C11-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-093, TTRDM-REQ-F-094_
- [ ] TTRDM-C11-T2 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TTRDM-REQ-F-093, TTRDM-REQ-F-094_
  - _Rules: TTRDM-BR-119, TTRDM-BR-120_
  - _After: TTRDM-C11-T1_
- [ ] TTRDM-C11-T3 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Admin menu"
  - _Requirements: TTRDM-REQ-F-093, TTRDM-REQ-F-094_
  - _Rules: TTRDM-BR-119, TTRDM-BR-120_
  - _After: TTRDM-C11-T2_
- [ ] TTRDM-C11-T4 [test-generation] Write a test for every acceptance criterion
  - 0 acceptance criteria, each a test named by its ID.
  - _Requirements: TTRDM-REQ-F-093, TTRDM-REQ-F-094_
  - _After: TTRDM-C11-T1, TTRDM-C11-T2, TTRDM-C11-T3_
- [ ] TTRDM-C11-T5 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: TTRDM-REQ-F-093, TTRDM-REQ-F-094_
  - _After: TTRDM-C11-T1, TTRDM-C11-T2, TTRDM-C11-T3_

## USPM-C01 Browse user security records (draft)

**Order of replacement:** 122 of 144, money, security and audit. Money, security or audit, so last: it touches personal data, security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] USPM-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-001, USPM-REQ-F-002, USPM-REQ-F-003, USPM-REQ-F-004, USPM-REQ-F-005, USPM-REQ-F-006, USPM-REQ-F-007, USPM-REQ-F-008, USPM-REQ-F-009, USPM-REQ-F-010, USPM-REQ-F-011, USPM-REQ-F-012, USPM-REQ-F-013, USPM-REQ-F-014, USPM-REQ-F-015, USPM-REQ-F-016, USPM-REQ-F-017, USPM-REQ-F-018, USPM-REQ-F-019_
- [ ] USPM-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-007, USPM-REQ-F-012, USPM-REQ-F-013, USPM-REQ-F-014_
  - _Rules: USPM-BR-007, USPM-BR-008, USPM-BR-014, USPM-BR-015, USPM-BR-016_
  - _After: USPM-C01-T1_
- [ ] USPM-C01-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-018, USPM-REQ-F-015_
  - _Rules: USPM-BR-017, USPM-BR-020_
  - _After: USPM-C01-T1_
- [ ] USPM-C01-T4 [api] Build the services behind the screens
  - USPM-BR-003: Each request to the user list starts from a clean view state: no error, end-of-list or more-pages flags, an empty message and focus on the search field; carry nothing over from the previous response except the paging state.
  - USPM-BR-018: Return the user ID of the first row with each page (as a 'before' cursor) so the previous-page request can read the users keyed before it.
  - USPM-BR-019: Return the user ID of the last row with each page (as an 'after' cursor) so the next-page request can read the users keyed after it; this needs a user ID-ordered range query.
  - USPM-BR-021: Keep the list's paging state (page number, first and last user ID shown, more-pages flag) in the client or session between requests rather than in a conversational transaction.
  - _Requirements: USPM-REQ-F-003, USPM-REQ-F-016, USPM-REQ-F-017, USPM-REQ-F-019_
  - _Rules: USPM-BR-003, USPM-BR-018, USPM-BR-019, USPM-BR-021_
  - _After: USPM-C01-T1, USPM-C01-T2, USPM-C01-T3_
- [ ] USPM-C01-T5 [ui-modernization] Build the screen Users (S-USER-LIST)
  - To the prototype: ui-reference/index.html#/S-USER-LIST.
  - search "Start from user ID"
  - button "Search"
  - table "Users": Previous is disabled on the first page and announces 'You are already at the top of the page...'. Next is disabled on the last page and announces 'You are already at the bottom of the page...'. On reaching the end it says 'You have reached the bottom of the page...' or 'You have reached the top of the page...'. Rows offer only the Edit and Delete actions, so 'Invalid selection. Valid values are U and D' cannot occur
  - message "Status": A failed read stops the page and shows 'Unable to lookup User...'. Keys other than the listed shortcuts are ignored, so 'Invalid key pressed. Please see below...' is not needed
  - _Requirements: USPM-REQ-F-002, USPM-REQ-F-003, USPM-REQ-F-004, USPM-REQ-F-006, USPM-REQ-F-007, USPM-REQ-F-008, USPM-REQ-F-009, USPM-REQ-F-010, USPM-REQ-F-011, USPM-REQ-F-012, USPM-REQ-F-013, USPM-REQ-F-014, USPM-REQ-F-015, USPM-REQ-F-016, USPM-REQ-F-017, USPM-REQ-F-018, USPM-REQ-F-019, USPM-REQ-F-001, USPM-REQ-F-005_
  - _Rules: USPM-BR-001, USPM-BR-002, USPM-BR-003, USPM-BR-004, USPM-BR-005, USPM-BR-006, USPM-BR-007, USPM-BR-008, USPM-BR-009, USPM-BR-010, USPM-BR-011, USPM-BR-012, USPM-BR-013, USPM-BR-014, USPM-BR-015, USPM-BR-016, USPM-BR-017, USPM-BR-018, USPM-BR-019, USPM-BR-020, USPM-BR-021_
  - _After: USPM-C01-T2, USPM-C01-T3, USPM-C01-T4_
- [ ] USPM-C01-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Admin home"
  - _Requirements: USPM-REQ-F-005_
  - _Rules: USPM-BR-005_
  - _After: USPM-C01-T2, USPM-C01-T3, USPM-C01-T4_
- [ ] USPM-C01-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C01.json: 18 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-001, USPM-REQ-F-002, USPM-REQ-F-003, USPM-REQ-F-004, USPM-REQ-F-005, USPM-REQ-F-006, USPM-REQ-F-007, USPM-REQ-F-008, USPM-REQ-F-009, USPM-REQ-F-010, USPM-REQ-F-011, USPM-REQ-F-012, USPM-REQ-F-013, USPM-REQ-F-014, USPM-REQ-F-015, USPM-REQ-F-016, USPM-REQ-F-017, USPM-REQ-F-018, USPM-REQ-F-019_
  - _Criteria: USPM-C01-AC-01, USPM-C01-AC-02, USPM-C01-AC-03, USPM-C01-AC-04, USPM-C01-AC-05, USPM-C01-AC-06, USPM-C01-AC-07, USPM-C01-AC-08, USPM-C01-AC-09, USPM-C01-AC-10, USPM-C01-AC-11, USPM-C01-AC-12_
  - _Golden cases: USPM-C01-GD-01, USPM-C01-GD-02, USPM-C01-GD-03, USPM-C01-GD-04, USPM-C01-GD-05, USPM-C01-GD-06, USPM-C01-GD-07, USPM-C01-GD-08, USPM-C01-GD-09, USPM-C01-GD-10, USPM-C01-GD-11, USPM-C01-GD-12, USPM-C01-GD-13, USPM-C01-GD-14, USPM-C01-GD-15, USPM-C01-GD-16, USPM-C01-GD-17, USPM-C01-GD-18_
  - _After: USPM-C01-T1, USPM-C01-T2, USPM-C01-T3, USPM-C01-T4, USPM-C01-T5, USPM-C01-T6_
- [ ] USPM-C01-T8 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-001, USPM-REQ-F-002, USPM-REQ-F-003, USPM-REQ-F-004, USPM-REQ-F-005, USPM-REQ-F-006, USPM-REQ-F-007, USPM-REQ-F-008, USPM-REQ-F-009, USPM-REQ-F-010, USPM-REQ-F-011, USPM-REQ-F-012, USPM-REQ-F-013, USPM-REQ-F-014, USPM-REQ-F-015, USPM-REQ-F-016, USPM-REQ-F-017, USPM-REQ-F-018, USPM-REQ-F-019_
  - _After: USPM-C01-T1, USPM-C01-T2, USPM-C01-T3, USPM-C01-T4, USPM-C01-T5, USPM-C01-T6_

## USPM-C02 Select a user to update or delete from the list (draft)

**Order of replacement:** 123 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] USPM-C02-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-022, USPM-REQ-F-023, USPM-REQ-F-024_
- [ ] USPM-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-022, USPM-REQ-F-023, USPM-REQ-F-024_
  - _Rules: USPM-BR-022, USPM-BR-023, USPM-BR-024, USPM-BR-025, USPM-BR-026, USPM-BR-027_
  - _After: USPM-C02-T1_
- [ ] USPM-C02-T3 [api] Build the services behind the screens
  - USPM-BR-023: When the list is submitted with no row marked, discard any previously remembered selected user and action, so a stale selection can never open the update or delete screen.
  - _Requirements: USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-022, USPM-REQ-F-023, USPM-REQ-F-024_
  - _Rules: USPM-BR-022, USPM-BR-023, USPM-BR-024, USPM-BR-025, USPM-BR-026, USPM-BR-027_
  - _After: USPM-C02-T1, USPM-C02-T2_
- [ ] USPM-C02-T4 [ui-modernization] Build the screen Users (S-USER-LIST)
  - To the prototype: ui-reference/index.html#/S-USER-LIST.
  - table "Users": Previous is disabled on the first page and announces 'You are already at the top of the page...'. Next is disabled on the last page and announces 'You are already at the bottom of the page...'. On reaching the end it says 'You have reached the bottom of the page...' or 'You have reached the top of the page...'. Rows offer only the Edit and Delete actions, so 'Invalid selection. Valid values are U and D' cannot occur
  - button "Edit"
  - button "Delete"
  - _Requirements: USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-022, USPM-REQ-F-023, USPM-REQ-F-024_
  - _Rules: USPM-BR-022, USPM-BR-023, USPM-BR-024, USPM-BR-025, USPM-BR-026, USPM-BR-027_
  - _After: USPM-C02-T2, USPM-C02-T3_
- [ ] USPM-C02-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C02.json: 11 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-022, USPM-REQ-F-023, USPM-REQ-F-024_
  - _Criteria: USPM-C02-AC-01, USPM-C02-AC-02, USPM-C02-AC-03, USPM-C02-AC-04, USPM-C02-AC-05, USPM-C02-AC-06, USPM-C02-AC-07_
  - _Golden cases: USPM-C02-GD-01, USPM-C02-GD-02, USPM-C02-GD-03, USPM-C02-GD-04, USPM-C02-GD-05, USPM-C02-GD-06, USPM-C02-GD-07, USPM-C02-GD-08, USPM-C02-GD-09, USPM-C02-GD-10, USPM-C02-GD-11_
  - _After: USPM-C02-T1, USPM-C02-T2, USPM-C02-T3, USPM-C02-T4_
- [ ] USPM-C02-T6 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-022, USPM-REQ-F-023, USPM-REQ-F-024_
  - _After: USPM-C02-T1, USPM-C02-T2, USPM-C02-T3, USPM-C02-T4_

## USPM-C03 Add a new user (draft)

**Order of replacement:** 124 of 144, money, security and audit. Money, security or audit, so last: it touches personal data, security, record updates; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] USPM-C03-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-025, USPM-REQ-F-026, USPM-REQ-F-027, USPM-REQ-F-028, USPM-REQ-F-029, USPM-REQ-F-030, USPM-REQ-F-031, USPM-REQ-F-032, USPM-REQ-F-033, USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036, USPM-REQ-F-037, USPM-REQ-F-038, USPM-REQ-F-039_
- [ ] USPM-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-025, USPM-REQ-F-030, USPM-REQ-F-031, USPM-REQ-F-032, USPM-REQ-F-033, USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036, USPM-REQ-F-038_
  - _Rules: USPM-BR-028, USPM-BR-033, USPM-BR-034, USPM-BR-035, USPM-BR-036, USPM-BR-037, USPM-BR-038, USPM-BR-039, USPM-BR-041_
  - _After: USPM-C03-T1_
- [ ] USPM-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-039, USPM-REQ-F-026, USPM-REQ-F-028, USPM-REQ-F-037_
  - _Rules: USPM-BR-029, USPM-BR-031, USPM-BR-040, USPM-BR-042_
  - _After: USPM-C03-T1_
- [ ] USPM-C03-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-025, USPM-REQ-F-026, USPM-REQ-F-028, USPM-REQ-F-030, USPM-REQ-F-031, USPM-REQ-F-032, USPM-REQ-F-033, USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036, USPM-REQ-F-037, USPM-REQ-F-038, USPM-REQ-F-039_
  - _Rules: USPM-BR-028, USPM-BR-029, USPM-BR-031, USPM-BR-033, USPM-BR-034, USPM-BR-035, USPM-BR-036, USPM-BR-037, USPM-BR-038, USPM-BR-039, USPM-BR-040, USPM-BR-041, USPM-BR-042_
  - _After: USPM-C03-T1, USPM-C03-T2, USPM-C03-T3_
- [ ] USPM-C03-T5 [ui-modernization] Build the screen Add user (S-USER-ADD)
  - To the prototype: ui-reference/index.html#/S-USER-ADD.
  - form "New user"
  - text "First name": Required: 'First Name can NOT be empty...'
  - text "Last name": Required: 'Last Name can NOT be empty...'
  - text "User ID": Required: 'User ID can NOT be empty...'. Must be new: 'User ID already exist...' with focus on User ID
  - password "Password": Required: 'Password can NOT be empty...'
  - select "User type": Required: 'User Type can NOT be empty...'
  - button "Add user"
  - button "Clear form"
  - link "Cancel"
  - message "Status": Keys other than the listed shortcuts are ignored and nothing is saved, so 'Invalid key pressed. Please see below...' is not needed
  - _Requirements: USPM-REQ-F-026, USPM-REQ-F-027, USPM-REQ-F-028, USPM-REQ-F-029, USPM-REQ-F-030, USPM-REQ-F-031, USPM-REQ-F-032, USPM-REQ-F-033, USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036, USPM-REQ-F-037, USPM-REQ-F-038, USPM-REQ-F-039_
  - _Rules: USPM-BR-029, USPM-BR-030, USPM-BR-031, USPM-BR-032, USPM-BR-033, USPM-BR-034, USPM-BR-035, USPM-BR-036, USPM-BR-037, USPM-BR-038, USPM-BR-039, USPM-BR-040, USPM-BR-041, USPM-BR-042_
  - _After: USPM-C03-T2, USPM-C03-T3, USPM-C03-T4_
- [ ] USPM-C03-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Admin home"
  - _Requirements: USPM-REQ-F-027_
  - _Rules: USPM-BR-030_
  - _After: USPM-C03-T2, USPM-C03-T3, USPM-C03-T4_
- [ ] USPM-C03-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C03.json: 20 cases, 15 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-025, USPM-REQ-F-026, USPM-REQ-F-027, USPM-REQ-F-028, USPM-REQ-F-029, USPM-REQ-F-030, USPM-REQ-F-031, USPM-REQ-F-032, USPM-REQ-F-033, USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036, USPM-REQ-F-037, USPM-REQ-F-038, USPM-REQ-F-039_
  - _Criteria: USPM-C03-AC-01, USPM-C03-AC-02, USPM-C03-AC-03, USPM-C03-AC-04, USPM-C03-AC-05, USPM-C03-AC-06, USPM-C03-AC-07, USPM-C03-AC-08, USPM-C03-AC-09, USPM-C03-AC-10, USPM-C03-AC-11, USPM-C03-AC-12, USPM-C03-AC-13_
  - _Golden cases: USPM-C03-GD-01, USPM-C03-GD-02, USPM-C03-GD-03, USPM-C03-GD-04, USPM-C03-GD-05, USPM-C03-GD-06, USPM-C03-GD-07, USPM-C03-GD-08, USPM-C03-GD-09, USPM-C03-GD-10, USPM-C03-GD-11, USPM-C03-GD-12, USPM-C03-GD-13, USPM-C03-GD-14, USPM-C03-GD-15, USPM-C03-GD-16, USPM-C03-GD-17, USPM-C03-GD-18, USPM-C03-GD-19, USPM-C03-GD-20_
  - _After: USPM-C03-T1, USPM-C03-T2, USPM-C03-T3, USPM-C03-T4, USPM-C03-T5, USPM-C03-T6_
- [ ] USPM-C03-T8 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-025, USPM-REQ-F-026, USPM-REQ-F-027, USPM-REQ-F-028, USPM-REQ-F-029, USPM-REQ-F-030, USPM-REQ-F-031, USPM-REQ-F-032, USPM-REQ-F-033, USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036, USPM-REQ-F-037, USPM-REQ-F-038, USPM-REQ-F-039_
  - _After: USPM-C03-T1, USPM-C03-T2, USPM-C03-T3, USPM-C03-T4, USPM-C03-T5, USPM-C03-T6_

## USPM-C04 Look up a user for update (draft)

**Order of replacement:** 125 of 144, money, security and audit. Money, security or audit, so last: it touches personal data, security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] USPM-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-040, USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045, USPM-REQ-F-046_
- [ ] USPM-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-040, USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045_
  - _Rules: USPM-BR-043, USPM-BR-044, USPM-BR-045, USPM-BR-046, USPM-BR-047, USPM-BR-048_
  - _After: USPM-C04-T1_
- [ ] USPM-C04-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-046_
  - _Rules: USPM-BR-049_
  - _After: USPM-C04-T1_
- [ ] USPM-C04-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-040, USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045, USPM-REQ-F-046_
  - _Rules: USPM-BR-043, USPM-BR-044, USPM-BR-045, USPM-BR-046, USPM-BR-047, USPM-BR-048, USPM-BR-049_
  - _After: USPM-C04-T1, USPM-C04-T2, USPM-C04-T3_
- [ ] USPM-C04-T5 [ui-modernization] Build the screen User details (S-USER-DETAIL)
  - To the prototype: ui-reference/index.html#/S-USER-DETAIL.
  - text "User ID": Required for find, save or delete: 'User ID can NOT be empty...'. Unknown ID: 'User ID NOT found...'; the profile fields stay blank and focus stays on User ID
  - button "Find"
  - button "Clear"
  - message "Status": Keys other than the listed shortcuts are ignored, so 'Invalid key pressed. Please see below...' is not needed
  - _Requirements: USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045, USPM-REQ-F-046_
  - _Rules: USPM-BR-044, USPM-BR-045, USPM-BR-046, USPM-BR-047, USPM-BR-048, USPM-BR-049_
  - _After: USPM-C04-T2, USPM-C04-T3, USPM-C04-T4_
- [ ] USPM-C04-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C04.json: 13 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-040, USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045, USPM-REQ-F-046_
  - _Criteria: USPM-C04-AC-01, USPM-C04-AC-02, USPM-C04-AC-03, USPM-C04-AC-04, USPM-C04-AC-05, USPM-C04-AC-06, USPM-C04-AC-07, USPM-C04-AC-08, USPM-C04-AC-09_
  - _Golden cases: USPM-C04-GD-01, USPM-C04-GD-02, USPM-C04-GD-03, USPM-C04-GD-04, USPM-C04-GD-05, USPM-C04-GD-06, USPM-C04-GD-07, USPM-C04-GD-08, USPM-C04-GD-09, USPM-C04-GD-10, USPM-C04-GD-11, USPM-C04-GD-12, USPM-C04-GD-13_
  - _After: USPM-C04-T1, USPM-C04-T2, USPM-C04-T3, USPM-C04-T4, USPM-C04-T5_
- [ ] USPM-C04-T7 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-040, USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045, USPM-REQ-F-046_
  - _After: USPM-C04-T1, USPM-C04-T2, USPM-C04-T3, USPM-C04-T4, USPM-C04-T5_

## USPM-C05 Update a user's security record (draft)

**Order of replacement:** 126 of 144, money, security and audit. Money, security or audit, so last: it touches personal data, security, record updates; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] USPM-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-047, USPM-REQ-F-048, USPM-REQ-F-049, USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052, USPM-REQ-F-053, USPM-REQ-F-054, USPM-REQ-F-055, USPM-REQ-F-056, USPM-REQ-F-057, USPM-REQ-F-058_
- [ ] USPM-C05-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-047, USPM-REQ-F-048, USPM-REQ-F-049, USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052, USPM-REQ-F-053, USPM-REQ-F-054, USPM-REQ-F-055, USPM-REQ-F-056_
  - _Rules: USPM-BR-050, USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-055, USPM-BR-056, USPM-BR-057, USPM-BR-058, USPM-BR-059_
  - _After: USPM-C05-T1_
- [ ] USPM-C05-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-057, USPM-REQ-F-058_
  - _Rules: USPM-BR-060_
  - _After: USPM-C05-T1_
- [ ] USPM-C05-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-047, USPM-REQ-F-048, USPM-REQ-F-049, USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052, USPM-REQ-F-053, USPM-REQ-F-054, USPM-REQ-F-055, USPM-REQ-F-056, USPM-REQ-F-057, USPM-REQ-F-058_
  - _Rules: USPM-BR-050, USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-055, USPM-BR-056, USPM-BR-057, USPM-BR-058, USPM-BR-059, USPM-BR-060_
  - _After: USPM-C05-T1, USPM-C05-T2, USPM-C05-T3_
- [ ] USPM-C05-T5 [ui-modernization] Build the screen User details (S-USER-DETAIL)
  - To the prototype: ui-reference/index.html#/S-USER-DETAIL.
  - text "User ID": Required for find, save or delete: 'User ID can NOT be empty...'. Unknown ID: 'User ID NOT found...'; the profile fields stay blank and focus stays on User ID
  - text "First name": Required: 'First Name can NOT be empty...'
  - text "Last name": Required: 'Last Name can NOT be empty...'
  - password "Password": Required: 'Password can NOT be empty...'
  - select "User type": Required: 'User Type can NOT be empty...'
  - button "Save": If nothing changed: 'Please modify to update ...'
  - message "Status": Keys other than the listed shortcuts are ignored, so 'Invalid key pressed. Please see below...' is not needed
  - _Requirements: USPM-REQ-F-047, USPM-REQ-F-048, USPM-REQ-F-049, USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052, USPM-REQ-F-053, USPM-REQ-F-054, USPM-REQ-F-055, USPM-REQ-F-056, USPM-REQ-F-057, USPM-REQ-F-058_
  - _Rules: USPM-BR-050, USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-055, USPM-BR-056, USPM-BR-057, USPM-BR-058, USPM-BR-059, USPM-BR-060_
  - _After: USPM-C05-T2, USPM-C05-T3, USPM-C05-T4_
- [ ] USPM-C05-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C05.json: 20 cases, 15 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-047, USPM-REQ-F-048, USPM-REQ-F-049, USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052, USPM-REQ-F-053, USPM-REQ-F-054, USPM-REQ-F-055, USPM-REQ-F-056, USPM-REQ-F-057, USPM-REQ-F-058_
  - _Criteria: USPM-C05-AC-01, USPM-C05-AC-02, USPM-C05-AC-03, USPM-C05-AC-04, USPM-C05-AC-05, USPM-C05-AC-06, USPM-C05-AC-07, USPM-C05-AC-08, USPM-C05-AC-09, USPM-C05-AC-10, USPM-C05-AC-11, USPM-C05-AC-12_
  - _Golden cases: USPM-C05-GD-01, USPM-C05-GD-02, USPM-C05-GD-03, USPM-C05-GD-04, USPM-C05-GD-05, USPM-C05-GD-06, USPM-C05-GD-07, USPM-C05-GD-08, USPM-C05-GD-09, USPM-C05-GD-10, USPM-C05-GD-11, USPM-C05-GD-12, USPM-C05-GD-13, USPM-C05-GD-14, USPM-C05-GD-15, USPM-C05-GD-16, USPM-C05-GD-17, USPM-C05-GD-18, USPM-C05-GD-19, USPM-C05-GD-20_
  - _After: USPM-C05-T1, USPM-C05-T2, USPM-C05-T3, USPM-C05-T4, USPM-C05-T5_
- [ ] USPM-C05-T7 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-047, USPM-REQ-F-048, USPM-REQ-F-049, USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052, USPM-REQ-F-053, USPM-REQ-F-054, USPM-REQ-F-055, USPM-REQ-F-056, USPM-REQ-F-057, USPM-REQ-F-058_
  - _After: USPM-C05-T1, USPM-C05-T2, USPM-C05-T3, USPM-C05-T4, USPM-C05-T5_

## USPM-C06 Leave or navigate the Update User screen (draft)

**Order of replacement:** 127 of 144, money, security and audit. Money, security or audit, so last: it touches security, record updates; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] USPM-C06-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061_
- [ ] USPM-C06-T2 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061_
  - _Rules: USPM-BR-061, USPM-BR-062, USPM-BR-063_
  - _After: USPM-C06-T1_
- [ ] USPM-C06-T3 [ui-modernization] Build the screen User details (S-USER-DETAIL)
  - To the prototype: ui-reference/index.html#/S-USER-DETAIL.
  - button "Save and return"
  - link "Cancel"
  - message "Status": Keys other than the listed shortcuts are ignored, so 'Invalid key pressed. Please see below...' is not needed
  - _Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061_
  - _Rules: USPM-BR-061, USPM-BR-062, USPM-BR-063_
  - _After: USPM-C06-T2_
- [ ] USPM-C06-T4 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Admin home"
  - _Requirements: USPM-REQ-F-060_
  - _Rules: USPM-BR-062_
  - _After: USPM-C06-T2_
- [ ] USPM-C06-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 0 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C06.json: 3 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061_
  - _Golden cases: USPM-C06-GD-01, USPM-C06-GD-02, USPM-C06-GD-03_
  - _After: USPM-C06-T1, USPM-C06-T2, USPM-C06-T3, USPM-C06-T4_
- [ ] USPM-C06-T6 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061_
  - _After: USPM-C06-T1, USPM-C06-T2, USPM-C06-T3, USPM-C06-T4_

## USPM-C07 Look up a user before deletion (draft)

**Order of replacement:** 128 of 144, money, security and audit. Money, security or audit, so last: it touches personal data, security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] USPM-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066_
- [ ] USPM-C07-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065_
  - _Rules: USPM-BR-064, USPM-BR-065, USPM-BR-066, USPM-BR-067, USPM-BR-068_
  - _After: USPM-C07-T1_
- [ ] USPM-C07-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-066_
  - _Rules: USPM-BR-069_
  - _After: USPM-C07-T1_
- [ ] USPM-C07-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066_
  - _Rules: USPM-BR-064, USPM-BR-065, USPM-BR-066, USPM-BR-067, USPM-BR-068, USPM-BR-069_
  - _After: USPM-C07-T1, USPM-C07-T2, USPM-C07-T3_
- [ ] USPM-C07-T5 [ui-modernization] Build the screen User details (S-USER-DETAIL)
  - To the prototype: ui-reference/index.html#/S-USER-DETAIL.
  - text "User ID": Required for find, save or delete: 'User ID can NOT be empty...'. Unknown ID: 'User ID NOT found...'; the profile fields stay blank and focus stays on User ID
  - button "Find"
  - dialog "Delete this user?": User ID must not be empty: 'User ID can NOT be empty...'. If the user no longer exists: 'User ID NOT found...', and nothing is deleted
  - _Requirements: USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066_
  - _Rules: USPM-BR-064, USPM-BR-065, USPM-BR-066, USPM-BR-067, USPM-BR-068, USPM-BR-069_
  - _After: USPM-C07-T2, USPM-C07-T3, USPM-C07-T4_
- [ ] USPM-C07-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C07.json: 9 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066_
  - _Criteria: USPM-C07-AC-01, USPM-C07-AC-02, USPM-C07-AC-03, USPM-C07-AC-04, USPM-C07-AC-05, USPM-C07-AC-06, USPM-C07-AC-07, USPM-C07-AC-08_
  - _Golden cases: USPM-C07-GD-01, USPM-C07-GD-02, USPM-C07-GD-03, USPM-C07-GD-04, USPM-C07-GD-05, USPM-C07-GD-06, USPM-C07-GD-07, USPM-C07-GD-08, USPM-C07-GD-09_
  - _After: USPM-C07-T1, USPM-C07-T2, USPM-C07-T3, USPM-C07-T4, USPM-C07-T5_
- [ ] USPM-C07-T7 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066_
  - _After: USPM-C07-T1, USPM-C07-T2, USPM-C07-T3, USPM-C07-T4, USPM-C07-T5_

## USPM-C08 Delete a user (draft)

**Order of replacement:** 129 of 144, money, security and audit. Money, security or audit, so last: it touches personal data, security, record updates; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] USPM-C08-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-067, USPM-REQ-F-068_
- [ ] USPM-C08-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-067_
  - _Rules: USPM-BR-070, USPM-BR-071_
  - _After: USPM-C08-T1_
- [ ] USPM-C08-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-068_
  - _Rules: USPM-BR-072_
  - _After: USPM-C08-T1_
- [ ] USPM-C08-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-067, USPM-REQ-F-068_
  - _Rules: USPM-BR-070, USPM-BR-071, USPM-BR-072_
  - _After: USPM-C08-T1, USPM-C08-T2, USPM-C08-T3_
- [ ] USPM-C08-T5 [ui-modernization] Build the screen Users (S-USER-LIST)
  - To the prototype: ui-reference/index.html#/S-USER-LIST.
  - message "Status": A failed read stops the page and shows 'Unable to lookup User...'. Keys other than the listed shortcuts are ignored, so 'Invalid key pressed. Please see below...' is not needed
  - _Requirements: USPM-REQ-F-067_
  - _Rules: USPM-BR-070, USPM-BR-071_
  - _After: USPM-C08-T2, USPM-C08-T3, USPM-C08-T4_
- [ ] USPM-C08-T6 [ui-modernization] Build the screen User details (S-USER-DETAIL)
  - To the prototype: ui-reference/index.html#/S-USER-DETAIL.
  - button "Delete user"
  - dialog "Delete this user?": User ID must not be empty: 'User ID can NOT be empty...'. If the user no longer exists: 'User ID NOT found...', and nothing is deleted
  - _Requirements: USPM-REQ-F-067, USPM-REQ-F-068_
  - _Rules: USPM-BR-070, USPM-BR-071, USPM-BR-072_
  - _After: USPM-C08-T2, USPM-C08-T3, USPM-C08-T4_
- [ ] USPM-C08-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 2 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C08.json: 5 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-067, USPM-REQ-F-068_
  - _Criteria: USPM-C08-AC-01, USPM-C08-AC-02_
  - _Golden cases: USPM-C08-GD-01, USPM-C08-GD-02, USPM-C08-GD-03, USPM-C08-GD-04, USPM-C08-GD-05_
  - _After: USPM-C08-T1, USPM-C08-T2, USPM-C08-T3, USPM-C08-T4, USPM-C08-T5, USPM-C08-T6_
- [ ] USPM-C08-T8 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-067, USPM-REQ-F-068_
  - _After: USPM-C08-T1, USPM-C08-T2, USPM-C08-T3, USPM-C08-T4, USPM-C08-T5, USPM-C08-T6_

## USPM-C09 Navigate the Delete User screen (draft)

**Order of replacement:** 130 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] USPM-C09-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-069, USPM-REQ-F-070, USPM-REQ-F-071, USPM-REQ-F-072_
- [ ] USPM-C09-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-070_
  - _Rules: USPM-BR-074_
  - _After: USPM-C09-T1_
- [ ] USPM-C09-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-070_
  - _Rules: USPM-BR-074_
  - _After: USPM-C09-T1, USPM-C09-T2_
- [ ] USPM-C09-T4 [ui-modernization] Build the screen User details (S-USER-DETAIL)
  - To the prototype: ui-reference/index.html#/S-USER-DETAIL.
  - button "Clear"
  - link "Back to users"
  - message "Status": Keys other than the listed shortcuts are ignored, so 'Invalid key pressed. Please see below...' is not needed
  - _Requirements: USPM-REQ-F-069, USPM-REQ-F-070, USPM-REQ-F-072, USPM-REQ-F-071_
  - _Rules: USPM-BR-073, USPM-BR-074, USPM-BR-075, USPM-BR-076_
  - _After: USPM-C09-T2, USPM-C09-T3_
- [ ] USPM-C09-T5 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Admin home"
  - _Requirements: USPM-REQ-F-071_
  - _Rules: USPM-BR-075_
  - _After: USPM-C09-T2, USPM-C09-T3_
- [ ] USPM-C09-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 1 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C09.json: 7 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-069, USPM-REQ-F-070, USPM-REQ-F-071, USPM-REQ-F-072_
  - _Criteria: USPM-C09-AC-01_
  - _Golden cases: USPM-C09-GD-01, USPM-C09-GD-02, USPM-C09-GD-03, USPM-C09-GD-04, USPM-C09-GD-05, USPM-C09-GD-06, USPM-C09-GD-07_
  - _After: USPM-C09-T1, USPM-C09-T2, USPM-C09-T3, USPM-C09-T4, USPM-C09-T5_
- [ ] USPM-C09-T7 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-069, USPM-REQ-F-070, USPM-REQ-F-071, USPM-REQ-F-072_
  - _After: USPM-C09-T1, USPM-C09-T2, USPM-C09-T3, USPM-C09-T4, USPM-C09-T5_

## CADFM-C05 Purge expired pending authorizations (draft)

**Order of replacement:** 131 of 144, money, security and audit. Money, security or audit, so last: it touches money, record updates; high risk. Follows Decide card authorization requests: they share CIPAUDTY, CIPAUSMY.

- [ ] CADFM-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CIPAUSMY (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY.
  - _Requirements: CADFM-REQ-F-026, CADFM-REQ-F-027, CADFM-REQ-F-028, CADFM-REQ-F-029, CADFM-REQ-F-030, CADFM-REQ-F-031, CADFM-REQ-F-032, CADFM-REQ-F-033_
- [ ] CADFM-C05-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CADFM-REQ-F-026, CADFM-REQ-F-027, CADFM-REQ-F-028, CADFM-REQ-F-030, CADFM-REQ-F-031, CADFM-REQ-F-032, CADFM-REQ-F-033_
  - _Rules: CADFM-BR-025, CADFM-BR-026, CADFM-BR-027, CADFM-BR-029, CADFM-BR-030, CADFM-BR-031, CADFM-BR-032_
  - _After: CADFM-C05-T1_
- [ ] CADFM-C05-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CADFM-REQ-F-029_
  - _Rules: CADFM-BR-028_
  - _After: CADFM-C05-T1_
- [ ] CADFM-C05-T4 [api] Build the scheduled job
  - Build the scheduled job: CBPAUP0C in the legacy source.
  - _Requirements: CADFM-REQ-F-026, CADFM-REQ-F-027, CADFM-REQ-F-028, CADFM-REQ-F-029, CADFM-REQ-F-030, CADFM-REQ-F-031, CADFM-REQ-F-032, CADFM-REQ-F-033_
  - _Rules: CADFM-BR-025, CADFM-BR-026, CADFM-BR-027, CADFM-BR-028, CADFM-BR-029, CADFM-BR-030, CADFM-BR-031, CADFM-BR-032_
  - _After: CADFM-C05-T1, CADFM-C05-T2, CADFM-C05-T3_
- [ ] CADFM-C05-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 14 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C05.json: 17 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CADFM-REQ-F-026, CADFM-REQ-F-027, CADFM-REQ-F-028, CADFM-REQ-F-029, CADFM-REQ-F-030, CADFM-REQ-F-031, CADFM-REQ-F-032, CADFM-REQ-F-033_
  - _Criteria: CADFM-C05-AC-01, CADFM-C05-AC-02, CADFM-C05-AC-03, CADFM-C05-AC-04, CADFM-C05-AC-05, CADFM-C05-AC-06, CADFM-C05-AC-07, CADFM-C05-AC-08, CADFM-C05-AC-09, CADFM-C05-AC-10, CADFM-C05-AC-11, CADFM-C05-AC-12, CADFM-C05-AC-13, CADFM-C05-AC-14_
  - _Golden cases: CADFM-C05-GD-01, CADFM-C05-GD-02, CADFM-C05-GD-03, CADFM-C05-GD-04, CADFM-C05-GD-05, CADFM-C05-GD-06, CADFM-C05-GD-07, CADFM-C05-GD-08, CADFM-C05-GD-09, CADFM-C05-GD-10, CADFM-C05-GD-11, CADFM-C05-GD-12, CADFM-C05-GD-13, CADFM-C05-GD-14, CADFM-C05-GD-15, CADFM-C05-GD-16, CADFM-C05-GD-17_
  - _After: CADFM-C05-T1, CADFM-C05-T2, CADFM-C05-T3, CADFM-C05-T4_
- [ ] CADFM-C05-T6 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CADFM-REQ-F-026, CADFM-REQ-F-027, CADFM-REQ-F-028, CADFM-REQ-F-029, CADFM-REQ-F-030, CADFM-REQ-F-031, CADFM-REQ-F-032, CADFM-REQ-F-033_
  - _After: CADFM-C05-T1, CADFM-C05-T2, CADFM-C05-T3, CADFM-C05-T4_

## CADFM-C17 Record fraud actions in the authorization fraud table (draft)

**Order of replacement:** 132 of 144, money, security and audit. Money, security or audit, so last: it touches audit, card data, personal data, record updates; high risk. Follows Decide card authorization requests: they share CIPAUDTY.

- [ ] CADFM-C17-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): AUTHFRDS (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY.
  - _Requirements: CADFM-REQ-F-129, CADFM-REQ-F-130, CADFM-REQ-F-131, CADFM-REQ-F-132, CADFM-REQ-F-133, CADFM-REQ-F-134, CADFM-REQ-F-135_
- [ ] CADFM-C17-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CADFM-REQ-F-129, CADFM-REQ-F-131, CADFM-REQ-F-132, CADFM-REQ-F-133_
  - _Rules: CADFM-BR-126, CADFM-BR-133, CADFM-BR-136, CADFM-BR-137, CADFM-BR-138_
  - _After: CADFM-C17-T1_
- [ ] CADFM-C17-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CADFM-REQ-F-134, CADFM-REQ-F-135_
  - _Rules: CADFM-BR-128, CADFM-BR-129_
  - _After: CADFM-C17-T1_
- [ ] CADFM-C17-T4 [api] Build the services behind the screens
  - CADFM-BR-134: The fraud record store needs a unique key of card number plus authorization timestamp (YY-MM-DD HH.MI.SS plus milliseconds), so that an authorization has at most one fraud record. The duplicate-key rejection on insert is what triggers the update path, so use an upsert or an insert-then-update on a unique-constraint violation.
  - CADFM-BR-135: The legacy authorization stores its time of day complemented (999999999 minus the time) so that newer authorizations sort first. The new application should store the real authorization timestamp and sort newest-first in its queries. When migrating legacy data, rebuild the timestamp from the original authorization date and 999999999 minus the complemented time, so fraud records stay linked to the right authorization.
  - _Requirements: CADFM-REQ-F-130_
  - _Rules: CADFM-BR-134, CADFM-BR-135_
  - _After: CADFM-C17-T1, CADFM-C17-T2, CADFM-C17-T3_
- [ ] CADFM-C17-T5 [ui-modernization] Build the screen Authorization details (S-AUTH-DETAIL)
  - To the prototype: ui-reference/index.html#/S-AUTH-DETAIL.
  - dialog "Confirm fraud change"
  - _Requirements: CADFM-REQ-F-129, CADFM-REQ-F-130, CADFM-REQ-F-131, CADFM-REQ-F-132, CADFM-REQ-F-133, CADFM-REQ-F-134, CADFM-REQ-F-135_
  - _Rules: CADFM-BR-126, CADFM-BR-128, CADFM-BR-129, CADFM-BR-133, CADFM-BR-134, CADFM-BR-135, CADFM-BR-136, CADFM-BR-137, CADFM-BR-138_
  - _After: CADFM-C17-T2, CADFM-C17-T3, CADFM-C17-T4_
- [ ] CADFM-C17-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C17.json: 7 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CADFM-REQ-F-129, CADFM-REQ-F-130, CADFM-REQ-F-131, CADFM-REQ-F-132, CADFM-REQ-F-133, CADFM-REQ-F-134, CADFM-REQ-F-135_
  - _Criteria: CADFM-C17-AC-01, CADFM-C17-AC-02, CADFM-C17-AC-03, CADFM-C17-AC-04, CADFM-C17-AC-05, CADFM-C17-AC-06, CADFM-C17-AC-07_
  - _Golden cases: CADFM-C17-GD-01, CADFM-C17-GD-02, CADFM-C17-GD-03, CADFM-C17-GD-04, CADFM-C17-GD-05, CADFM-C17-GD-06, CADFM-C17-GD-07_
  - _After: CADFM-C17-T1, CADFM-C17-T2, CADFM-C17-T3, CADFM-C17-T4, CADFM-C17-T5_
- [ ] CADFM-C17-T7 [compliance] Review the handling of audit, card data, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CADFM-REQ-F-129, CADFM-REQ-F-130, CADFM-REQ-F-131, CADFM-REQ-F-132, CADFM-REQ-F-133, CADFM-REQ-F-134, CADFM-REQ-F-135_
  - _After: CADFM-C17-T1, CADFM-C17-T2, CADFM-C17-T3, CADFM-C17-T4, CADFM-C17-T5_

## ABTP-C29 Run batch interest calculation and daily transaction posting (draft)

**Order of replacement:** 133 of 144, money, security and audit. Money, security or audit, so last: it touches money, record updates; high risk.

- [ ] ABTP-C29-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: ABTP-BR-289.
  - _Requirements: ABTP-REQ-F-248, ABTP-REQ-F-251, ABTP-REQ-F-249_
  - _Rules: ABTP-BR-288, ABTP-BR-289, ABTP-BR-291_
- [ ] ABTP-C29-T2 [api] Build the scheduled job
  - ABTP-BR-287: A monthly scheduled job that takes the processing date as a parameter, currently '2022071800', rather than as a hard-coded value. It reads category balances, card links and disclosure groups and updates accounts in transactions.
  - ABTP-BR-290: A daily scheduled job that reads the day's transaction input and updates transactions, accounts and category balances. Online users keep access while it runs, so the job must use row-level transactional updates rather than exclusive table locks.
  - _Requirements: ABTP-REQ-F-247, ABTP-REQ-F-250_
  - _Rules: ABTP-BR-287, ABTP-BR-290_
  - _After: ABTP-C29-T1_
- [ ] ABTP-C29-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C29.json: 5 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-247, ABTP-REQ-F-248, ABTP-REQ-F-249, ABTP-REQ-F-250, ABTP-REQ-F-251_
  - _Criteria: ABTP-C29-AC-01, ABTP-C29-AC-02, ABTP-C29-AC-03, ABTP-C29-AC-04, ABTP-C29-AC-05, ABTP-C29-AC-06, ABTP-C29-AC-07_
  - _Golden cases: ABTP-C29-GD-01, ABTP-C29-GD-02, ABTP-C29-GD-03, ABTP-C29-GD-04, ABTP-C29-GD-05_
  - _After: ABTP-C29-T1, ABTP-C29-T2_
- [ ] ABTP-C29-T4 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-247, ABTP-REQ-F-248, ABTP-REQ-F-249, ABTP-REQ-F-250, ABTP-REQ-F-251_
  - _After: ABTP-C29-T1, ABTP-C29-T2_

## ABTP-C30 Load master files and produce account extracts (draft)

**Order of replacement:** 134 of 144, money, security and audit. Money, security or audit, so last: it touches money, record updates; high risk.

- [ ] ABTP-C30-T1 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-260_
  - _Rules: ABTP-BR-300_
- [ ] ABTP-C30-T2 [api] Build the scheduled job
  - ABTP-BR-292: A bulk-load job that recreates the disclosure group table and inserts every source record in one transaction. Writers to the table are locked out until the load finishes.
  - ABTP-BR-293: A bulk-load job that inserts every transaction category balance record into its keyed table in one transaction. The source is read-only, and the table is held exclusively during the load.
  - ABTP-BR-294: A reset-and-load job that empties the transaction table and bulk-inserts the initial daily transaction file. The 16-character transaction ID is the primary key.
  - ABTP-BR-295: During the reload, put online access to transactions and to the account-to-card lookup into maintenance mode, for example a feature flag or a maintenance message. Restore access only after the load and the index rebuild are complete.
  - ABTP-BR-296: A non-unique secondary index on the transaction's processed timestamp, built after the bulk load.
  - ABTP-BR-297: The database maintains the timestamp index on every insert, update and delete, with no separate rebuild step.
  - ABTP-BR-298: The extract job removes or overwrites any extract files left by an earlier run before writing, so that each run's output is complete and new.
  - ABTP-BR-299: A scheduled read-only export of the account table to three files in the formats their consumers agree. Two have fixed-length records (107 and 110 bytes) and one has variable-length records of up to 84 bytes.
  - _Requirements: ABTP-REQ-F-252, ABTP-REQ-F-253, ABTP-REQ-F-254, ABTP-REQ-F-255, ABTP-REQ-F-256, ABTP-REQ-F-257, ABTP-REQ-F-258, ABTP-REQ-F-259_
  - _Rules: ABTP-BR-292, ABTP-BR-293, ABTP-BR-294, ABTP-BR-295, ABTP-BR-296, ABTP-BR-297, ABTP-BR-298, ABTP-BR-299_
  - _After: ABTP-C30-T1_
- [ ] ABTP-C30-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C30.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-252, ABTP-REQ-F-253, ABTP-REQ-F-254, ABTP-REQ-F-255, ABTP-REQ-F-256, ABTP-REQ-F-257, ABTP-REQ-F-258, ABTP-REQ-F-259, ABTP-REQ-F-260_
  - _Criteria: ABTP-C30-AC-01, ABTP-C30-AC-02, ABTP-C30-AC-03, ABTP-C30-AC-04, ABTP-C30-AC-05, ABTP-C30-AC-06, ABTP-C30-AC-07, ABTP-C30-AC-08, ABTP-C30-AC-09, ABTP-C30-AC-10_
  - _Golden cases: ABTP-C30-GD-01, ABTP-C30-GD-02_
  - _After: ABTP-C30-T1, ABTP-C30-T2_
- [ ] ABTP-C30-T4 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-252, ABTP-REQ-F-253, ABTP-REQ-F-254, ABTP-REQ-F-255, ABTP-REQ-F-256, ABTP-REQ-F-257, ABTP-REQ-F-258, ABTP-REQ-F-259, ABTP-REQ-F-260_
  - _After: ABTP-C30-T1, ABTP-C30-T2_

## ASG-C06 Read statement data sources safely (draft)

**Order of replacement:** 135 of 144, money, security and audit. Money, security or audit, so last: it touches money, personal data, reporting only; high risk.

- [ ] ASG-C06-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: ASG-BR-038.
  - _Requirements: ASG-REQ-F-036, ASG-REQ-F-037_
  - _Rules: ASG-BR-038_
- [ ] ASG-C06-T2 [api] Build the scheduled job
  - ASG-BR-032: Give the statement job read-only credentials or a read-only data-access interface for transactions, cards, customers and accounts, for example a read-only database role or replica. Writing must be impossible, not just avoided.
  - ASG-BR-033: Each data-access call must report success, not found, end of data or failure in a form the job can act on, such as a result type or exceptions. The two-character status codes are not needed, but the error messages in capability #5 still have to show a return code.
  - ASG-BR-034: Provide a keyed lookup of a customer by customer ID. The legacy truncation of the key to a caller-supplied length goes away when the lookup takes a typed customer ID.
  - ASG-BR-035: Provide a keyed lookup of an account by account ID. The legacy truncation of the key to a caller-supplied length goes away when the lookup takes a typed account ID.
  - ASG-BR-036: Provide ordered, forward-only reads: transactions sorted by card number and then transaction ID, and cards sorted by card number, for example as an ordered query or stream.
  - ASG-BR-037: Customers and accounts need only a lookup by ID, so no scan or iteration operations need to be offered for them.
  - _Requirements: ASG-REQ-N-001, ASG-REQ-F-031, ASG-REQ-F-032, ASG-REQ-F-033, ASG-REQ-F-034, ASG-REQ-F-035_
  - _Rules: ASG-BR-032, ASG-BR-033, ASG-BR-034, ASG-BR-035, ASG-BR-036, ASG-BR-037_
  - _After: ASG-C06-T1_
- [ ] ASG-C06-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ASG-C06.json: 5 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ASG-REQ-N-001, ASG-REQ-F-031, ASG-REQ-F-032, ASG-REQ-F-033, ASG-REQ-F-034, ASG-REQ-F-035, ASG-REQ-F-036, ASG-REQ-F-037_
  - _Criteria: ASG-C06-AC-01, ASG-C06-AC-02, ASG-C06-AC-03, ASG-C06-AC-04, ASG-C06-AC-05, ASG-C06-AC-06, ASG-C06-AC-07, ASG-C06-AC-08, ASG-C06-AC-09, ASG-C06-AC-10_
  - _Golden cases: ASG-C06-GD-01, ASG-C06-GD-02, ASG-C06-GD-03, ASG-C06-GD-04, ASG-C06-GD-05_
  - _After: ASG-C06-T1, ASG-C06-T2_
- [ ] ASG-C06-T4 [compliance] Review the handling of money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ASG-REQ-N-001, ASG-REQ-F-031, ASG-REQ-F-032, ASG-REQ-F-033, ASG-REQ-F-034, ASG-REQ-F-035, ASG-REQ-F-036, ASG-REQ-F-037_
  - _After: ASG-C06-T1, ASG-C06-T2_

## TIRC-C14 Category balance report (draft)

**Order of replacement:** 136 of 144, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk.

- [ ] TIRC-C14-T1 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TIRC-REQ-F-148, TIRC-REQ-F-149, TIRC-REQ-F-150_
  - _Rules: TIRC-BR-147, TIRC-BR-148_
- [ ] TIRC-C14-T2 [api] Build the scheduled job
  - TIRC-BR-146: Before reporting, the job removes the previous category balance report. It then takes a point-in-time snapshot of all category balance records and keeps it as a new version beside the earlier snapshots. The report is built from that snapshot, not from the live balances.
  - _Requirements: TIRC-REQ-F-147_
  - _Rules: TIRC-BR-146_
  - _After: TIRC-C14-T1_
- [ ] TIRC-C14-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C14.json: 1 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-147, TIRC-REQ-F-148, TIRC-REQ-F-149, TIRC-REQ-F-150_
  - _Criteria: TIRC-C14-AC-01, TIRC-C14-AC-02, TIRC-C14-AC-03, TIRC-C14-AC-04, TIRC-C14-AC-05, TIRC-C14-AC-06_
  - _Golden cases: TIRC-C14-GD-01_
  - _After: TIRC-C14-T1, TIRC-C14-T2_
- [ ] TIRC-C14-T4 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: TIRC-REQ-F-147, TIRC-REQ-F-148, TIRC-REQ-F-149, TIRC-REQ-F-150_
  - _After: TIRC-C14-T1, TIRC-C14-T2_

## TIRC-C15 Back up the transaction master (draft)

**Order of replacement:** 137 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk.

- [ ] TIRC-C15-T1 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TIRC-REQ-F-152, TIRC-REQ-F-153_
  - _Rules: TIRC-BR-150_
- [ ] TIRC-C15-T2 [api] Build the scheduled job
  - TIRC-BR-149: A scheduled full export of the transaction store. It reads every transaction while other readers and writers keep working, and writes them in the full transaction record layout to a new, versioned backup that sits beside the earlier versions.
  - _Requirements: TIRC-REQ-F-151_
  - _Rules: TIRC-BR-149_
  - _After: TIRC-C15-T1_
- [ ] TIRC-C15-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 3 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C15.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-151, TIRC-REQ-F-152, TIRC-REQ-F-153_
  - _Criteria: TIRC-C15-AC-01, TIRC-C15-AC-02, TIRC-C15-AC-03_
  - _Golden cases: TIRC-C15-GD-01, TIRC-C15-GD-02_
  - _After: TIRC-C15-T1, TIRC-C15-T2_
- [ ] TIRC-C15-T4 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: TIRC-REQ-F-151, TIRC-REQ-F-152, TIRC-REQ-F-153_
  - _After: TIRC-C15-T1, TIRC-C15-T2_

## TIRC-C16 Extract one day's transactions (draft)

**Order of replacement:** 138 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk.

- [ ] TIRC-C16-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TIRC-REQ-F-154_
  - _Rules: TIRC-BR-151_
- [ ] TIRC-C16-T2 [api] Build the scheduled job
  - TIRC-BR-152: The extract writes a new version of the daily transaction file in the same record structure as the transaction backup, so downstream steps can read it without conversion. That version is published all at once when the step succeeds and discarded when it fails.
  - _Requirements: TIRC-REQ-F-155, TIRC-REQ-F-156_
  - _Rules: TIRC-BR-152_
  - _After: TIRC-C16-T1_
- [ ] TIRC-C16-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C16.json: 2 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-154, TIRC-REQ-F-155, TIRC-REQ-F-156_
  - _Criteria: TIRC-C16-AC-01, TIRC-C16-AC-02, TIRC-C16-AC-03, TIRC-C16-AC-04_
  - _Golden cases: TIRC-C16-GD-01, TIRC-C16-GD-02_
  - _After: TIRC-C16-T1, TIRC-C16-T2_
- [ ] TIRC-C16-T4 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: TIRC-REQ-F-154, TIRC-REQ-F-155, TIRC-REQ-F-156_
  - _After: TIRC-C16-T1, TIRC-C16-T2_

## TIRC-C17 Transaction report for a period (draft)

**Order of replacement:** 139 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, reporting only; high risk.

- [ ] TIRC-C17-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TIRC-REQ-F-158, TIRC-REQ-F-159, TIRC-REQ-F-160_
  - _Rules: TIRC-BR-154, TIRC-BR-155, TIRC-BR-156, TIRC-BR-157_
- [ ] TIRC-C17-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TIRC-REQ-F-162, TIRC-REQ-F-163_
  - _Rules: TIRC-BR-155, TIRC-BR-159, TIRC-BR-160_
- [ ] TIRC-C17-T3 [api] Build the scheduled job
  - TIRC-BR-153: The first step of the report run takes a full point-in-time export of the transaction store into a new, versioned transaction backup in the full transaction record layout. This is the same snapshot the standalone backup job takes, and it can share that job's implementation.
  - TIRC-BR-158: The report step reads the card-ordered transactions for the period. For each one it looks up the card cross-reference by card number and the transaction type and category descriptions by their codes, and it takes the report period from the stored report dates. It writes a new version of the report as printable lines 133 characters wide.
  - _Requirements: TIRC-REQ-F-157, TIRC-REQ-F-161_
  - _Rules: TIRC-BR-153, TIRC-BR-158_
  - _After: TIRC-C17-T1, TIRC-C17-T2_
- [ ] TIRC-C17-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 11 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C17.json: 15 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-157, TIRC-REQ-F-158, TIRC-REQ-F-159, TIRC-REQ-F-160, TIRC-REQ-F-161, TIRC-REQ-F-162, TIRC-REQ-F-163_
  - _Criteria: TIRC-C17-AC-01, TIRC-C17-AC-02, TIRC-C17-AC-03, TIRC-C17-AC-04, TIRC-C17-AC-05, TIRC-C17-AC-06, TIRC-C17-AC-07, TIRC-C17-AC-08, TIRC-C17-AC-09, TIRC-C17-AC-10, TIRC-C17-AC-11_
  - _Golden cases: TIRC-C17-GD-01, TIRC-C17-GD-02, TIRC-C17-GD-03, TIRC-C17-GD-04, TIRC-C17-GD-05, TIRC-C17-GD-06, TIRC-C17-GD-07, TIRC-C17-GD-08, TIRC-C17-GD-09, TIRC-C17-GD-10, TIRC-C17-GD-11, TIRC-C17-GD-12, TIRC-C17-GD-13, TIRC-C17-GD-14, TIRC-C17-GD-15_
  - _After: TIRC-C17-T1, TIRC-C17-T2, TIRC-C17-T3_
- [ ] TIRC-C17-T5 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: TIRC-REQ-F-157, TIRC-REQ-F-158, TIRC-REQ-F-159, TIRC-REQ-F-160, TIRC-REQ-F-161, TIRC-REQ-F-162, TIRC-REQ-F-163_
  - _After: TIRC-C17-T1, TIRC-C17-T2, TIRC-C17-T3_

## SSOU-C04 Deliver a test file to a remote server (draft)

**Order of replacement:** 140 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk.

- [ ] SSOU-C04-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: SSOU-REQ-N-001_
  - _Rules: SSOU-BR-008_
- [ ] SSOU-C04-T2 [api] Build the scheduled job
  - SSOU-BR-007: A scheduled outbound transfer task that connects to the configured host (172.31.21.124) as 'carddemousr' and sends the test file in text mode to /ftpfolder/welcome.txt. The password ('ftpdemo1' in the legacy job) comes from a secrets store, not from the job, and a secure protocol (SFTP or FTPS) should replace plain FTP. The task logs the remote directory listing and the transfer result, and fails visibly if it cannot connect or send.
  - _Requirements: SSOU-REQ-F-007_
  - _Rules: SSOU-BR-007_
  - _After: SSOU-C04-T1_
- [ ] SSOU-C04-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 2 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/SSOU-C04.json: 1 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: SSOU-REQ-F-007, SSOU-REQ-N-001_
  - _Criteria: SSOU-C04-AC-01, SSOU-C04-AC-02_
  - _Golden cases: SSOU-C04-GD-01_
  - _After: SSOU-C04-T1, SSOU-C04-T2_
- [ ] SSOU-C04-T4 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: SSOU-REQ-F-007, SSOU-REQ-N-001_
  - _After: SSOU-C04-T1, SSOU-C04-T2_

## SSOU-C06 Grant card transaction to its security group (draft)

**Order of replacement:** 141 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk.

- [ ] SSOU-C06-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: SSOU-REQ-F-012_
  - _Rules: SSOU-BR-013_
- [ ] SSOU-C06-T2 [api] Build the scheduled job
  - Build the scheduled job: RACFCMDS in the legacy source.
  - _Requirements: SSOU-REQ-F-012_
  - _Rules: SSOU-BR-013_
  - _After: SSOU-C06-T1_
- [ ] SSOU-C06-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 1 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/SSOU-C06.json: 1 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: SSOU-REQ-F-012_
  - _Criteria: SSOU-C06-AC-01_
  - _Golden cases: SSOU-C06-GD-01_
  - _After: SSOU-C06-T1, SSOU-C06-T2_
- [ ] SSOU-C06-T4 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: SSOU-REQ-F-012_
  - _After: SSOU-C06-T1, SSOU-C06-T2_

## UP-C03 Bind DB2 package and plan for CICS-DB2 programs (draft)

**Order of replacement:** 142 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk.

- [ ] UP-C03-T1 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: UP-REQ-F-009_
  - _Rules: UP-BR-008_
- [ ] UP-C03-T2 [api] Build the scheduled job
  - UP-BR-006: A deployment step registers the program's database access (bind or migration of its SQL) in the CARDDEMO collection and schema, replacing the previous registration. It uses cursor-stability isolation with current data and no explain. It runs only when all earlier build steps (precompile, translate, compile, link) succeeded with code 0. Encoding is EBCDIC only while the platform is unchanged.
  - UP-BR-007: A follow-on deployment step refreshes the application-level database access (default plan 'CARDDEMO') over every program registered in the CARDDEMO collection. It replaces the old access but retains existing grants, with cursor-stability isolation and current data. It runs when the package step returned 4 or less, and also when the package step was skipped, because its condition only looks at the package step.
  - _Requirements: UP-REQ-F-007, UP-REQ-F-008_
  - _Rules: UP-BR-006, UP-BR-007_
  - _After: UP-C03-T1_
- [ ] UP-C03-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C03.json: 4 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: UP-REQ-F-007, UP-REQ-F-008, UP-REQ-F-009_
  - _Criteria: UP-C03-AC-01, UP-C03-AC-02, UP-C03-AC-03, UP-C03-AC-04, UP-C03-AC-05_
  - _Golden cases: UP-C03-GD-01, UP-C03-GD-02, UP-C03-GD-03, UP-C03-GD-04_
  - _After: UP-C03-T1, UP-C03-T2_
- [ ] UP-C03-T4 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: UP-REQ-F-007, UP-REQ-F-008, UP-REQ-F-009_
  - _After: UP-C03-T1, UP-C03-T2_

## USPM-C10 Set up the keyed user security file for sign-on (draft)

**Order of replacement:** 143 of 144, money, security and audit. Money, security or audit, so last: it touches personal data, security, record updates; high risk.

- [ ] USPM-C10-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-073, USPM-REQ-F-074_
  - _Rules: USPM-BR-078, USPM-BR-079_
- [ ] USPM-C10-T2 [api] Build the service
  - USPM-BR-077: Seed the user store from a versioned seed data set (migration or fixture) that is rebuilt from scratch on each run and applied all-or-nothing, so a failed load leaves no partial set.
  - _Requirements: USPM-REQ-N-001_
  - _Rules: USPM-BR-077_
  - _After: USPM-C10-T1_
- [ ] USPM-C10-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C10.json: 3 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-N-001, USPM-REQ-F-073, USPM-REQ-F-074_
  - _Criteria: USPM-C10-AC-01, USPM-C10-AC-02, USPM-C10-AC-03, USPM-C10-AC-04_
  - _Golden cases: USPM-C10-GD-01, USPM-C10-GD-02, USPM-C10-GD-03_
  - _After: USPM-C10-T1, USPM-C10-T2_
- [ ] USPM-C10-T4 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-N-001, USPM-REQ-F-073, USPM-REQ-F-074_
  - _After: USPM-C10-T1, USPM-C10-T2_

## USPM-C11 Seed the sequential and relative user security files (draft)

**Order of replacement:** 144 of 144, money, security and audit. Money, security or audit, so last: it touches personal data, security, record updates; high risk.

- [ ] USPM-C11-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-075, USPM-REQ-F-076, USPM-REQ-F-077_
  - _Rules: USPM-BR-080, USPM-BR-081, USPM-BR-082_
- [ ] USPM-C11-T2 [api] Build the scheduled job
  - USPM-BR-083: A seed step that empties the relative-record user store and loads every seed user into it, run regardless of earlier steps' outcome; if the modern design needs no separate store, it becomes a no-op on the single user store.
  - USPM-BR-084: A seed step that empties the entry-sequenced user store and loads every seed user into it in seed order, run regardless of earlier steps' outcome; if the modern design needs no separate store, it becomes a no-op on the single user store.
  - _Requirements: USPM-REQ-N-002, USPM-REQ-N-003_
  - _Rules: USPM-BR-083, USPM-BR-084_
  - _After: USPM-C11-T1_
- [ ] USPM-C11-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C11.json: 3 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-075, USPM-REQ-F-076, USPM-REQ-F-077, USPM-REQ-N-002, USPM-REQ-N-003_
  - _Criteria: USPM-C11-AC-01, USPM-C11-AC-02, USPM-C11-AC-03, USPM-C11-AC-04, USPM-C11-AC-05, USPM-C11-AC-06_
  - _Golden cases: USPM-C11-GD-01, USPM-C11-GD-02, USPM-C11-GD-03_
  - _After: USPM-C11-T1, USPM-C11-T2_
- [ ] USPM-C11-T4 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-075, USPM-REQ-F-076, USPM-REQ-F-077, USPM-REQ-N-002, USPM-REQ-N-003_
  - _After: USPM-C11-T1, USPM-C11-T2_
