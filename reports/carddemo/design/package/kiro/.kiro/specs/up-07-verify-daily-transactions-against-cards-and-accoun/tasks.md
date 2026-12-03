# Implementation plan: Verify daily transactions against cards and accounts (UP-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 59 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, reporting only; medium risk. Follows Validate customer date of birth: they share CVACT01Y, CVACT03Y, CVCUS01Y.

- [ ] 1. UP-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA06Y (see data-contracts.md).
  - Working records it passes or builds: CVACT02Y, CVCUS01Y, CVTRA05Y.
  - _Requirements: UP-REQ-F-024, UP-REQ-F-025, UP-REQ-F-026, UP-REQ-F-027, UP-REQ-F-028, UP-REQ-F-029, UP-REQ-F-030, UP-REQ-F-031, UP-REQ-F-032, UP-REQ-F-033, UP-REQ-F-034, UP-REQ-F-035, UP-REQ-F-036_
- [ ] 2. UP-C07-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: UP-BR-025.
  - _Requirements: UP-REQ-F-024, UP-REQ-F-027, UP-REQ-F-029, UP-REQ-F-030, UP-REQ-F-031, UP-REQ-F-026_
  - _Rules: UP-BR-023, UP-BR-025, UP-BR-026, UP-BR-027, UP-BR-029, UP-BR-030, UP-BR-031_
  - _After: UP-C07-T1_
- [ ] 3. UP-C07-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: UP-REQ-F-033, UP-REQ-F-034, UP-REQ-F-035, UP-REQ-F-028, UP-REQ-F-036_
  - _Rules: UP-BR-028, UP-BR-033, UP-BR-034, UP-BR-035, UP-BR-036_
  - _After: UP-C07-T1_
- [ ] 4. UP-C07-T4 [api] Build the service
  - UP-BR-024: A run over the day's transactions that handles one at a time, with read-only access to the card cross-reference (keyed by card number) and the account store (keyed by account ID). The customer, card and transaction stores that the legacy opens but never reads need not be accessed.
  - UP-BR-032: When the day's transactions are exhausted, the run releases its data sources and ends successfully. Running out of input is normal completion, not an error.
  - _Requirements: UP-REQ-F-025, UP-REQ-F-032_
  - _Rules: UP-BR-024, UP-BR-032_
  - _After: UP-C07-T1, UP-C07-T2, UP-C07-T3_
- [ ] 5. UP-C07-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 14 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C07.json: 11 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: UP-REQ-F-024, UP-REQ-F-025, UP-REQ-F-026, UP-REQ-F-027, UP-REQ-F-028, UP-REQ-F-029, UP-REQ-F-030, UP-REQ-F-031, UP-REQ-F-032, UP-REQ-F-033, UP-REQ-F-034, UP-REQ-F-035, UP-REQ-F-036_
  - _Criteria: UP-C07-AC-01, UP-C07-AC-02, UP-C07-AC-03, UP-C07-AC-04, UP-C07-AC-05, UP-C07-AC-06, UP-C07-AC-07, UP-C07-AC-08, UP-C07-AC-09, UP-C07-AC-10, UP-C07-AC-11, UP-C07-AC-12, UP-C07-AC-13, UP-C07-AC-14_
  - _Golden cases: UP-C07-GD-01, UP-C07-GD-02, UP-C07-GD-03, UP-C07-GD-04, UP-C07-GD-05, UP-C07-GD-06, UP-C07-GD-07, UP-C07-GD-08, UP-C07-GD-09, UP-C07-GD-10, UP-C07-GD-11_
  - _After: UP-C07-T1, UP-C07-T2, UP-C07-T3, UP-C07-T4_
- [ ] 6. UP-C07-T6 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: UP-REQ-F-024, UP-REQ-F-025, UP-REQ-F-026, UP-REQ-F-027, UP-REQ-F-028, UP-REQ-F-029, UP-REQ-F-030, UP-REQ-F-031, UP-REQ-F-032, UP-REQ-F-033, UP-REQ-F-034, UP-REQ-F-035, UP-REQ-F-036_
  - _After: UP-C07-T1, UP-C07-T2, UP-C07-T3, UP-C07-T4_
