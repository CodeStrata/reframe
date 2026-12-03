# Implementation plan: Detect changes and control the update flow (ABTP-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 84 of 144, money, security and audit. Money, security or audit, so last: it touches money, personal data; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. ABTP-C13-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-106, ABTP-REQ-F-107, ABTP-REQ-F-108, ABTP-REQ-F-109, ABTP-REQ-F-110_
- [ ] 2. ABTP-C13-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-106, ABTP-REQ-F-107, ABTP-REQ-F-108_
  - _Rules: ABTP-BR-129, ABTP-BR-130, ABTP-BR-131_
  - _After: ABTP-C13-T1_
- [ ] 3. ABTP-C13-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-110_
  - _Rules: ABTP-BR-133, ABTP-BR-134_
  - _After: ABTP-C13-T1_
- [ ] 4. ABTP-C13-T4 [api] Build the services behind the screens
  - ABTP-BR-132: Keep the change state (not validated / validated awaiting confirmation / saved) with the operator's edit session; when it is 'validated awaiting confirmation' or 'saved', a resubmission clears the field error flags and skips field validation instead of running it again.
  - _Requirements: ABTP-REQ-F-109_
  - _Rules: ABTP-BR-132_
  - _After: ABTP-C13-T1, ABTP-C13-T2, ABTP-C13-T3_
- [ ] 5. ABTP-C13-T5 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - message "Fix these fields"
  - button "Review changes"
  - dialog "Save these changes?"
  - _Requirements: ABTP-REQ-F-109, ABTP-REQ-F-110_
  - _Rules: ABTP-BR-132, ABTP-BR-133, ABTP-BR-134_
  - _After: ABTP-C13-T2, ABTP-C13-T3, ABTP-C13-T4_
- [ ] 6. ABTP-C13-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C13.json: 8 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-106, ABTP-REQ-F-107, ABTP-REQ-F-108, ABTP-REQ-F-109, ABTP-REQ-F-110_
  - _Criteria: ABTP-C13-AC-01, ABTP-C13-AC-02, ABTP-C13-AC-03, ABTP-C13-AC-04, ABTP-C13-AC-05, ABTP-C13-AC-06_
  - _Golden cases: ABTP-C13-GD-01, ABTP-C13-GD-02, ABTP-C13-GD-03, ABTP-C13-GD-04, ABTP-C13-GD-05, ABTP-C13-GD-06, ABTP-C13-GD-07, ABTP-C13-GD-08_
  - _After: ABTP-C13-T1, ABTP-C13-T2, ABTP-C13-T3, ABTP-C13-T4, ABTP-C13-T5_
- [ ] 7. ABTP-C13-T7 [compliance] Review the handling of money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-106, ABTP-REQ-F-107, ABTP-REQ-F-108, ABTP-REQ-F-109, ABTP-REQ-F-110_
  - _After: ABTP-C13-T1, ABTP-C13-T2, ABTP-C13-T3, ABTP-C13-T4, ABTP-C13-T5_
