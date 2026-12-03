# Implementation plan: Change and save a card's details (CCRM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 41 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, personal data, record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] 1. CCRM-C08-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-080, CCRM-REQ-F-081, CCRM-REQ-F-082, CCRM-REQ-F-083, CCRM-REQ-F-084, CCRM-REQ-F-085, CCRM-REQ-F-086, CCRM-REQ-F-087, CCRM-REQ-F-088, CCRM-REQ-F-089, CCRM-REQ-F-090, CCRM-REQ-F-091, CCRM-REQ-F-092, CCRM-REQ-F-093, CCRM-REQ-F-094, CCRM-REQ-F-095, CCRM-REQ-F-096_
- [ ] 2. CCRM-C08-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-084, CCRM-REQ-F-085, CCRM-REQ-F-087, CCRM-REQ-F-088, CCRM-REQ-F-091_
  - _Rules: CCRM-BR-100, CCRM-BR-101, CCRM-BR-102, CCRM-BR-104, CCRM-BR-105, CCRM-BR-106, CCRM-BR-107, CCRM-BR-111_
  - _After: CCRM-C08-T1_
- [ ] 3. CCRM-C08-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-089, CCRM-REQ-F-090, CCRM-REQ-F-092, CCRM-REQ-F-093, CCRM-REQ-F-094, CCRM-REQ-F-095, CCRM-REQ-F-096_
  - _Rules: CCRM-BR-108, CCRM-BR-109, CCRM-BR-110, CCRM-BR-112, CCRM-BR-113, CCRM-BR-114, CCRM-BR-115, CCRM-BR-116, CCRM-BR-117_
  - _After: CCRM-C08-T1_
- [ ] 4. CCRM-C08-T4 [api] Build the services behind the screens
  - CCRM-BR-091: Model the edit as an explicit server-side state machine kept in the edit session. States: not fetched, details shown 'S', errors 'E', awaiting confirmation 'N', committed 'C', lock failed 'L', update failed 'F'. Each request that is not exit, first entry or a return from the card list reads the input, applies the transition and returns the screen.
  - CCRM-BR-092: This is the same dispatch: route ordinary submissions to input processing. Completed or failed saves ('C', 'L', 'F') and first entries or PF12 returns from the card list go to their own handlers.
  - CCRM-BR-093: Normalise the active status input: '*' or blank becomes 'not supplied'; otherwise the value is taken as the new status, before validation.
  - CCRM-BR-094: Apply one input-normalisation step to name, status, expiry month and year: '*' or blank becomes 'not supplied', and anything else is the new value.
  - CCRM-BR-095: Normalise the expiry year input: '*' or blank becomes 'not supplied'.
  - CCRM-BR-096: Normalise the expiry month input: '*' or blank becomes 'not supplied'.
  - CCRM-BR-097: Normalise the cardholder name input: '*' or blank becomes 'not supplied'.
  - CCRM-BR-098: Build the new values from the current request only. Never merge them with the previous request's values. The expiry day is not taken from user input.
  - CCRM-BR-099: Take the expiry day from the fetched snapshot on the server, not from a hidden form field, so a client can never change it.
  - CCRM-BR-103: In the 'awaiting confirmation' and 'committed' states, skip field validation and treat the held values as valid.
  - _Requirements: CCRM-REQ-F-080, CCRM-REQ-F-081, CCRM-REQ-F-082, CCRM-REQ-F-083, CCRM-REQ-F-086_
  - _Rules: CCRM-BR-091, CCRM-BR-092, CCRM-BR-093, CCRM-BR-094, CCRM-BR-095, CCRM-BR-096, CCRM-BR-097, CCRM-BR-098, CCRM-BR-099, CCRM-BR-103_
  - _After: CCRM-C08-T1, CCRM-C08-T2, CCRM-C08-T3_
