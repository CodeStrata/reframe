# Tasks: Record each authorization as pending (CADFM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 33 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk. Follows Validate customer date of birth: they share CVACT01Y, CVACT03Y, CVCUS01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CADFM-C10-T1 [data] Model the data the capability reads and writes. Requirements: CADFM-REQ-F-070, CADFM-REQ-F-071, CADFM-REQ-F-072, CADFM-REQ-N-002, CADFM-REQ-F-073.
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
- [ ] CADFM-C10-T2 [business-rules] Implement the business rules. Requirements: CADFM-REQ-F-070, CADFM-REQ-F-071, CADFM-REQ-F-072. Rules: CADFM-BR-068, CADFM-BR-069. After: CADFM-C10-T1.
  - Keep each business rule exactly as specified.
- [ ] CADFM-C10-T3 [business-rules] Implement error handling and messages. Requirements: CADFM-REQ-F-073. Rules: CADFM-BR-071. After: CADFM-C10-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CADFM-C10-T4 [api] Build the services behind the screens. Requirements: CADFM-REQ-N-002. Rules: CADFM-BR-070. After: CADFM-C10-T1, CADFM-C10-T2, CADFM-C10-T3.
  - CADFM-BR-070: Store the authorization timestamp to the millisecond and index pending authorizations by account and timestamp descending; the inverted date/time key need not be reproduced.
- [ ] CADFM-C10-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CADFM-REQ-F-070, CADFM-REQ-F-071, CADFM-REQ-F-072, CADFM-REQ-N-002, CADFM-REQ-F-073. Criteria: CADFM-C10-AC-01, CADFM-C10-AC-02, CADFM-C10-AC-03, CADFM-C10-AC-04, CADFM-C10-AC-05. Golden cases: CADFM-C10-GD-01, CADFM-C10-GD-02, CADFM-C10-GD-03, CADFM-C10-GD-04. After: CADFM-C10-T1, CADFM-C10-T2, CADFM-C10-T3, CADFM-C10-T4.
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C10.json: 4 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CADFM-C10-T6 [compliance] Review the handling of card data. Requirements: CADFM-REQ-F-070, CADFM-REQ-F-071, CADFM-REQ-F-072, CADFM-REQ-N-002, CADFM-REQ-F-073. After: CADFM-C10-T1, CADFM-C10-T2, CADFM-C10-T3, CADFM-C10-T4.
  - Check storage, logs, screens and audit against the rules.
