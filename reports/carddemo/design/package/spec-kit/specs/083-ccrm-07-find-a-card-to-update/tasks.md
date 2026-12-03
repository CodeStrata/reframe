# Tasks: Find a card to update (CCRM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 40 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CCRM-C07-T1 [data] Model the data the capability reads and writes. Requirements: CCRM-REQ-F-066, CCRM-REQ-F-067, CCRM-REQ-F-068, CCRM-REQ-F-069, CCRM-REQ-F-070, CCRM-REQ-F-071, CCRM-REQ-F-072, CCRM-REQ-F-073, CCRM-REQ-F-074, CCRM-REQ-F-075, CCRM-REQ-F-076, CCRM-REQ-F-077, CCRM-REQ-F-078, CCRM-REQ-F-079.
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
- [ ] CCRM-C07-T2 [business-rules] Implement the business rules. Requirements: CCRM-REQ-F-069, CCRM-REQ-F-071, CCRM-REQ-F-072, CCRM-REQ-F-073, CCRM-REQ-F-074, CCRM-REQ-F-075, CCRM-REQ-F-076, CCRM-REQ-F-078. Rules: CCRM-BR-077, CCRM-BR-081, CCRM-BR-082, CCRM-BR-083, CCRM-BR-084, CCRM-BR-085, CCRM-BR-086, CCRM-BR-087, CCRM-BR-089. After: CCRM-C07-T1.
  - Keep each business rule exactly as specified.
- [ ] CCRM-C07-T3 [business-rules] Implement error handling and messages. Requirements: CCRM-REQ-F-079, CCRM-REQ-F-066, CCRM-REQ-F-067. Rules: CCRM-BR-073, CCRM-BR-074, CCRM-BR-090. After: CCRM-C07-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CCRM-C07-T4 [api] Build the services behind the screens. Requirements: CCRM-REQ-F-070, CCRM-REQ-F-077. Rules: CCRM-BR-078, CCRM-BR-079, CCRM-BR-080, CCRM-BR-088. After: CCRM-C07-T1, CCRM-C07-T2, CCRM-C07-T3.
  - CCRM-BR-078: Normalise the card number input: '*' or blank becomes 'not supplied'. Otherwise the entered value is both the lookup key and the card number written on save. The card number is not editable as such, so it is effectively the record's key.
  - CCRM-BR-079: Normalise the account number input: '*' or blank becomes 'not supplied' before validation.
  - CCRM-BR-080: Any other account number entered is kept as both the search account and the account number written to the card on save. Hold it in the edit session.
  - CCRM-BR-082: The edit workflow has a 'not yet fetched' state. In that state, validate only the search keys and drop any card field values in the request.
  - CCRM-BR-088: On fetch, keep a snapshot of the card as found in the edit session, for optimistic concurrency at save: name (upper case), expiry year, month and day split from the stored date, active status and CVV. A version column or timestamp can replace the field-by-field comparison as long as it catches the same changes.
- [ ] CCRM-C07-T5 [ui-modernization] Build the screen Update card (S-CARD-UPDATE). Requirements: CCRM-REQ-F-066, CCRM-REQ-F-067, CCRM-REQ-F-068, CCRM-REQ-F-069, CCRM-REQ-F-070, CCRM-REQ-F-071, CCRM-REQ-F-072, CCRM-REQ-F-073, CCRM-REQ-F-074, CCRM-REQ-F-075, CCRM-REQ-F-076, CCRM-REQ-F-077, CCRM-REQ-F-078, CCRM-REQ-F-079. Rules: CCRM-BR-073, CCRM-BR-074, CCRM-BR-075, CCRM-BR-076, CCRM-BR-077, CCRM-BR-078, CCRM-BR-079, CCRM-BR-080, CCRM-BR-081, CCRM-BR-082, CCRM-BR-083, CCRM-BR-084, CCRM-BR-085, CCRM-BR-086, CCRM-BR-087, CCRM-BR-088, CCRM-BR-089, CCRM-BR-090. After: CCRM-C07-T2, CCRM-C07-T3, CCRM-C07-T4.
  - To the prototype: ui-reference/index.html#/S-CARD-UPDATE.
  - page "Update card"
  - form "Find a card"
  - text "Account number": Required. Blank, '*' or all zeros: 'Account number not provided'. Not an 11-digit number: 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. The field is marked invalid and focused; enter the 11-digit account number.
  - text "Card number": Required. Blank, '*' or all zeros: 'Card number not provided'. Not a 16-digit number: 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'. The field is marked invalid; the summary shows the first failing message, account first; enter the 16-digit card number.
  - button "Find card": Both blank: 'No input received'; enter the account number and card number. Card not on file: 'Did not find cards for this search condition', both fields marked invalid; check both numbers. Read failure: 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>'.
  - form "Card details"
  - button "Discard changes"
  - message "Status message"
