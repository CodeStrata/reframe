# Tasks: Select a row action and edit a description (TTRDM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 49 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] TTRDM-C04-T1 [data] Model the data the capability reads and writes. Requirements: TTRDM-REQ-F-033, TTRDM-REQ-F-034, TTRDM-REQ-F-035, TTRDM-REQ-F-036, TTRDM-REQ-F-037, TTRDM-REQ-F-038, TTRDM-REQ-F-039, TTRDM-REQ-F-040, TTRDM-REQ-F-041, TTRDM-REQ-F-042.
  - Stored records (file records, tables or entities): TRANSACTION_TYPE (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSDB2RPY, CSDB2RWY, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
- [ ] TTRDM-C04-T2 [business-rules] Implement the business rules. Requirements: TTRDM-REQ-F-033, TTRDM-REQ-F-034, TTRDM-REQ-F-035, TTRDM-REQ-F-036, TTRDM-REQ-F-037, TTRDM-REQ-F-038, TTRDM-REQ-F-039, TTRDM-REQ-F-040. Rules: TTRDM-BR-039, TTRDM-BR-040, TTRDM-BR-041, TTRDM-BR-042, TTRDM-BR-043, TTRDM-BR-044, TTRDM-BR-045, TTRDM-BR-046, TTRDM-BR-047, TTRDM-BR-048, TTRDM-BR-049. After: TTRDM-C04-T1.
  - Keep each business rule exactly as specified.
- [ ] TTRDM-C04-T3 [business-rules] Implement error handling and messages. Requirements: TTRDM-REQ-F-041, TTRDM-REQ-F-042. Rules: TTRDM-BR-050, TTRDM-BR-051, TTRDM-BR-052. After: TTRDM-C04-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] TTRDM-C04-T4 [api] Build the services behind the screens. Requirements: TTRDM-REQ-F-033, TTRDM-REQ-F-034, TTRDM-REQ-F-035, TTRDM-REQ-F-036, TTRDM-REQ-F-037, TTRDM-REQ-F-038, TTRDM-REQ-F-039, TTRDM-REQ-F-040, TTRDM-REQ-F-041, TTRDM-REQ-F-042. Rules: TTRDM-BR-039, TTRDM-BR-040, TTRDM-BR-041, TTRDM-BR-042, TTRDM-BR-043, TTRDM-BR-044, TTRDM-BR-045, TTRDM-BR-046, TTRDM-BR-047, TTRDM-BR-048, TTRDM-BR-049, TTRDM-BR-050, TTRDM-BR-051, TTRDM-BR-052. After: TTRDM-C04-T1, TTRDM-C04-T2, TTRDM-C04-T3.
  - Expose the rules as the service the screens call.
- [ ] TTRDM-C04-T5 [ui-modernization] Build the screen Transaction types (S-TRANTYPE-LIST). Requirements: TTRDM-REQ-F-033, TTRDM-REQ-F-034, TTRDM-REQ-F-035, TTRDM-REQ-F-036, TTRDM-REQ-F-037, TTRDM-REQ-F-038, TTRDM-REQ-F-039, TTRDM-REQ-F-040, TTRDM-REQ-F-041, TTRDM-REQ-F-042. Rules: TTRDM-BR-039, TTRDM-BR-040, TTRDM-BR-041, TTRDM-BR-042, TTRDM-BR-043, TTRDM-BR-044, TTRDM-BR-045, TTRDM-BR-046, TTRDM-BR-047, TTRDM-BR-048, TTRDM-BR-049, TTRDM-BR-050, TTRDM-BR-051, TTRDM-BR-052. After: TTRDM-C04-T2, TTRDM-C04-T3, TTRDM-C04-T4.
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-LIST.
  - button "Apply filters": On a filter error the message says what to fix; the current page is re-read only when neither filter was rejected.
  - table "Transaction types"
  - display "Description"
  - button "Edit": Row actions replace typed U/D codes, so an invalid code ('Action code selected is invalid') or several actions ('Please select only 1 action') cannot be entered; starting an action on another row cancels the pending one.
  - text "New description": Required: 'Transaction Desc must be supplied.'; letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.'; must differ from the stored description ignoring case and surrounding spaces: 'No change detected with respect to database values.' Shown under the field; first failing check only.
- [ ] TTRDM-C04-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: TTRDM-REQ-F-033, TTRDM-REQ-F-034, TTRDM-REQ-F-035, TTRDM-REQ-F-036, TTRDM-REQ-F-037, TTRDM-REQ-F-038, TTRDM-REQ-F-039, TTRDM-REQ-F-040, TTRDM-REQ-F-041, TTRDM-REQ-F-042. Criteria: TTRDM-C04-AC-01, TTRDM-C04-AC-02, TTRDM-C04-AC-03, TTRDM-C04-AC-04, TTRDM-C04-AC-05, TTRDM-C04-AC-06, TTRDM-C04-AC-07, TTRDM-C04-AC-08, TTRDM-C04-AC-09, TTRDM-C04-AC-10, TTRDM-C04-AC-11, TTRDM-C04-AC-12, TTRDM-C04-AC-13, TTRDM-C04-AC-14, TTRDM-C04-AC-15, TTRDM-C04-AC-16, TTRDM-C04-AC-17. Golden cases: TTRDM-C04-GD-01, TTRDM-C04-GD-02, TTRDM-C04-GD-03, TTRDM-C04-GD-04, TTRDM-C04-GD-05, TTRDM-C04-GD-06, TTRDM-C04-GD-07, TTRDM-C04-GD-08, TTRDM-C04-GD-09, TTRDM-C04-GD-10, TTRDM-C04-GD-11, TTRDM-C04-GD-12, TTRDM-C04-GD-13, TTRDM-C04-GD-14, TTRDM-C04-GD-15, TTRDM-C04-GD-16, TTRDM-C04-GD-17, TTRDM-C04-GD-18, TTRDM-C04-GD-19. After: TTRDM-C04-T1, TTRDM-C04-T2, TTRDM-C04-T3, TTRDM-C04-T4, TTRDM-C04-T5.
  - 17 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C04.json: 19 cases, 13 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
