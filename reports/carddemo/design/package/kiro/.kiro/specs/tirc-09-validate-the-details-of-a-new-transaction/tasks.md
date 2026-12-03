# Implementation plan: Validate the details of a new transaction (TIRC-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 96 of 144, money, security and audit. Money, security or audit, so last: it touches money; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. TIRC-C09-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y.
  - _Requirements: TIRC-REQ-F-097, TIRC-REQ-F-098, TIRC-REQ-F-099, TIRC-REQ-F-100, TIRC-REQ-F-101, TIRC-REQ-F-102, TIRC-REQ-F-103, TIRC-REQ-F-104, TIRC-REQ-F-105, TIRC-REQ-F-106, TIRC-REQ-F-107, TIRC-REQ-F-108, TIRC-REQ-F-109, TIRC-REQ-F-110_
- [ ] 2. TIRC-C09-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TIRC-REQ-F-097, TIRC-REQ-F-098, TIRC-REQ-F-099, TIRC-REQ-F-100, TIRC-REQ-F-101, TIRC-REQ-F-102, TIRC-REQ-F-103, TIRC-REQ-F-104, TIRC-REQ-F-105, TIRC-REQ-F-106, TIRC-REQ-F-107, TIRC-REQ-F-108, TIRC-REQ-F-109_
  - _Rules: TIRC-BR-096, TIRC-BR-097, TIRC-BR-098, TIRC-BR-099, TIRC-BR-100, TIRC-BR-101, TIRC-BR-102, TIRC-BR-103, TIRC-BR-104, TIRC-BR-105, TIRC-BR-106, TIRC-BR-107, TIRC-BR-108_
  - _After: TIRC-C09-T1_
- [ ] 3. TIRC-C09-T3 [api] Build the services behind the screens
  - TIRC-BR-109: Parse the validated amount into a fixed-point decimal with 2 places (never a float), store that value, and format it back as +99999999.99 for display.
  - _Requirements: TIRC-REQ-F-110_
  - _Rules: TIRC-BR-109_
  - _After: TIRC-C09-T1, TIRC-C09-T2_
- [ ] 4. TIRC-C09-T4 [ui-modernization] Build the screen Add transaction (S-TRANSACTION-ADD)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-ADD.
  - text "Type code": Required: 'Type CD can NOT be empty...' Digits only: 'Type CD must be Numeric...'
  - text "Category code": Required: 'Category CD can NOT be empty...' Digits only: 'Category CD must be Numeric...'
  - text "Source": Required: 'Source can NOT be empty...'
  - text "Description": Required: 'Description can NOT be empty...'
  - money "Amount": Required: 'Amount can NOT be empty...' Format: 'Amount should be in format -99999999.99'
  - date "Original date": Required: 'Orig Date can NOT be empty...' Format: 'Orig Date should be in format YYYY-MM-DD'. Real date: 'Orig Date - Not a valid date...' (dates outside the checker's supported range are accepted)
  - date "Processed date": Required: 'Proc Date can NOT be empty...' Format: 'Proc Date should be in format YYYY-MM-DD'. Real date: 'Proc Date - Not a valid date...'
  - text "Merchant name": Required: 'Merchant Name can NOT be empty...'
  - text "Merchant city": Required: 'Merchant City can NOT be empty...'
  - text "Merchant ZIP": Required: 'Merchant Zip can NOT be empty...'
  - button "Add transaction"
  - _Requirements: TIRC-REQ-F-097, TIRC-REQ-F-098, TIRC-REQ-F-099, TIRC-REQ-F-100, TIRC-REQ-F-101, TIRC-REQ-F-102, TIRC-REQ-F-103, TIRC-REQ-F-104, TIRC-REQ-F-105, TIRC-REQ-F-106, TIRC-REQ-F-107, TIRC-REQ-F-108, TIRC-REQ-F-109, TIRC-REQ-F-110_
  - _Rules: TIRC-BR-096, TIRC-BR-097, TIRC-BR-098, TIRC-BR-099, TIRC-BR-100, TIRC-BR-101, TIRC-BR-102, TIRC-BR-103, TIRC-BR-104, TIRC-BR-105, TIRC-BR-106, TIRC-BR-107, TIRC-BR-108, TIRC-BR-109_
  - _After: TIRC-C09-T2, TIRC-C09-T3_
- [ ] 5. TIRC-C09-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 15 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C09.json: 25 cases, 25 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-097, TIRC-REQ-F-098, TIRC-REQ-F-099, TIRC-REQ-F-100, TIRC-REQ-F-101, TIRC-REQ-F-102, TIRC-REQ-F-103, TIRC-REQ-F-104, TIRC-REQ-F-105, TIRC-REQ-F-106, TIRC-REQ-F-107, TIRC-REQ-F-108, TIRC-REQ-F-109, TIRC-REQ-F-110_
  - _Criteria: TIRC-C09-AC-01, TIRC-C09-AC-02, TIRC-C09-AC-03, TIRC-C09-AC-04, TIRC-C09-AC-05, TIRC-C09-AC-06, TIRC-C09-AC-07, TIRC-C09-AC-08, TIRC-C09-AC-09, TIRC-C09-AC-10, TIRC-C09-AC-11, TIRC-C09-AC-12, TIRC-C09-AC-13, TIRC-C09-AC-14, TIRC-C09-AC-15_
  - _Golden cases: TIRC-C09-GD-01, TIRC-C09-GD-02, TIRC-C09-GD-03, TIRC-C09-GD-04, TIRC-C09-GD-05, TIRC-C09-GD-06, TIRC-C09-GD-07, TIRC-C09-GD-08, TIRC-C09-GD-09, TIRC-C09-GD-10, TIRC-C09-GD-11, TIRC-C09-GD-12, TIRC-C09-GD-13, TIRC-C09-GD-14, TIRC-C09-GD-15, TIRC-C09-GD-16, TIRC-C09-GD-17, TIRC-C09-GD-18, TIRC-C09-GD-19, TIRC-C09-GD-20, TIRC-C09-GD-21, TIRC-C09-GD-22, TIRC-C09-GD-23, TIRC-C09-GD-24, TIRC-C09-GD-25_
  - _After: TIRC-C09-T1, TIRC-C09-T2, TIRC-C09-T3, TIRC-C09-T4_
- [ ] 6. TIRC-C09-T6 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: TIRC-REQ-F-097, TIRC-REQ-F-098, TIRC-REQ-F-099, TIRC-REQ-F-100, TIRC-REQ-F-101, TIRC-REQ-F-102, TIRC-REQ-F-103, TIRC-REQ-F-104, TIRC-REQ-F-105, TIRC-REQ-F-106, TIRC-REQ-F-107, TIRC-REQ-F-108, TIRC-REQ-F-109, TIRC-REQ-F-110_
  - _After: TIRC-C09-T1, TIRC-C09-T2, TIRC-C09-T3, TIRC-C09-T4_
