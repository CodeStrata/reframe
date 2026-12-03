# Tasks: Detect changes and control the update flow (ABTP-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 84 of 144, money, security and audit. Money, security or audit, so last: it touches money, personal data; high risk. Follows Export account master extracts: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] ABTP-C13-T1 [data] Model the data the capability reads and writes. Requirements: ABTP-REQ-F-106, ABTP-REQ-F-107, ABTP-REQ-F-108, ABTP-REQ-F-109, ABTP-REQ-F-110.
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
- [ ] ABTP-C13-T2 [business-rules] Implement the business rules. Requirements: ABTP-REQ-F-106, ABTP-REQ-F-107, ABTP-REQ-F-108. Rules: ABTP-BR-129, ABTP-BR-130, ABTP-BR-131. After: ABTP-C13-T1.
  - Keep each business rule exactly as specified.
- [ ] ABTP-C13-T3 [business-rules] Implement error handling and messages. Requirements: ABTP-REQ-F-110. Rules: ABTP-BR-133, ABTP-BR-134. After: ABTP-C13-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] ABTP-C13-T4 [api] Build the services behind the screens. Requirements: ABTP-REQ-F-109. Rules: ABTP-BR-132. After: ABTP-C13-T1, ABTP-C13-T2, ABTP-C13-T3.
  - ABTP-BR-132: Keep the change state (not validated / validated awaiting confirmation / saved) with the operator's edit session; when it is 'validated awaiting confirmation' or 'saved', a resubmission clears the field error flags and skips field validation instead of running it again.
- [ ] ABTP-C13-T5 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT). Requirements: ABTP-REQ-F-109, ABTP-REQ-F-110. Rules: ABTP-BR-132, ABTP-BR-133, ABTP-BR-134. After: ABTP-C13-T2, ABTP-C13-T3, ABTP-C13-T4.
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - message "Fix these fields"
  - button "Review changes"
  - dialog "Save these changes?"
- [ ] ABTP-C13-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: ABTP-REQ-F-106, ABTP-REQ-F-107, ABTP-REQ-F-108, ABTP-REQ-F-109, ABTP-REQ-F-110. Criteria: ABTP-C13-AC-01, ABTP-C13-AC-02, ABTP-C13-AC-03, ABTP-C13-AC-04, ABTP-C13-AC-05, ABTP-C13-AC-06. Golden cases: ABTP-C13-GD-01, ABTP-C13-GD-02, ABTP-C13-GD-03, ABTP-C13-GD-04, ABTP-C13-GD-05, ABTP-C13-GD-06, ABTP-C13-GD-07, ABTP-C13-GD-08. After: ABTP-C13-T1, ABTP-C13-T2, ABTP-C13-T3, ABTP-C13-T4, ABTP-C13-T5.
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C13.json: 8 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] ABTP-C13-T7 [compliance] Review the handling of money, personal data. Requirements: ABTP-REQ-F-106, ABTP-REQ-F-107, ABTP-REQ-F-108, ABTP-REQ-F-109, ABTP-REQ-F-110. After: ABTP-C13-T1, ABTP-C13-T2, ABTP-C13-T3, ABTP-C13-T4, ABTP-C13-T5.
  - Check storage, logs, screens and audit against the rules.