- [ ] CCRM-C07-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL). Requirements: CCRM-REQ-F-066. Rules: CCRM-BR-073. After: CCRM-C07-T2, CCRM-C07-T3, CCRM-C07-T4.
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Update a card"
- [ ] CCRM-C07-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CCRM-REQ-F-066, CCRM-REQ-F-067, CCRM-REQ-F-068, CCRM-REQ-F-069, CCRM-REQ-F-070, CCRM-REQ-F-071, CCRM-REQ-F-072, CCRM-REQ-F-073, CCRM-REQ-F-074, CCRM-REQ-F-075, CCRM-REQ-F-076, CCRM-REQ-F-077, CCRM-REQ-F-078, CCRM-REQ-F-079. Criteria: CCRM-C07-AC-01, CCRM-C07-AC-02, CCRM-C07-AC-03, CCRM-C07-AC-04, CCRM-C07-AC-05, CCRM-C07-AC-06, CCRM-C07-AC-07, CCRM-C07-AC-08, CCRM-C07-AC-09, CCRM-C07-AC-10, CCRM-C07-AC-11, CCRM-C07-AC-12, CCRM-C07-AC-13, CCRM-C07-AC-14, CCRM-C07-AC-15, CCRM-C07-AC-16, CCRM-C07-AC-17, CCRM-C07-AC-18. Golden cases: CCRM-C07-GD-01, CCRM-C07-GD-02, CCRM-C07-GD-03, CCRM-C07-GD-04, CCRM-C07-GD-05, CCRM-C07-GD-06, CCRM-C07-GD-07, CCRM-C07-GD-08, CCRM-C07-GD-09, CCRM-C07-GD-10, CCRM-C07-GD-11, CCRM-C07-GD-12, CCRM-C07-GD-13, CCRM-C07-GD-14, CCRM-C07-GD-15, CCRM-C07-GD-16, CCRM-C07-GD-17, CCRM-C07-GD-18, CCRM-C07-GD-19. After: CCRM-C07-T1, CCRM-C07-T2, CCRM-C07-T3, CCRM-C07-T4, CCRM-C07-T5, CCRM-C07-T6.
  - 18 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C07.json: 19 cases, 12 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CCRM-C07-T8 [compliance] Review the handling of card data, personal data. Requirements: CCRM-REQ-F-066, CCRM-REQ-F-067, CCRM-REQ-F-068, CCRM-REQ-F-069, CCRM-REQ-F-070, CCRM-REQ-F-071, CCRM-REQ-F-072, CCRM-REQ-F-073, CCRM-REQ-F-074, CCRM-REQ-F-075, CCRM-REQ-F-076, CCRM-REQ-F-077, CCRM-REQ-F-078, CCRM-REQ-F-079. After: CCRM-C07-T1, CCRM-C07-T2, CCRM-C07-T3, CCRM-C07-T4, CCRM-C07-T5, CCRM-C07-T6.
  - Check storage, logs, screens and audit against the rules.
