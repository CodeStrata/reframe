# Tasks: Validate customer date of birth (ABTP-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 21 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] ABTP-C05-T1 [data] Model the data the capability reads and writes. Requirements: ABTP-REQ-F-050.
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
- [ ] ABTP-C05-T2 [business-rules] Implement the business rules. Requirements: ABTP-REQ-F-050. Rules: ABTP-BR-059, ABTP-BR-060. After: ABTP-C05-T1.
  - Keep each business rule exactly as specified.
- [ ] ABTP-C05-T3 [api] Build the services behind the screens. Requirements: ABTP-REQ-F-050. Rules: ABTP-BR-059, ABTP-BR-060. After: ABTP-C05-T1, ABTP-C05-T2.
  - Expose the rules as the service the screens call.
- [ ] ABTP-C05-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT). Requirements: ABTP-REQ-F-050. Rules: ABTP-BR-059, ABTP-BR-060. After: ABTP-C05-T2, ABTP-C05-T3.
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - date "Date of birth": The same calendar-date checks as Open date, with messages naming Date of Birth (e.g. 'Date of Birth : Year must be supplied.', 'Date of Birth:Not a leap year.Cannot have 29 days in this month.'). Must be earlier than today, otherwise day, month and year are flagged: the date cannot be in the future.
- [ ] ABTP-C05-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: ABTP-REQ-F-050. Criteria: ABTP-C05-AC-01, ABTP-C05-AC-02. Golden cases: ABTP-C05-GD-01, ABTP-C05-GD-02. After: ABTP-C05-T1, ABTP-C05-T2, ABTP-C05-T3, ABTP-C05-T4.
  - 2 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C05.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] ABTP-C05-T6 [compliance] Review the handling of personal data. Requirements: ABTP-REQ-F-050. After: ABTP-C05-T1, ABTP-C05-T2, ABTP-C05-T3, ABTP-C05-T4.
  - Check storage, logs, screens and audit against the rules.
