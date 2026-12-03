# Implementation plan: Mark or clear fraud on an authorization (CADFM-C14)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 34 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.

- [ ] 1. CADFM-C14-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.
  - _Requirements: CADFM-REQ-F-114, CADFM-REQ-F-115, CADFM-REQ-F-116, CADFM-REQ-F-117, CADFM-REQ-F-118, CADFM-REQ-F-119, CADFM-REQ-F-120_
- [ ] 2. CADFM-C14-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CADFM-REQ-F-114, CADFM-REQ-F-115, CADFM-REQ-F-116, CADFM-REQ-F-118, CADFM-REQ-F-117_
  - _Rules: CADFM-BR-116, CADFM-BR-117, CADFM-BR-118, CADFM-BR-119_
  - _After: CADFM-C14-T1_
- [ ] 3. CADFM-C14-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CADFM-REQ-F-119, CADFM-REQ-F-120_
  - _Rules: CADFM-BR-120_
  - _After: CADFM-C14-T1_
- [ ] 4. CADFM-C14-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CADFM-REQ-F-114, CADFM-REQ-F-115, CADFM-REQ-F-116, CADFM-REQ-F-117, CADFM-REQ-F-118, CADFM-REQ-F-119, CADFM-REQ-F-120_
  - _Rules: CADFM-BR-116, CADFM-BR-117, CADFM-BR-118, CADFM-BR-119, CADFM-BR-120_
  - _After: CADFM-C14-T1, CADFM-C14-T2, CADFM-C14-T3_
- [ ] 5. CADFM-C14-T5 [ui-modernization] Build the screen Authorization details (S-AUTH-DETAIL)
  - To the prototype: ui-reference/index.html#/S-AUTH-DETAIL.
  - button "Mark as fraud / Remove fraud mark"
  - dialog "Confirm fraud change"
  - message "Fraud change result"
  - _Requirements: CADFM-REQ-F-114, CADFM-REQ-F-115, CADFM-REQ-F-116, CADFM-REQ-F-117, CADFM-REQ-F-118, CADFM-REQ-F-119, CADFM-REQ-F-120_
  - _Rules: CADFM-BR-116, CADFM-BR-117, CADFM-BR-118, CADFM-BR-119, CADFM-BR-120_
  - _After: CADFM-C14-T2, CADFM-C14-T3, CADFM-C14-T4_
- [ ] 6. CADFM-C14-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C14.json: 12 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CADFM-REQ-F-114, CADFM-REQ-F-115, CADFM-REQ-F-116, CADFM-REQ-F-117, CADFM-REQ-F-118, CADFM-REQ-F-119, CADFM-REQ-F-120_
  - _Criteria: CADFM-C14-AC-01, CADFM-C14-AC-02, CADFM-C14-AC-03, CADFM-C14-AC-04, CADFM-C14-AC-05, CADFM-C14-AC-06, CADFM-C14-AC-07, CADFM-C14-AC-08, CADFM-C14-AC-09_
  - _Golden cases: CADFM-C14-GD-01, CADFM-C14-GD-02, CADFM-C14-GD-03, CADFM-C14-GD-04, CADFM-C14-GD-05, CADFM-C14-GD-06, CADFM-C14-GD-07, CADFM-C14-GD-08, CADFM-C14-GD-09, CADFM-C14-GD-10, CADFM-C14-GD-11, CADFM-C14-GD-12_
  - _After: CADFM-C14-T1, CADFM-C14-T2, CADFM-C14-T3, CADFM-C14-T4, CADFM-C14-T5_
- [ ] 7. CADFM-C14-T7 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CADFM-REQ-F-114, CADFM-REQ-F-115, CADFM-REQ-F-116, CADFM-REQ-F-117, CADFM-REQ-F-118, CADFM-REQ-F-119, CADFM-REQ-F-120_
  - _After: CADFM-C14-T1, CADFM-C14-T2, CADFM-C14-T3, CADFM-C14-T4, CADFM-C14-T5_
