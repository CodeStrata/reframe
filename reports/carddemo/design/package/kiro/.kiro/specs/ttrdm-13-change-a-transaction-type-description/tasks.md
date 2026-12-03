# Implementation plan: Change a transaction type description (TTRDM-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 54 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.

- [ ] 1. TTRDM-C13-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-107, TTRDM-REQ-F-108, TTRDM-REQ-F-109, TTRDM-REQ-F-110, TTRDM-REQ-F-111, TTRDM-REQ-F-112, TTRDM-REQ-F-113, TTRDM-REQ-F-114, TTRDM-REQ-F-115_
- [ ] 2. TTRDM-C13-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-107, TTRDM-REQ-F-109, TTRDM-REQ-F-110, TTRDM-REQ-F-111, TTRDM-REQ-F-112, TTRDM-REQ-F-115_
  - _Rules: TTRDM-BR-133, TTRDM-BR-135, TTRDM-BR-136, TTRDM-BR-137, TTRDM-BR-138, TTRDM-BR-139, TTRDM-BR-142_
  - _After: TTRDM-C13-T1_
- [ ] 3. TTRDM-C13-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-113, TTRDM-REQ-F-114_
  - _Rules: TTRDM-BR-140, TTRDM-BR-141_
  - _After: TTRDM-C13-T1_
- [ ] 4. TTRDM-C13-T4 [api] Build the services behind the screens
  - TTRDM-BR-134: Normalise the description field before validating it: trim leading and trailing spaces, and treat an empty result or a lone '*' (the legacy placeholder for an empty field) as 'not supplied'. Apply the same normalisation when comparing against the stored values.
  - _Requirements: TTRDM-REQ-F-108_
  - _Rules: TTRDM-BR-134_
  - _After: TTRDM-C13-T1, TTRDM-C13-T2, TTRDM-C13-T3_
- [ ] 5. TTRDM-C13-T5 [ui-modernization] Build the screen Transaction type details (S-TRANTYPE-DETAIL)
  - To the prototype: ui-reference/index.html#/S-TRANTYPE-DETAIL.
  - text "Description": Required: 'Transaction Desc must be supplied.'; letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.'; must differ from the stored value ignoring case and surrounding spaces, else 'No change detected with respect to database values.'. Shown under the field; nothing is saved until fixed.
  - button "Save": Offered only when there is a change to save, so 'Invalid key pressed' cannot arise.
  - button "Cancel"
  - message "Result": Save: 'Could not lock record for update' - Changes unsuccessful, try again; 'Error updating: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'; 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'. Delete: 'Please delete associated child records first:SQLCODE' with the detail - remove the type's categories first; 'Delete failed with message:SQLCODE :' with the detail - Changes unsuccessful.
  - _Requirements: TTRDM-REQ-F-107, TTRDM-REQ-F-108, TTRDM-REQ-F-109, TTRDM-REQ-F-110, TTRDM-REQ-F-111, TTRDM-REQ-F-112, TTRDM-REQ-F-113, TTRDM-REQ-F-114, TTRDM-REQ-F-115_
  - _Rules: TTRDM-BR-133, TTRDM-BR-134, TTRDM-BR-135, TTRDM-BR-136, TTRDM-BR-137, TTRDM-BR-138, TTRDM-BR-139, TTRDM-BR-140, TTRDM-BR-141, TTRDM-BR-142_
  - _After: TTRDM-C13-T2, TTRDM-C13-T3, TTRDM-C13-T4_
- [ ] 6. TTRDM-C13-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C13.json: 17 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-107, TTRDM-REQ-F-108, TTRDM-REQ-F-109, TTRDM-REQ-F-110, TTRDM-REQ-F-111, TTRDM-REQ-F-112, TTRDM-REQ-F-113, TTRDM-REQ-F-114, TTRDM-REQ-F-115_
  - _Criteria: TTRDM-C13-AC-01, TTRDM-C13-AC-02, TTRDM-C13-AC-03, TTRDM-C13-AC-04, TTRDM-C13-AC-05, TTRDM-C13-AC-06, TTRDM-C13-AC-07, TTRDM-C13-AC-08, TTRDM-C13-AC-09, TTRDM-C13-AC-10, TTRDM-C13-AC-11, TTRDM-C13-AC-12_
  - _Golden cases: TTRDM-C13-GD-01, TTRDM-C13-GD-02, TTRDM-C13-GD-03, TTRDM-C13-GD-04, TTRDM-C13-GD-05, TTRDM-C13-GD-06, TTRDM-C13-GD-07, TTRDM-C13-GD-08, TTRDM-C13-GD-09, TTRDM-C13-GD-10, TTRDM-C13-GD-11, TTRDM-C13-GD-12, TTRDM-C13-GD-13, TTRDM-C13-GD-14, TTRDM-C13-GD-15, TTRDM-C13-GD-16, TTRDM-C13-GD-17_
  - _After: TTRDM-C13-T1, TTRDM-C13-T2, TTRDM-C13-T3, TTRDM-C13-T4, TTRDM-C13-T5_
