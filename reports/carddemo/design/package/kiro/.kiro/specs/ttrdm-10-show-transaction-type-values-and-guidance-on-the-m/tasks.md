# Implementation plan: Show transaction type values and guidance on the maintenance screen (TTRDM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 9 of 144, read-only. Read-only, so first: it touches reporting only; low risk. Follows Confirm and submit the report job: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.

- [ ] 1. TTRDM-C10-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-085, TTRDM-REQ-F-086, TTRDM-REQ-F-087, TTRDM-REQ-F-088, TTRDM-REQ-F-089, TTRDM-REQ-F-090, TTRDM-REQ-F-091, TTRDM-REQ-F-092_
- [ ] 2. TTRDM-C10-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-085, TTRDM-REQ-F-086, TTRDM-REQ-F-087, TTRDM-REQ-F-088, TTRDM-REQ-F-089, TTRDM-REQ-F-090, TTRDM-REQ-F-091, TTRDM-REQ-F-092_
  - _Rules: TTRDM-BR-108, TTRDM-BR-109, TTRDM-BR-110, TTRDM-BR-111, TTRDM-BR-112, TTRDM-BR-113, TTRDM-BR-114, TTRDM-BR-115, TTRDM-BR-116, TTRDM-BR-117, TTRDM-BR-118_
  - _After: TTRDM-C10-T1_
- [ ] 3. TTRDM-C10-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TTRDM-REQ-F-085, TTRDM-REQ-F-086, TTRDM-REQ-F-087, TTRDM-REQ-F-088, TTRDM-REQ-F-089, TTRDM-REQ-F-090, TTRDM-REQ-F-091, TTRDM-REQ-F-092_
  - _Rules: TTRDM-BR-108, TTRDM-BR-109, TTRDM-BR-110, TTRDM-BR-111, TTRDM-BR-112, TTRDM-BR-113, TTRDM-BR-114, TTRDM-BR-115, TTRDM-BR-116, TTRDM-BR-117, TTRDM-BR-118_
  - _After: TTRDM-C10-T1, TTRDM-C10-T2_
- [ ] 4. TTRDM-C10-T4 [ui-modernization] Build the screen Transaction type details (S-TRANTYPE-DETAIL)
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-DETAIL.
  - form "Find a transaction type"
  - button "Add this transaction type"
  - text "Description": Required: 'Transaction Desc must be supplied.'; letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.'; must differ from the stored value ignoring case and surrounding spaces, else 'No change detected with respect to database values.'. Shown under the field; nothing is saved until fixed.
  - button "Cancel"
  - message "Result": Save: 'Could not lock record for update' - Changes unsuccessful, try again; 'Error updating: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'; 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'. Delete: 'Please delete associated child records first:SQLCODE' with the detail - remove the type's categories first; 'Delete failed with message:SQLCODE :' with the detail - Changes unsuccessful.
  - _Requirements: TTRDM-REQ-F-085, TTRDM-REQ-F-086, TTRDM-REQ-F-087, TTRDM-REQ-F-088, TTRDM-REQ-F-089, TTRDM-REQ-F-090, TTRDM-REQ-F-091, TTRDM-REQ-F-092_
  - _Rules: TTRDM-BR-108, TTRDM-BR-109, TTRDM-BR-110, TTRDM-BR-111, TTRDM-BR-112, TTRDM-BR-113, TTRDM-BR-114, TTRDM-BR-115, TTRDM-BR-116, TTRDM-BR-117, TTRDM-BR-118_
  - _After: TTRDM-C10-T2, TTRDM-C10-T3_
- [ ] 5. TTRDM-C10-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C10.json: 14 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-085, TTRDM-REQ-F-086, TTRDM-REQ-F-087, TTRDM-REQ-F-088, TTRDM-REQ-F-089, TTRDM-REQ-F-090, TTRDM-REQ-F-091, TTRDM-REQ-F-092_
  - _Criteria: TTRDM-C10-AC-01, TTRDM-C10-AC-02, TTRDM-C10-AC-03, TTRDM-C10-AC-04, TTRDM-C10-AC-05, TTRDM-C10-AC-06, TTRDM-C10-AC-07, TTRDM-C10-AC-08, TTRDM-C10-AC-09, TTRDM-C10-AC-10, TTRDM-C10-AC-11, TTRDM-C10-AC-12_
  - _Golden cases: TTRDM-C10-GD-01, TTRDM-C10-GD-02, TTRDM-C10-GD-03, TTRDM-C10-GD-04, TTRDM-C10-GD-05, TTRDM-C10-GD-06, TTRDM-C10-GD-07, TTRDM-C10-GD-08, TTRDM-C10-GD-09, TTRDM-C10-GD-10, TTRDM-C10-GD-11, TTRDM-C10-GD-12, TTRDM-C10-GD-13, TTRDM-C10-GD-14_
  - _After: TTRDM-C10-T1, TTRDM-C10-T2, TTRDM-C10-T3, TTRDM-C10-T4_
