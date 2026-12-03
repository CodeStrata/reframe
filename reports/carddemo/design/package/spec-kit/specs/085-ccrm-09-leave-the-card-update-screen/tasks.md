# Tasks: Leave the card update screen (CCRM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 42 of 144, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CCRM-C09-T1 [data] Model the data the capability reads and writes. Requirements: CCRM-REQ-F-097, CCRM-REQ-F-098, CCRM-REQ-F-099.
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
- [ ] CCRM-C09-T2 [api] Build the services behind the screens. Requirements: CCRM-REQ-F-099. Rules: CCRM-BR-120. After: CCRM-C09-T1.
  - CCRM-BR-120: When navigating back to the card list, remove the selected account and card number from the navigation context passed to it.
- [ ] CCRM-C09-T3 [ui-modernization] Build the screen Update card (S-CARD-UPDATE). Requirements: CCRM-REQ-F-097, CCRM-REQ-F-098, CCRM-REQ-F-099. Rules: CCRM-BR-118, CCRM-BR-119, CCRM-BR-120. After: CCRM-C09-T2.
  - To the prototype: ui-reference/index.html#/S-CARD-UPDATE.
  - link "Back to card list"
- [ ] CCRM-C09-T4 [test-generation] Write a test for every acceptance criterion. Requirements: CCRM-REQ-F-097, CCRM-REQ-F-098, CCRM-REQ-F-099. Criteria: CCRM-C09-AC-01. After: CCRM-C09-T1, CCRM-C09-T2, CCRM-C09-T3.
  - 1 acceptance criteria, each a test named by its ID.
- [ ] CCRM-C09-T5 [compliance] Review the handling of card data. Requirements: CCRM-REQ-F-097, CCRM-REQ-F-098, CCRM-REQ-F-099. After: CCRM-C09-T1, CCRM-C09-T2, CCRM-C09-T3.
  - Check storage, logs, screens and audit against the rules.
