# Tasks: Confirm and record a new transaction (TIRC-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 97 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] TIRC-C10-T1 [data] Model the data the capability reads and writes. Requirements: TIRC-REQ-F-111, TIRC-REQ-F-112, TIRC-REQ-F-113, TIRC-REQ-F-114, TIRC-REQ-F-115, TIRC-REQ-F-116, TIRC-REQ-F-117.
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y.
- [ ] TIRC-C10-T2 [business-rules] Implement the business rules. Requirements: TIRC-REQ-F-111, TIRC-REQ-F-112, TIRC-REQ-F-113. Rules: TIRC-BR-110, TIRC-BR-111, TIRC-BR-112. After: TIRC-C10-T1.
  - Keep each business rule exactly as specified.
- [ ] TIRC-C10-T3 [business-rules] Implement error handling and messages. Requirements: TIRC-REQ-F-116, TIRC-REQ-F-117, TIRC-REQ-F-115. Rules: TIRC-BR-114, TIRC-BR-115, TIRC-BR-116. After: TIRC-C10-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] TIRC-C10-T4 [api] Build the services behind the screens. Requirements: TIRC-REQ-F-114. Rules: TIRC-BR-113. After: TIRC-C10-T1, TIRC-C10-T2, TIRC-C10-T3.
  - TIRC-BR-113: Insert the new transaction as one record keyed by the assigned ID, so a duplicate key is detected by the store. Assign the next ID with a sequence or a max-plus-one inside the same transaction.
- [ ] TIRC-C10-T5 [ui-modernization] Build the screen Add transaction (S-TRANSACTION-ADD). Requirements: TIRC-REQ-F-111, TIRC-REQ-F-112, TIRC-REQ-F-113, TIRC-REQ-F-114, TIRC-REQ-F-115, TIRC-REQ-F-116, TIRC-REQ-F-117. Rules: TIRC-BR-110, TIRC-BR-111, TIRC-BR-112, TIRC-BR-113, TIRC-BR-114, TIRC-BR-115, TIRC-BR-116. After: TIRC-C10-T2, TIRC-C10-T3, TIRC-C10-T4.
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-ADD.
  - message "Result"
  - dialog "Add this transaction?"
  - button "Add transaction"
- [ ] TIRC-C10-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: TIRC-REQ-F-111, TIRC-REQ-F-112, TIRC-REQ-F-113, TIRC-REQ-F-114, TIRC-REQ-F-115, TIRC-REQ-F-116, TIRC-REQ-F-117. Criteria: TIRC-C10-AC-01, TIRC-C10-AC-02, TIRC-C10-AC-03, TIRC-C10-AC-04, TIRC-C10-AC-05, TIRC-C10-AC-06, TIRC-C10-AC-07, TIRC-C10-AC-08. Golden cases: TIRC-C10-GD-01, TIRC-C10-GD-02, TIRC-C10-GD-03, TIRC-C10-GD-04, TIRC-C10-GD-05, TIRC-C10-GD-06, TIRC-C10-GD-07, TIRC-C10-GD-08, TIRC-C10-GD-09. After: TIRC-C10-T1, TIRC-C10-T2, TIRC-C10-T3, TIRC-C10-T4, TIRC-C10-T5.
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C10.json: 9 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] TIRC-C10-T7 [compliance] Review the handling of card data, money. Requirements: TIRC-REQ-F-111, TIRC-REQ-F-112, TIRC-REQ-F-113, TIRC-REQ-F-114, TIRC-REQ-F-115, TIRC-REQ-F-116, TIRC-REQ-F-117. After: TIRC-C10-T1, TIRC-C10-T2, TIRC-C10-T3, TIRC-C10-T4, TIRC-C10-T5.
  - Check storage, logs, screens and audit against the rules.
