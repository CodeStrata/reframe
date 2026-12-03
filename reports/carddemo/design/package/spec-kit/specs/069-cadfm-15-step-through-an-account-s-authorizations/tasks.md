# Tasks: Step through an account's authorizations (CADFM-C15)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 35 of 144, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CADFM-C15-T1 [data] Model the data the capability reads and writes. Requirements: CADFM-REQ-F-121, CADFM-REQ-F-122, CADFM-REQ-F-123.
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.
- [ ] CADFM-C15-T2 [business-rules] Implement error handling and messages. Requirements: CADFM-REQ-F-123. Rules: CADFM-BR-123. After: CADFM-C15-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CADFM-C15-T3 [api] Build the services behind the screens. Requirements: CADFM-REQ-F-123. Rules: CADFM-BR-123. After: CADFM-C15-T1, CADFM-C15-T2.
  - Expose the rules as the service the screens call.
- [ ] CADFM-C15-T4 [ui-modernization] Build the screen Authorization details (S-AUTH-DETAIL). Requirements: CADFM-REQ-F-121, CADFM-REQ-F-122, CADFM-REQ-F-123. Rules: CADFM-BR-121, CADFM-BR-122, CADFM-BR-123. After: CADFM-C15-T2, CADFM-C15-T3.
  - To the prototype: ui-reference/index.html#/S-AUTH-DETAIL.
  - message "Status message": Unsupported key (anything other than Refresh, Back, Mark/Remove fraud or Next authorization): the selected authorization is reloaded, the invalid-key message is shown and the screen redisplayed. No account or no authorization selected: details stay blank and nothing is read. Read errors: ' System error while reading Auth Summary: Code:<code>', ' System error while reading Auth Details: Code:<code>', ' System error while reading next Auth: Code:<code>'.
  - button "Next authorization": When there is none: 'Already at the last Authorization...' and the current authorization stays shown
- [ ] CADFM-C15-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CADFM-REQ-F-121, CADFM-REQ-F-122, CADFM-REQ-F-123. Criteria: CADFM-C15-AC-01. Golden cases: CADFM-C15-GD-01, CADFM-C15-GD-02, CADFM-C15-GD-03. After: CADFM-C15-T1, CADFM-C15-T2, CADFM-C15-T3, CADFM-C15-T4.
  - 1 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C15.json: 3 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CADFM-C15-T6 [compliance] Review the handling of card data. Requirements: CADFM-REQ-F-121, CADFM-REQ-F-122, CADFM-REQ-F-123. After: CADFM-C15-T1, CADFM-C15-T2, CADFM-C15-T3, CADFM-C15-T4.
  - Check storage, logs, screens and audit against the rules.
