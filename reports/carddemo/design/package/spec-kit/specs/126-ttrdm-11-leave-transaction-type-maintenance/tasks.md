# Tasks: Leave transaction type maintenance (TTRDM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 121 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] TTRDM-C11-T1 [data] Model the data the capability reads and writes. Requirements: TTRDM-REQ-F-093, TTRDM-REQ-F-094.
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
- [ ] TTRDM-C11-T2 [api] Build the services behind the screens. Requirements: TTRDM-REQ-F-093, TTRDM-REQ-F-094. Rules: TTRDM-BR-119, TTRDM-BR-120. After: TTRDM-C11-T1.
  - Expose the rules as the service the screens call.
- [ ] TTRDM-C11-T3 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL). Requirements: TTRDM-REQ-F-093, TTRDM-REQ-F-094. Rules: TTRDM-BR-119, TTRDM-BR-120. After: TTRDM-C11-T2.
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Admin menu"
- [ ] TTRDM-C11-T4 [test-generation] Write a test for every acceptance criterion. Requirements: TTRDM-REQ-F-093, TTRDM-REQ-F-094. After: TTRDM-C11-T1, TTRDM-C11-T2, TTRDM-C11-T3.
  - 0 acceptance criteria, each a test named by its ID.
- [ ] TTRDM-C11-T5 [compliance] Review the handling of security. Requirements: TTRDM-REQ-F-093, TTRDM-REQ-F-094. After: TTRDM-C11-T1, TTRDM-C11-T2, TTRDM-C11-T3.
  - Check storage, logs, screens and audit against the rules.
