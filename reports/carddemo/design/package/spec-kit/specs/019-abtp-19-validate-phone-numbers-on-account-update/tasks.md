# Tasks: Validate phone numbers on account update (ABTP-C19)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 26 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-EDIT.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] ABTP-C19-T1 [data] Model the data the capability reads and writes. Requirements: ABTP-REQ-F-157, ABTP-REQ-F-158, ABTP-REQ-F-159, ABTP-REQ-F-160, ABTP-REQ-F-161, ABTP-REQ-F-162, ABTP-REQ-F-163, ABTP-REQ-F-164, ABTP-REQ-F-165.
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
- [ ] ABTP-C19-T2 [business-rules] Implement the business rules. Requirements: ABTP-REQ-F-157, ABTP-REQ-F-158, ABTP-REQ-F-159, ABTP-REQ-F-160, ABTP-REQ-F-161, ABTP-REQ-F-162, ABTP-REQ-F-163, ABTP-REQ-F-164, ABTP-REQ-F-165. Rules: ABTP-BR-181, ABTP-BR-182, ABTP-BR-183, ABTP-BR-184, ABTP-BR-185, ABTP-BR-186, ABTP-BR-187, ABTP-BR-188. After: ABTP-C19-T1.
  - Keep each business rule exactly as specified.
- [ ] ABTP-C19-T3 [api] Build the services behind the screens. Requirements: ABTP-REQ-F-157, ABTP-REQ-F-158, ABTP-REQ-F-159, ABTP-REQ-F-160, ABTP-REQ-F-161, ABTP-REQ-F-162, ABTP-REQ-F-163, ABTP-REQ-F-164, ABTP-REQ-F-165. Rules: ABTP-BR-181, ABTP-BR-182, ABTP-BR-183, ABTP-BR-184, ABTP-BR-185, ABTP-BR-186, ABTP-BR-187, ABTP-BR-188. After: ABTP-C19-T1, ABTP-C19-T2.
  - Expose the rules as the service the screens call.
- [ ] ABTP-C19-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT). Requirements: ABTP-REQ-F-157, ABTP-REQ-F-158, ABTP-REQ-F-159, ABTP-REQ-F-160, ABTP-REQ-F-161, ABTP-REQ-F-162, ABTP-REQ-F-163, ABTP-REQ-F-164, ABTP-REQ-F-165. Rules: ABTP-BR-181, ABTP-BR-182, ABTP-BR-183, ABTP-BR-184, ABTP-BR-185, ABTP-BR-186, ABTP-BR-187, ABTP-BR-188. After: ABTP-C19-T2, ABTP-C19-T3.
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - text "Phone 1 (optional)": Optional: accepted blank when area code and prefix are empty. Otherwise each part is checked: 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero'. The part in error is highlighted.
  - text "Phone 2 (optional)": The same checks as Phone 1, with messages naming Phone Number 2 (e.g. 'Phone Number 2: Area code must be supplied.').
- [ ] ABTP-C19-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: ABTP-REQ-F-157, ABTP-REQ-F-158, ABTP-REQ-F-159, ABTP-REQ-F-160, ABTP-REQ-F-161, ABTP-REQ-F-162, ABTP-REQ-F-163, ABTP-REQ-F-164, ABTP-REQ-F-165. Criteria: ABTP-C19-AC-01, ABTP-C19-AC-02, ABTP-C19-AC-03, ABTP-C19-AC-04, ABTP-C19-AC-05, ABTP-C19-AC-06, ABTP-C19-AC-07, ABTP-C19-AC-08, ABTP-C19-AC-09. Golden cases: ABTP-C19-GD-01, ABTP-C19-GD-02, ABTP-C19-GD-03, ABTP-C19-GD-04, ABTP-C19-GD-05, ABTP-C19-GD-06, ABTP-C19-GD-07, ABTP-C19-GD-08, ABTP-C19-GD-09. After: ABTP-C19-T1, ABTP-C19-T2, ABTP-C19-T3, ABTP-C19-T4.
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C19.json: 9 cases, 9 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] ABTP-C19-T6 [compliance] Review the handling of personal data. Requirements: ABTP-REQ-F-157, ABTP-REQ-F-158, ABTP-REQ-F-159, ABTP-REQ-F-160, ABTP-REQ-F-161, ABTP-REQ-F-162, ABTP-REQ-F-163, ABTP-REQ-F-164, ABTP-REQ-F-165. After: ABTP-C19-T1, ABTP-C19-T2, ABTP-C19-T3, ABTP-C19-T4.
  - Check storage, logs, screens and audit against the rules.
