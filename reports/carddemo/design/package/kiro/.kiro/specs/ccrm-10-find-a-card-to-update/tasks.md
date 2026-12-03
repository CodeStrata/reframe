# Implementation plan: Find a card to update (CCRM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 43 of 144, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] 1. CCRM-C10-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103_
- [ ] 2. CCRM-C10-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103_
  - _Rules: CCRM-BR-121, CCRM-BR-122, CCRM-BR-123, CCRM-BR-124_
  - _After: CCRM-C10-T1_
- [ ] 3. CCRM-C10-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103_
  - _Rules: CCRM-BR-121, CCRM-BR-122, CCRM-BR-123, CCRM-BR-124_
  - _After: CCRM-C10-T1, CCRM-C10-T2_
- [ ] 4. CCRM-C10-T4 [ui-modernization] Build the screen Update card (S-CARD-UPDATE)
  - To the prototype: ui-reference/index.html#/S-CARD-UPDATE.
  - form "Find a card"
  - text "Card number": Required. Blank, '*' or all zeros: 'Card number not provided'. Not a 16-digit number: 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'. The field is marked invalid; the summary shows the first failing message, account first; enter the 16-digit card number.
  - button "Find card": Both blank: 'No input received'; enter the account number and card number. Card not on file: 'Did not find cards for this search condition', both fields marked invalid; check both numbers. Read failure: 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>'.
  - button "Discard changes"
  - _Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103_
  - _Rules: CCRM-BR-121, CCRM-BR-122, CCRM-BR-123, CCRM-BR-124_
  - _After: CCRM-C10-T2, CCRM-C10-T3_
- [ ] 5. CCRM-C10-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C10.json: 6 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103_
  - _Criteria: CCRM-C10-AC-01, CCRM-C10-AC-02, CCRM-C10-AC-03, CCRM-C10-AC-04, CCRM-C10-AC-05_
  - _Golden cases: CCRM-C10-GD-01, CCRM-C10-GD-02, CCRM-C10-GD-03, CCRM-C10-GD-04, CCRM-C10-GD-05, CCRM-C10-GD-06_
  - _After: CCRM-C10-T1, CCRM-C10-T2, CCRM-C10-T3, CCRM-C10-T4_
- [ ] 6. CCRM-C10-T6 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103_
  - _After: CCRM-C10-T1, CCRM-C10-T2, CCRM-C10-T3, CCRM-C10-T4_
