# Implementation plan: Import the migration file into normalized target files (BMDEI-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 109 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. BMDEI-C03-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
  - _Requirements: BMDEI-REQ-F-018, BMDEI-REQ-F-019, BMDEI-REQ-F-020, BMDEI-REQ-F-021, BMDEI-REQ-F-022, BMDEI-REQ-F-023, BMDEI-REQ-F-024, BMDEI-REQ-F-025, BMDEI-REQ-F-026, BMDEI-REQ-F-027, BMDEI-REQ-N-002, BMDEI-REQ-F-028, BMDEI-REQ-F-029, BMDEI-REQ-F-030, BMDEI-REQ-F-031_
- [ ] 2. BMDEI-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: BMDEI-BR-036.
  - _Requirements: BMDEI-REQ-N-002, BMDEI-REQ-F-028, BMDEI-REQ-F-022, BMDEI-REQ-F-023, BMDEI-REQ-F-029, BMDEI-REQ-F-030, BMDEI-REQ-F-031_
  - _Rules: BMDEI-BR-024, BMDEI-BR-025, BMDEI-BR-026, BMDEI-BR-028, BMDEI-BR-032, BMDEI-BR-033, BMDEI-BR-034, BMDEI-BR-035, BMDEI-BR-036_
  - _After: BMDEI-C03-T1_
- [ ] 3. BMDEI-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: BMDEI-REQ-F-020, BMDEI-REQ-F-021_
  - _Rules: BMDEI-BR-022, BMDEI-BR-023_
  - _After: BMDEI-C03-T1_
- [ ] 4. BMDEI-C03-T4 [api] Build the scheduled job
  - BMDEI-BR-019: Before loading, create new, empty target stores for customers, accounts, card cross-references and transactions, dedicated to this import run (for example, staging tables or files per run).
  - BMDEI-BR-020: Also create a new import error log for the run, holding one entry per rejected record.
  - BMDEI-BR-021: A scheduled batch job that takes the migration file produced by the export job as read-only input and writes to the target stores and error log.
  - BMDEI-BR-024: Read the migration file sequentially in sequence-number order until end of data, adding 1 to a run-level 'total read' counter for each record before dispatching it.
  - BMDEI-BR-026: Dispatch on the record-type code: 'C', 'A', 'X', 'T', 'D' go to their mappers and any other code goes to the unknown-record handler.
  - BMDEI-BR-027: Map a type 'C' record field by field onto a newly initialised customer and insert it into the customer target store.
  - BMDEI-BR-028: Map a type 'A' record field by field onto a newly initialised account, insert it into the account target store and add 1 to Accounts Imported once the insert succeeds.
  - BMDEI-BR-029: Type 'A' records are written to the account target store, using the field mapping of the account mapper.
  - BMDEI-BR-030: Map a type 'X' record onto a newly initialised cross-reference (card number, customer id, account id) and insert it into the cross-reference target store.
  - BMDEI-BR-031: Map a type 'T' record field by field onto a newly initialised transaction and insert it into the transaction target store.
  - _Requirements: BMDEI-REQ-F-018, BMDEI-REQ-F-019, BMDEI-REQ-F-024, BMDEI-REQ-F-025, BMDEI-REQ-F-026, BMDEI-REQ-F-027_
  - _Rules: BMDEI-BR-019, BMDEI-BR-020, BMDEI-BR-021, BMDEI-BR-027, BMDEI-BR-028, BMDEI-BR-029, BMDEI-BR-030, BMDEI-BR-031_
  - _After: BMDEI-C03-T1, BMDEI-C03-T2, BMDEI-C03-T3_
- [ ] 5. BMDEI-C03-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 21 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/BMDEI-C03.json: 15 cases, 10 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: BMDEI-REQ-F-018, BMDEI-REQ-F-019, BMDEI-REQ-F-020, BMDEI-REQ-F-021, BMDEI-REQ-F-022, BMDEI-REQ-F-023, BMDEI-REQ-F-024, BMDEI-REQ-F-025, BMDEI-REQ-F-026, BMDEI-REQ-F-027, BMDEI-REQ-N-002, BMDEI-REQ-F-028, BMDEI-REQ-F-029, BMDEI-REQ-F-030, BMDEI-REQ-F-031_
  - _Criteria: BMDEI-C03-AC-01, BMDEI-C03-AC-02, BMDEI-C03-AC-03, BMDEI-C03-AC-04, BMDEI-C03-AC-05, BMDEI-C03-AC-06, BMDEI-C03-AC-07, BMDEI-C03-AC-08, BMDEI-C03-AC-09, BMDEI-C03-AC-10, BMDEI-C03-AC-11, BMDEI-C03-AC-12, BMDEI-C03-AC-13, BMDEI-C03-AC-14, BMDEI-C03-AC-15, BMDEI-C03-AC-16, BMDEI-C03-AC-17, BMDEI-C03-AC-18, BMDEI-C03-AC-19, BMDEI-C03-AC-20, BMDEI-C03-AC-21_
  - _Golden cases: BMDEI-C03-GD-01, BMDEI-C03-GD-02, BMDEI-C03-GD-03, BMDEI-C03-GD-04, BMDEI-C03-GD-05, BMDEI-C03-GD-06, BMDEI-C03-GD-07, BMDEI-C03-GD-08, BMDEI-C03-GD-09, BMDEI-C03-GD-10, BMDEI-C03-GD-11, BMDEI-C03-GD-12, BMDEI-C03-GD-13, BMDEI-C03-GD-14, BMDEI-C03-GD-15_
  - _After: BMDEI-C03-T1, BMDEI-C03-T2, BMDEI-C03-T3, BMDEI-C03-T4_
- [ ] 6. BMDEI-C03-T6 [compliance] Review the handling of card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: BMDEI-REQ-F-018, BMDEI-REQ-F-019, BMDEI-REQ-F-020, BMDEI-REQ-F-021, BMDEI-REQ-F-022, BMDEI-REQ-F-023, BMDEI-REQ-F-024, BMDEI-REQ-F-025, BMDEI-REQ-F-026, BMDEI-REQ-F-027, BMDEI-REQ-N-002, BMDEI-REQ-F-028, BMDEI-REQ-F-029, BMDEI-REQ-F-030, BMDEI-REQ-F-031_
  - _After: BMDEI-C03-T1, BMDEI-C03-T2, BMDEI-C03-T3, BMDEI-C03-T4_
