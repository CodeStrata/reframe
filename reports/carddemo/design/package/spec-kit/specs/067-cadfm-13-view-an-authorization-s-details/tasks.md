# Tasks: View an authorization's details (CADFM-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 107 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Export account master extracts: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CADFM-C13-T1 [data] Model the data the capability reads and writes. Requirements: CADFM-REQ-F-098, CADFM-REQ-F-099, CADFM-REQ-F-100, CADFM-REQ-F-101, CADFM-REQ-F-102, CADFM-REQ-F-103, CADFM-REQ-F-104, CADFM-REQ-F-105, CADFM-REQ-F-106, CADFM-REQ-F-107, CADFM-REQ-F-108, CADFM-REQ-F-109, CADFM-REQ-F-110, CADFM-REQ-F-111, CADFM-REQ-F-112, CADFM-REQ-F-113.
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CVACT02Y.
- [ ] CADFM-C13-T2 [business-rules] Implement the business rules. Requirements: CADFM-REQ-F-098, CADFM-REQ-F-099, CADFM-REQ-F-100, CADFM-REQ-F-102, CADFM-REQ-F-104. Rules: CADFM-BR-076, CADFM-BR-100, CADFM-BR-101, CADFM-BR-102, CADFM-BR-104, CADFM-BR-106. After: CADFM-C13-T1.
  - Keep each business rule exactly as specified.
- [ ] CADFM-C13-T3 [business-rules] Implement error handling and messages. Requirements: CADFM-REQ-F-105, CADFM-REQ-F-106, CADFM-REQ-F-101, CADFM-REQ-F-107, CADFM-REQ-F-108, CADFM-REQ-F-109, CADFM-REQ-F-110, CADFM-REQ-F-111, CADFM-REQ-F-112. Rules: CADFM-BR-103, CADFM-BR-107, CADFM-BR-108, CADFM-BR-109, CADFM-BR-110, CADFM-BR-111, CADFM-BR-112, CADFM-BR-113, CADFM-BR-114. After: CADFM-C13-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CADFM-C13-T4 [api] Build the services behind the screens. Requirements: CADFM-REQ-F-103. Rules: CADFM-BR-105. After: CADFM-C13-T1, CADFM-C13-T2, CADFM-C13-T3.
  - CADFM-BR-105: Pending authorizations are stored in two levels, a summary per account and the individual authorizations under it. Retrieval is a keyed lookup: first the account's summary by account id, then, only when the summary exists, the authorization under that account by its authorization key. Expose it as one 'get authorization (account id, authorization key)' query that returns not-found when either level is missing and a coded error for any other failure.
- [ ] CADFM-C13-T5 [ui-modernization] Build the screen Pending authorizations (S-AUTH-LIST). Requirements: CADFM-REQ-F-098, CADFM-REQ-F-099, CADFM-REQ-F-100, CADFM-REQ-F-113. Rules: CADFM-BR-076, CADFM-BR-100, CADFM-BR-101, CADFM-BR-102, CADFM-BR-115. After: CADFM-C13-T2, CADFM-C13-T3, CADFM-C13-T4.
  - To the prototype: ui-reference/index.html#/S-AUTH-LIST.
  - link "View details": Only a row that holds an authorization can be opened; the legacy 'Invalid selection. Valid value is S' cannot occur because there is no selection code to type.
