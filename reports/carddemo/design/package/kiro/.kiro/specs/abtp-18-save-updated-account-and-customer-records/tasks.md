# Implementation plan: Save updated account and customer records (ABTP-C18)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 87 of 144, money, security and audit. Money, security or audit, so last: it touches money, personal data, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. ABTP-C18-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-152, ABTP-REQ-F-153, ABTP-REQ-F-154, ABTP-REQ-F-155, ABTP-REQ-F-156_
- [ ] 2. ABTP-C18-T2 [api] Build the services behind the screens
  - ABTP-BR-176: Use optimistic concurrency: keep a snapshot (or version) of the account and customer as fetched, re-read both inside the save transaction with a lock, and build the updated rows from the entered values only if they still match.
  - ABTP-BR-177: Persist the four dates as ISO 'YYYY-MM-DD' (or a native date type rendered that way to anything that reads the records).
  - ABTP-BR-178: Persist each phone number in the single formatted string '(AAA)PPP-LLLL' assembled from the three entered parts.
  - ABTP-BR-179: Persist the SSN as one 9-digit numeric value with no separators, joining the three entered parts.
  - ABTP-BR-180: The legacy save writes the entered group into the account ZIP position and blanks the group field; the new data model should hold group and ZIP as separate columns and the owner must decide whether to reproduce the legacy placement before migration.
  - _Requirements: ABTP-REQ-F-152, ABTP-REQ-F-153, ABTP-REQ-F-154, ABTP-REQ-F-155, ABTP-REQ-F-156_
  - _Rules: ABTP-BR-176, ABTP-BR-177, ABTP-BR-178, ABTP-BR-179, ABTP-BR-180_
  - _After: ABTP-C18-T1_
- [ ] 3. ABTP-C18-T3 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - text "Account group"
  - button "Save changes"
  - _Requirements: ABTP-REQ-F-152, ABTP-REQ-F-156_
  - _Rules: ABTP-BR-176, ABTP-BR-180_
  - _After: ABTP-C18-T2_
- [ ] 4. ABTP-C18-T4 [test-generation] Write a test for every acceptance criterion
  - 5 acceptance criteria, each a test named by its ID.
  - _Requirements: ABTP-REQ-F-152, ABTP-REQ-F-153, ABTP-REQ-F-154, ABTP-REQ-F-155, ABTP-REQ-F-156_
  - _Criteria: ABTP-C18-AC-01, ABTP-C18-AC-02, ABTP-C18-AC-03, ABTP-C18-AC-04, ABTP-C18-AC-05_
  - _After: ABTP-C18-T1, ABTP-C18-T2, ABTP-C18-T3_
- [ ] 5. ABTP-C18-T5 [compliance] Review the handling of money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-152, ABTP-REQ-F-153, ABTP-REQ-F-154, ABTP-REQ-F-155, ABTP-REQ-F-156_
  - _After: ABTP-C18-T1, ABTP-C18-T2, ABTP-C18-T3_
