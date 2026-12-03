# Implementation plan: Record each authorization as pending (CADFM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 33 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk. Follows Validate customer date of birth: they share CVACT01Y, CVACT03Y, CVCUS01Y.

- [ ] 1. CADFM-C10-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
  - _Requirements: CADFM-REQ-F-070, CADFM-REQ-F-071, CADFM-REQ-F-072, CADFM-REQ-N-002, CADFM-REQ-F-073_
- [ ] 2. CADFM-C10-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CADFM-REQ-F-070, CADFM-REQ-F-071, CADFM-REQ-F-072_
  - _Rules: CADFM-BR-068, CADFM-BR-069_
  - _After: CADFM-C10-T1_
- [ ] 3. CADFM-C10-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CADFM-REQ-F-073_
  - _Rules: CADFM-BR-071_
  - _After: CADFM-C10-T1_
- [ ] 4. CADFM-C10-T4 [api] Build the services behind the screens
  - CADFM-BR-070: Store the authorization timestamp to the millisecond and index pending authorizations by account and timestamp descending; the inverted date/time key need not be reproduced.
  - _Requirements: CADFM-REQ-N-002_
  - _Rules: CADFM-BR-070_
  - _After: CADFM-C10-T1, CADFM-C10-T2, CADFM-C10-T3_
- [ ] 5. CADFM-C10-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C10.json: 4 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CADFM-REQ-F-070, CADFM-REQ-F-071, CADFM-REQ-F-072, CADFM-REQ-N-002, CADFM-REQ-F-073_
  - _Criteria: CADFM-C10-AC-01, CADFM-C10-AC-02, CADFM-C10-AC-03, CADFM-C10-AC-04, CADFM-C10-AC-05_
  - _Golden cases: CADFM-C10-GD-01, CADFM-C10-GD-02, CADFM-C10-GD-03, CADFM-C10-GD-04_
  - _After: CADFM-C10-T1, CADFM-C10-T2, CADFM-C10-T3, CADFM-C10-T4_
- [ ] 6. CADFM-C10-T6 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CADFM-REQ-F-070, CADFM-REQ-F-071, CADFM-REQ-F-072, CADFM-REQ-N-002, CADFM-REQ-F-073_
  - _After: CADFM-C10-T1, CADFM-C10-T2, CADFM-C10-T3, CADFM-C10-T4_
