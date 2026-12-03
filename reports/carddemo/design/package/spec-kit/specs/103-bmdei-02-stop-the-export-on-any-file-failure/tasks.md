# Tasks: Stop the export on any file failure (BMDEI-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 47 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Validate customer date of birth: they share CVACT01Y, CVACT03Y, CVCUS01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] BMDEI-C02-T1 [data] Model the data the capability reads and writes. Requirements: BMDEI-REQ-F-015, BMDEI-REQ-F-016, BMDEI-REQ-F-017.
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
- [ ] BMDEI-C02-T2 [business-rules] Implement error handling and messages. Requirements: BMDEI-REQ-F-015, BMDEI-REQ-F-016, BMDEI-REQ-F-017. Rules: BMDEI-BR-016, BMDEI-BR-017, BMDEI-BR-018. After: BMDEI-C02-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] BMDEI-C02-T3 [api] Build the scheduled job. Requirements: BMDEI-REQ-F-015, BMDEI-REQ-F-016, BMDEI-REQ-F-017. Rules: BMDEI-BR-016, BMDEI-BR-017, BMDEI-BR-018. After: BMDEI-C02-T1, BMDEI-C02-T2.
  - Build the scheduled job: CBEXPORT in the legacy source.
- [ ] BMDEI-C02-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: BMDEI-REQ-F-015, BMDEI-REQ-F-016, BMDEI-REQ-F-017. Criteria: BMDEI-C02-AC-01, BMDEI-C02-AC-02, BMDEI-C02-AC-03, BMDEI-C02-AC-04, BMDEI-C02-AC-05, BMDEI-C02-AC-06. Golden cases: BMDEI-C02-GD-01, BMDEI-C02-GD-02, BMDEI-C02-GD-03, BMDEI-C02-GD-04, BMDEI-C02-GD-05. After: BMDEI-C02-T1, BMDEI-C02-T2, BMDEI-C02-T3.
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/BMDEI-C02.json: 5 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] BMDEI-C02-T5 [compliance] Review the handling of card data, personal data. Requirements: BMDEI-REQ-F-015, BMDEI-REQ-F-016, BMDEI-REQ-F-017. After: BMDEI-C02-T1, BMDEI-C02-T2, BMDEI-C02-T3.
  - Check storage, logs, screens and audit against the rules.
