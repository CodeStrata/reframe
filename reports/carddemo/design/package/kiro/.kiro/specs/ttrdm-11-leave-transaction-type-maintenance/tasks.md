# Implementation plan: Leave transaction type maintenance (TTRDM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 121 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.

- [ ] 1. TTRDM-C11-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-093, TTRDM-REQ-F-094_
- [ ] 2. TTRDM-C11-T2 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TTRDM-REQ-F-093, TTRDM-REQ-F-094_
  - _Rules: TTRDM-BR-119, TTRDM-BR-120_
  - _After: TTRDM-C11-T1_
- [ ] 3. TTRDM-C11-T3 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Admin menu"
  - _Requirements: TTRDM-REQ-F-093, TTRDM-REQ-F-094_
  - _Rules: TTRDM-BR-119, TTRDM-BR-120_
  - _After: TTRDM-C11-T2_
- [ ] 4. TTRDM-C11-T4 [test-generation] Write a test for every acceptance criterion
  - 0 acceptance criteria, each a test named by its ID.
  - _Requirements: TTRDM-REQ-F-093, TTRDM-REQ-F-094_
  - _After: TTRDM-C11-T1, TTRDM-C11-T2, TTRDM-C11-T3_
- [ ] 5. TTRDM-C11-T5 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: TTRDM-REQ-F-093, TTRDM-REQ-F-094_
  - _After: TTRDM-C11-T1, TTRDM-C11-T2, TTRDM-C11-T3_
