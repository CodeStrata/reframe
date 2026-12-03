# Implementation plan: Return to the main menu (CCRM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 5 of 144, read-only. Read-only, so first: it touches nothing on the list; low risk. Follows Confirm and submit the report job: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.

- [ ] 1. CCRM-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
  - _Requirements: CCRM-REQ-F-042, CCRM-REQ-F-043_
- [ ] 2. CCRM-C04-T2 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CCRM-REQ-F-042, CCRM-REQ-F-043_
  - _Rules: CCRM-BR-046, CCRM-BR-047_
  - _After: CCRM-C04-T1_
- [ ] 3. CCRM-C04-T3 [test-generation] Write a test for every acceptance criterion
  - 0 acceptance criteria, each a test named by its ID.
  - _Requirements: CCRM-REQ-F-042, CCRM-REQ-F-043_
  - _After: CCRM-C04-T1, CCRM-C04-T2_
