# Tasks: View card details (CCRM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 117 of 144, money, security and audit. Money, security or audit, so last: it touches card data, personal data, security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CCRM-C05-T1 [data] Model the data the capability reads and writes. Requirements: CCRM-REQ-F-044, CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047, CCRM-REQ-F-048, CCRM-REQ-F-049, CCRM-REQ-F-050, CCRM-REQ-F-051, CCRM-REQ-F-052, CCRM-REQ-F-053, CCRM-REQ-F-054, CCRM-REQ-F-055.
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
- [ ] CCRM-C05-T2 [business-rules] Implement the business rules. Requirements: CCRM-REQ-F-044, CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047, CCRM-REQ-F-048, CCRM-REQ-F-049, CCRM-REQ-F-050, CCRM-REQ-F-051. Rules: CCRM-BR-048, CCRM-BR-049, CCRM-BR-050, CCRM-BR-051, CCRM-BR-052, CCRM-BR-053, CCRM-BR-054, CCRM-BR-055. After: CCRM-C05-T1.
  - Keep each business rule exactly as specified.
- [ ] CCRM-C05-T3 [business-rules] Implement error handling and messages. Requirements: CCRM-REQ-F-052, CCRM-REQ-F-053, CCRM-REQ-F-054, CCRM-REQ-F-055. Rules: CCRM-BR-056, CCRM-BR-057, CCRM-BR-058, CCRM-BR-059, CCRM-BR-060. After: CCRM-C05-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CCRM-C05-T4 [api] Build the services behind the screens. Requirements: CCRM-REQ-F-044, CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047, CCRM-REQ-F-048, CCRM-REQ-F-049, CCRM-REQ-F-050, CCRM-REQ-F-051, CCRM-REQ-F-052, CCRM-REQ-F-053, CCRM-REQ-F-054, CCRM-REQ-F-055. Rules: CCRM-BR-048, CCRM-BR-049, CCRM-BR-050, CCRM-BR-051, CCRM-BR-052, CCRM-BR-053, CCRM-BR-054, CCRM-BR-055, CCRM-BR-056, CCRM-BR-057, CCRM-BR-058, CCRM-BR-059, CCRM-BR-060. After: CCRM-C05-T1, CCRM-C05-T2, CCRM-C05-T3.
  - Expose the rules as the service the screens call.
- [ ] CCRM-C05-T5 [ui-modernization] Build the screen Card details (S-CARD-DETAIL). Requirements: CCRM-REQ-F-044, CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047, CCRM-REQ-F-048, CCRM-REQ-F-049, CCRM-REQ-F-050, CCRM-REQ-F-051, CCRM-REQ-F-052, CCRM-REQ-F-053, CCRM-REQ-F-054, CCRM-REQ-F-055. Rules: CCRM-BR-048, CCRM-BR-049, CCRM-BR-050, CCRM-BR-051, CCRM-BR-052, CCRM-BR-053, CCRM-BR-054, CCRM-BR-055, CCRM-BR-056, CCRM-BR-057, CCRM-BR-058, CCRM-BR-059, CCRM-BR-060. After: CCRM-C05-T2, CCRM-C05-T3, CCRM-C05-T4.
  - To the prototype: ui-reference/index.html#/S-CARD-DETAIL.
  - page "Card details"
  - form "Find a card"
  - text "Account number": Required. Blank, '*' or all zeros: 'Account number not provided'. Not an 11-digit number: 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. The field is marked invalid and focused; enter the 11-digit account number.
  - text "Card number": Required. Blank, '*' or all zeros: 'Card number not provided'. Not a 16-digit number: 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'. The field is marked invalid; the summary shows the first failing message, account first; enter the 16-digit card number.
  - button "Find card": Both blank, '*' or zero: 'No input received' and no lookup; enter the account number and card number. Card not on file: 'Did not find cards for this search condition', both fields marked invalid; check both numbers.
  - message "Status message"
  - display "Name on card"
  - display "Expiry date"
  - display "Status"
- [ ] CCRM-C05-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CCRM-REQ-F-044, CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047, CCRM-REQ-F-048, CCRM-REQ-F-049, CCRM-REQ-F-050, CCRM-REQ-F-051, CCRM-REQ-F-052, CCRM-REQ-F-053, CCRM-REQ-F-054, CCRM-REQ-F-055. Criteria: CCRM-C05-AC-01, CCRM-C05-AC-02, CCRM-C05-AC-03, CCRM-C05-AC-04, CCRM-C05-AC-05, CCRM-C05-AC-06, CCRM-C05-AC-07, CCRM-C05-AC-08, CCRM-C05-AC-09, CCRM-C05-AC-10, CCRM-C05-AC-11, CCRM-C05-AC-12, CCRM-C05-AC-13, CCRM-C05-AC-14, CCRM-C05-AC-15, CCRM-C05-AC-16, CCRM-C05-AC-17, CCRM-C05-AC-18, CCRM-C05-AC-19, CCRM-C05-AC-20, CCRM-C05-AC-21, CCRM-C05-AC-22. Golden cases: CCRM-C05-GD-01, CCRM-C05-GD-02, CCRM-C05-GD-03, CCRM-C05-GD-04, CCRM-C05-GD-05, CCRM-C05-GD-06, CCRM-C05-GD-07, CCRM-C05-GD-08, CCRM-C05-GD-09, CCRM-C05-GD-10, CCRM-C05-GD-11, CCRM-C05-GD-12, CCRM-C05-GD-13, CCRM-C05-GD-14, CCRM-C05-GD-15, CCRM-C05-GD-16, CCRM-C05-GD-17, CCRM-C05-GD-18, CCRM-C05-GD-19, CCRM-C05-GD-20, CCRM-C05-GD-21, CCRM-C05-GD-22, CCRM-C05-GD-23, CCRM-C05-GD-24, CCRM-C05-GD-25, CCRM-C05-GD-26, CCRM-C05-GD-27, CCRM-C05-GD-28. After: CCRM-C05-T1, CCRM-C05-T2, CCRM-C05-T3, CCRM-C05-T4, CCRM-C05-T5.
  - 22 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C05.json: 28 cases, 21 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CCRM-C05-T7 [compliance] Review the handling of card data, personal data, security. Requirements: CCRM-REQ-F-044, CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047, CCRM-REQ-F-048, CCRM-REQ-F-049, CCRM-REQ-F-050, CCRM-REQ-F-051, CCRM-REQ-F-052, CCRM-REQ-F-053, CCRM-REQ-F-054, CCRM-REQ-F-055. After: CCRM-C05-T1, CCRM-C05-T2, CCRM-C05-T3, CCRM-C05-T4, CCRM-C05-T5.
  - Check storage, logs, screens and audit against the rules.
