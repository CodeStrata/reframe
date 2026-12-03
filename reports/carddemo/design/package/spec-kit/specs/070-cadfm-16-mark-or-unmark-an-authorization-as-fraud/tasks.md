# Tasks: Mark or unmark an authorization as fraud (CADFM-C16)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 36 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, personal data, record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CADFM-C16-T1 [data] Model the data the capability reads and writes. Requirements: CADFM-REQ-F-124, CADFM-REQ-F-125, CADFM-REQ-F-126, CADFM-REQ-F-127, CADFM-REQ-F-128.
  - Stored records (file records, tables or entities): AUTHFRDS (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.
- [ ] CADFM-C16-T2 [business-rules] Implement the business rules. Requirements: CADFM-REQ-F-124, CADFM-REQ-F-125. Rules: CADFM-BR-124, CADFM-BR-125, CADFM-BR-126. After: CADFM-C16-T1.
  - Keep each business rule exactly as specified.
- [ ] CADFM-C16-T3 [business-rules] Implement error handling and messages. Requirements: CADFM-REQ-F-126, CADFM-REQ-F-127, CADFM-REQ-F-128. Rules: CADFM-BR-127, CADFM-BR-128, CADFM-BR-129, CADFM-BR-130, CADFM-BR-131, CADFM-BR-132. After: CADFM-C16-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CADFM-C16-T4 [api] Build the services behind the screens. Requirements: CADFM-REQ-F-124, CADFM-REQ-F-125, CADFM-REQ-F-126, CADFM-REQ-F-127, CADFM-REQ-F-128. Rules: CADFM-BR-124, CADFM-BR-125, CADFM-BR-126, CADFM-BR-127, CADFM-BR-128, CADFM-BR-129, CADFM-BR-130, CADFM-BR-131, CADFM-BR-132. After: CADFM-C16-T1, CADFM-C16-T2, CADFM-C16-T3.
  - Expose the rules as the service the screens call.
- [ ] CADFM-C16-T5 [ui-modernization] Build the screen Authorization details (S-AUTH-DETAIL). Requirements: CADFM-REQ-F-124, CADFM-REQ-F-125, CADFM-REQ-F-126, CADFM-REQ-F-127, CADFM-REQ-F-128. Rules: CADFM-BR-124, CADFM-BR-125, CADFM-BR-126, CADFM-BR-127, CADFM-BR-128, CADFM-BR-129, CADFM-BR-130, CADFM-BR-131, CADFM-BR-132. After: CADFM-C16-T2, CADFM-C16-T3, CADFM-C16-T4.
  - To the prototype: ui-reference/index.html#/S-AUTH-DETAIL.
  - button "Mark as fraud / Remove fraud mark"
  - dialog "Confirm fraud change"
  - message "Fraud change result"
- [ ] CADFM-C16-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CADFM-REQ-F-124, CADFM-REQ-F-125, CADFM-REQ-F-126, CADFM-REQ-F-127, CADFM-REQ-F-128. Criteria: CADFM-C16-AC-01, CADFM-C16-AC-02, CADFM-C16-AC-03, CADFM-C16-AC-04, CADFM-C16-AC-05, CADFM-C16-AC-06, CADFM-C16-AC-07, CADFM-C16-AC-08. Golden cases: CADFM-C16-GD-01, CADFM-C16-GD-02, CADFM-C16-GD-03, CADFM-C16-GD-04, CADFM-C16-GD-05, CADFM-C16-GD-06, CADFM-C16-GD-07, CADFM-C16-GD-08, CADFM-C16-GD-09. After: CADFM-C16-T1, CADFM-C16-T2, CADFM-C16-T3, CADFM-C16-T4, CADFM-C16-T5.
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C16.json: 9 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CADFM-C16-T7 [compliance] Review the handling of card data, personal data. Requirements: CADFM-REQ-F-124, CADFM-REQ-F-125, CADFM-REQ-F-126, CADFM-REQ-F-127, CADFM-REQ-F-128. After: CADFM-C16-T1, CADFM-C16-T2, CADFM-C16-T3, CADFM-C16-T4, CADFM-C16-T5.
  - Check storage, logs, screens and audit against the rules.
