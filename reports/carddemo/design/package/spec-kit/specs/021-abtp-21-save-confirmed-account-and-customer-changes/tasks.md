# Tasks: Save confirmed account and customer changes (ABTP-C21)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 28 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data, record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-EDIT.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] ABTP-C21-T1 [data] Model the data the capability reads and writes. Requirements: ABTP-REQ-F-172, ABTP-REQ-F-173, ABTP-REQ-F-174, ABTP-REQ-F-175, ABTP-REQ-F-176, ABTP-REQ-F-177, ABTP-REQ-F-178, ABTP-REQ-F-179.
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
- [ ] ABTP-C21-T2 [business-rules] Implement the business rules. Requirements: ABTP-REQ-F-172, ABTP-REQ-F-179. Rules: ABTP-BR-195, ABTP-BR-203. After: ABTP-C21-T1.
  - Keep each business rule exactly as specified.
- [ ] ABTP-C21-T3 [business-rules] Implement error handling and messages. Requirements: ABTP-REQ-F-173, ABTP-REQ-F-174, ABTP-REQ-F-175, ABTP-REQ-F-176, ABTP-REQ-F-177, ABTP-REQ-F-178. Rules: ABTP-BR-196, ABTP-BR-197, ABTP-BR-198, ABTP-BR-199, ABTP-BR-200, ABTP-BR-201, ABTP-BR-202. After: ABTP-C21-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] ABTP-C21-T4 [api] Build the services behind the screens. Requirements: ABTP-REQ-F-172, ABTP-REQ-F-173, ABTP-REQ-F-174, ABTP-REQ-F-175, ABTP-REQ-F-176, ABTP-REQ-F-177, ABTP-REQ-F-178, ABTP-REQ-F-179. Rules: ABTP-BR-195, ABTP-BR-196, ABTP-BR-197, ABTP-BR-198, ABTP-BR-199, ABTP-BR-200, ABTP-BR-201, ABTP-BR-202, ABTP-BR-203. After: ABTP-C21-T1, ABTP-C21-T2, ABTP-C21-T3.
  - Expose the rules as the service the screens call.
- [ ] ABTP-C21-T5 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT). Requirements: ABTP-REQ-F-173, ABTP-REQ-F-174, ABTP-REQ-F-175. Rules: ABTP-BR-196, ABTP-BR-197, ABTP-BR-198, ABTP-BR-199. After: ABTP-C21-T2, ABTP-C21-T3, ABTP-C21-T4.
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - button "Save changes"
  - message "Save result"
- [ ] ABTP-C21-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: ABTP-REQ-F-172, ABTP-REQ-F-173, ABTP-REQ-F-174, ABTP-REQ-F-175, ABTP-REQ-F-176, ABTP-REQ-F-177, ABTP-REQ-F-178, ABTP-REQ-F-179. Criteria: ABTP-C21-AC-01, ABTP-C21-AC-02, ABTP-C21-AC-03, ABTP-C21-AC-04, ABTP-C21-AC-05, ABTP-C21-AC-06, ABTP-C21-AC-07, ABTP-C21-AC-08. Golden cases: ABTP-C21-GD-01, ABTP-C21-GD-02, ABTP-C21-GD-03, ABTP-C21-GD-04, ABTP-C21-GD-05, ABTP-C21-GD-06, ABTP-C21-GD-07, ABTP-C21-GD-08, ABTP-C21-GD-09, ABTP-C21-GD-10, ABTP-C21-GD-11, ABTP-C21-GD-12, ABTP-C21-GD-13, ABTP-C21-GD-14. After: ABTP-C21-T1, ABTP-C21-T2, ABTP-C21-T3, ABTP-C21-T4, ABTP-C21-T5.
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C21.json: 14 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] ABTP-C21-T7 [compliance] Review the handling of personal data. Requirements: ABTP-REQ-F-172, ABTP-REQ-F-173, ABTP-REQ-F-174, ABTP-REQ-F-175, ABTP-REQ-F-176, ABTP-REQ-F-177, ABTP-REQ-F-178, ABTP-REQ-F-179. After: ABTP-C21-T1, ABTP-C21-T2, ABTP-C21-T3, ABTP-C21-T4, ABTP-C21-T5.
  - Check storage, logs, screens and audit against the rules.