- [ ] 5. CCRM-C08-T5 [ui-modernization] Build the screen Update card (S-CARD-UPDATE)
  - To the prototype: ui-reference/index.html#/S-CARD-UPDATE.
  - form "Card details"
  - radio "Card status": One must be chosen: 'Card Active Status must be Y or N'; choose Active or Inactive.
  - button "Review changes": Shows the first failing field's message in the order name, active status, expiry month, expiry year, while marking every failing field.
  - button "Save changes"
  - message "Status message"
  - _Requirements: CCRM-REQ-F-081, CCRM-REQ-F-082, CCRM-REQ-F-083, CCRM-REQ-F-084, CCRM-REQ-F-085, CCRM-REQ-F-086, CCRM-REQ-F-087, CCRM-REQ-F-088, CCRM-REQ-F-089, CCRM-REQ-F-090, CCRM-REQ-F-091, CCRM-REQ-F-092, CCRM-REQ-F-093, CCRM-REQ-F-094, CCRM-REQ-F-095, CCRM-REQ-F-096_
  - _Rules: CCRM-BR-093, CCRM-BR-094, CCRM-BR-095, CCRM-BR-096, CCRM-BR-097, CCRM-BR-098, CCRM-BR-099, CCRM-BR-100, CCRM-BR-101, CCRM-BR-102, CCRM-BR-103, CCRM-BR-104, CCRM-BR-105, CCRM-BR-106, CCRM-BR-107, CCRM-BR-108, CCRM-BR-109, CCRM-BR-110, CCRM-BR-111, CCRM-BR-112, CCRM-BR-113, CCRM-BR-114, CCRM-BR-115, CCRM-BR-116, CCRM-BR-117_
  - _After: CCRM-C08-T2, CCRM-C08-T3, CCRM-C08-T4_
- [ ] 6. CCRM-C08-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 37 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C08.json: 28 cases, 16 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-080, CCRM-REQ-F-081, CCRM-REQ-F-082, CCRM-REQ-F-083, CCRM-REQ-F-084, CCRM-REQ-F-085, CCRM-REQ-F-086, CCRM-REQ-F-087, CCRM-REQ-F-088, CCRM-REQ-F-089, CCRM-REQ-F-090, CCRM-REQ-F-091, CCRM-REQ-F-092, CCRM-REQ-F-093, CCRM-REQ-F-094, CCRM-REQ-F-095, CCRM-REQ-F-096_
  - _Criteria: CCRM-C08-AC-01, CCRM-C08-AC-02, CCRM-C08-AC-03, CCRM-C08-AC-04, CCRM-C08-AC-05, CCRM-C08-AC-06, CCRM-C08-AC-07, CCRM-C08-AC-08, CCRM-C08-AC-09, CCRM-C08-AC-10, CCRM-C08-AC-11, CCRM-C08-AC-12, CCRM-C08-AC-13, CCRM-C08-AC-14, CCRM-C08-AC-15, CCRM-C08-AC-16, CCRM-C08-AC-17, CCRM-C08-AC-18, CCRM-C08-AC-19, CCRM-C08-AC-20, CCRM-C08-AC-21, CCRM-C08-AC-22, CCRM-C08-AC-23, CCRM-C08-AC-24, CCRM-C08-AC-25, CCRM-C08-AC-26, CCRM-C08-AC-27, CCRM-C08-AC-28, CCRM-C08-AC-29, CCRM-C08-AC-30, CCRM-C08-AC-31, CCRM-C08-AC-32, CCRM-C08-AC-33, CCRM-C08-AC-34, CCRM-C08-AC-35, CCRM-C08-AC-36, CCRM-C08-AC-37_
  - _Golden cases: CCRM-C08-GD-01, CCRM-C08-GD-02, CCRM-C08-GD-03, CCRM-C08-GD-04, CCRM-C08-GD-05, CCRM-C08-GD-06, CCRM-C08-GD-07, CCRM-C08-GD-08, CCRM-C08-GD-09, CCRM-C08-GD-10, CCRM-C08-GD-11, CCRM-C08-GD-12, CCRM-C08-GD-13, CCRM-C08-GD-14, CCRM-C08-GD-15, CCRM-C08-GD-16, CCRM-C08-GD-17, CCRM-C08-GD-18, CCRM-C08-GD-19, CCRM-C08-GD-20, CCRM-C08-GD-21, CCRM-C08-GD-22, CCRM-C08-GD-23, CCRM-C08-GD-24, CCRM-C08-GD-25, CCRM-C08-GD-26, CCRM-C08-GD-27, CCRM-C08-GD-28_
  - _After: CCRM-C08-T1, CCRM-C08-T2, CCRM-C08-T3, CCRM-C08-T4, CCRM-C08-T5_
- [ ] 7. CCRM-C08-T7 [compliance] Review the handling of card data, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-080, CCRM-REQ-F-081, CCRM-REQ-F-082, CCRM-REQ-F-083, CCRM-REQ-F-084, CCRM-REQ-F-085, CCRM-REQ-F-086, CCRM-REQ-F-087, CCRM-REQ-F-088, CCRM-REQ-F-089, CCRM-REQ-F-090, CCRM-REQ-F-091, CCRM-REQ-F-092, CCRM-REQ-F-093, CCRM-REQ-F-094, CCRM-REQ-F-095, CCRM-REQ-F-096_
  - _After: CCRM-C08-T1, CCRM-C08-T2, CCRM-C08-T3, CCRM-C08-T4, CCRM-C08-T5_