- [ ] CADFM-C13-T6 [ui-modernization] Build the screen Authorization details (S-AUTH-DETAIL). Requirements: CADFM-REQ-F-101, CADFM-REQ-F-102, CADFM-REQ-F-103, CADFM-REQ-F-104, CADFM-REQ-F-105, CADFM-REQ-F-106, CADFM-REQ-F-107, CADFM-REQ-F-108, CADFM-REQ-F-109, CADFM-REQ-F-110, CADFM-REQ-F-111, CADFM-REQ-F-112, CADFM-REQ-F-113. Rules: CADFM-BR-103, CADFM-BR-104, CADFM-BR-105, CADFM-BR-106, CADFM-BR-107, CADFM-BR-108, CADFM-BR-109, CADFM-BR-110, CADFM-BR-111, CADFM-BR-112, CADFM-BR-113, CADFM-BR-114, CADFM-BR-115. After: CADFM-C13-T2, CADFM-C13-T3, CADFM-C13-T4.
  - To the prototype: ui-reference/index.html#/S-AUTH-DETAIL.
  - message "Status message": Unsupported key (anything other than Refresh, Back, Mark/Remove fraud or Next authorization): the selected authorization is reloaded, the invalid-key message is shown and the screen redisplayed. No account or no authorization selected: details stay blank and nothing is read. Read errors: ' System error while reading Auth Summary: Code:<code>', ' System error while reading Auth Details: Code:<code>', ' System error while reading next Auth: Code:<code>'.
  - button "Refresh"
  - display "Fraud status"
  - display "Card number"
  - display "Date"
  - display "Time"
  - display "Amount"
  - display "Response"
  - display "Reason"
  - display "Processing code"
  - display "Authorization type"
  - display "Transaction ID"
  - display "Match status"
  - display "POS entry mode"
  - display "Source"
  - display "Merchant category code"
  - display "Card expiry"
  - display "Merchant name"
  - display "Merchant ID"
  - display "Location"
- [ ] CADFM-C13-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CADFM-REQ-F-098, CADFM-REQ-F-099, CADFM-REQ-F-100, CADFM-REQ-F-101, CADFM-REQ-F-102, CADFM-REQ-F-103, CADFM-REQ-F-104, CADFM-REQ-F-105, CADFM-REQ-F-106, CADFM-REQ-F-107, CADFM-REQ-F-108, CADFM-REQ-F-109, CADFM-REQ-F-110, CADFM-REQ-F-111, CADFM-REQ-F-112, CADFM-REQ-F-113. Criteria: CADFM-C13-AC-01, CADFM-C13-AC-02, CADFM-C13-AC-03, CADFM-C13-AC-04, CADFM-C13-AC-05, CADFM-C13-AC-06, CADFM-C13-AC-07, CADFM-C13-AC-08, CADFM-C13-AC-09, CADFM-C13-AC-10, CADFM-C13-AC-11, CADFM-C13-AC-12, CADFM-C13-AC-13, CADFM-C13-AC-14, CADFM-C13-AC-15, CADFM-C13-AC-16, CADFM-C13-AC-17, CADFM-C13-AC-18, CADFM-C13-AC-19, CADFM-C13-AC-20, CADFM-C13-AC-21, CADFM-C13-AC-22, CADFM-C13-AC-23. Golden cases: CADFM-C13-GD-01, CADFM-C13-GD-02, CADFM-C13-GD-03, CADFM-C13-GD-04, CADFM-C13-GD-05, CADFM-C13-GD-06, CADFM-C13-GD-07, CADFM-C13-GD-08, CADFM-C13-GD-09, CADFM-C13-GD-10, CADFM-C13-GD-11, CADFM-C13-GD-12, CADFM-C13-GD-13, CADFM-C13-GD-14, CADFM-C13-GD-15, CADFM-C13-GD-16, CADFM-C13-GD-17, CADFM-C13-GD-18, CADFM-C13-GD-19, CADFM-C13-GD-20, CADFM-C13-GD-21. After: CADFM-C13-T1, CADFM-C13-T2, CADFM-C13-T3, CADFM-C13-T4, CADFM-C13-T5, CADFM-C13-T6.
  - 23 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C13.json: 21 cases, 9 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CADFM-C13-T8 [compliance] Review the handling of card data, money. Requirements: CADFM-REQ-F-098, CADFM-REQ-F-099, CADFM-REQ-F-100, CADFM-REQ-F-101, CADFM-REQ-F-102, CADFM-REQ-F-103, CADFM-REQ-F-104, CADFM-REQ-F-105, CADFM-REQ-F-106, CADFM-REQ-F-107, CADFM-REQ-F-108, CADFM-REQ-F-109, CADFM-REQ-F-110, CADFM-REQ-F-111, CADFM-REQ-F-112, CADFM-REQ-F-113. After: CADFM-C13-T1, CADFM-C13-T2, CADFM-C13-T3, CADFM-C13-T4, CADFM-C13-T5, CADFM-C13-T6.
  - Check storage, logs, screens and audit against the rules.
