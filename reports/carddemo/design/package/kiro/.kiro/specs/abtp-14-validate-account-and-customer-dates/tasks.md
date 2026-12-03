# Implementation plan: Validate account and customer dates (ABTP-C14)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 24 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-EDIT.

- [ ] 1. ABTP-C14-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-111, ABTP-REQ-F-112, ABTP-REQ-F-113, ABTP-REQ-F-114, ABTP-REQ-F-115, ABTP-REQ-F-116, ABTP-REQ-F-117, ABTP-REQ-F-118, ABTP-REQ-F-119, ABTP-REQ-F-120, ABTP-REQ-F-121, ABTP-REQ-F-122, ABTP-REQ-F-123, ABTP-REQ-F-124, ABTP-REQ-F-125, ABTP-REQ-F-126_
- [ ] 2. ABTP-C14-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-111, ABTP-REQ-F-112, ABTP-REQ-F-113, ABTP-REQ-F-114, ABTP-REQ-F-115, ABTP-REQ-F-116, ABTP-REQ-F-117, ABTP-REQ-F-118, ABTP-REQ-F-119, ABTP-REQ-F-120, ABTP-REQ-F-121, ABTP-REQ-F-122, ABTP-REQ-F-123, ABTP-REQ-F-124_
  - _Rules: ABTP-BR-135, ABTP-BR-136, ABTP-BR-137, ABTP-BR-138, ABTP-BR-139, ABTP-BR-140, ABTP-BR-141, ABTP-BR-142, ABTP-BR-143, ABTP-BR-144, ABTP-BR-145, ABTP-BR-146, ABTP-BR-147, ABTP-BR-148_
  - _After: ABTP-C14-T1_
- [ ] 3. ABTP-C14-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-125, ABTP-REQ-F-126_
  - _Rules: ABTP-BR-149, ABTP-BR-150_
  - _After: ABTP-C14-T1_
- [ ] 4. ABTP-C14-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: ABTP-REQ-F-111, ABTP-REQ-F-112, ABTP-REQ-F-113, ABTP-REQ-F-114, ABTP-REQ-F-115, ABTP-REQ-F-116, ABTP-REQ-F-117, ABTP-REQ-F-118, ABTP-REQ-F-119, ABTP-REQ-F-120, ABTP-REQ-F-121, ABTP-REQ-F-122, ABTP-REQ-F-123, ABTP-REQ-F-124, ABTP-REQ-F-125, ABTP-REQ-F-126_
  - _Rules: ABTP-BR-135, ABTP-BR-136, ABTP-BR-137, ABTP-BR-138, ABTP-BR-139, ABTP-BR-140, ABTP-BR-141, ABTP-BR-142, ABTP-BR-143, ABTP-BR-144, ABTP-BR-145, ABTP-BR-146, ABTP-BR-147, ABTP-BR-148, ABTP-BR-149, ABTP-BR-150_
  - _After: ABTP-C14-T1, ABTP-C14-T2, ABTP-C14-T3_
- [ ] 5. ABTP-C14-T5 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - message "Fix these fields"
  - date "Open date": Checked as a calendar date (year, month and day each flagged): 'Open Date : Year must be supplied.', 'Open Date must be 4 digit number.', 'Open Date : Century is not valid.' (year must start 19 or 20), 'Open Date : Month must be supplied.', 'Open Date: Month must be a number between 1 and 12.', 'Open Date : Day must be supplied.', 'Open Date:day must be a number between 1 and 31.', 'Open Date:Cannot have 31 days in this month.', 'Open Date:Cannot have 30 days in this month.', 'Open Date:Not a leap year.Cannot have 29 days in this month.', then confirmed by the date service ('Open Date validation error').
  - date "Expiry date": The same calendar-date checks as Open date, with messages naming Expiry Date (e.g. 'Expiry Date : Year must be supplied.', 'Expiry Date:Not a leap year.Cannot have 29 days in this month.').
  - date "Reissue date": The same calendar-date checks as Open date, with messages naming Reissue Date (e.g. 'Reissue Date : Year must be supplied.', 'Reissue Date:Not a leap year.Cannot have 29 days in this month.').
  - date "Date of birth": The same calendar-date checks as Open date, with messages naming Date of Birth (e.g. 'Date of Birth : Year must be supplied.', 'Date of Birth:Not a leap year.Cannot have 29 days in this month.'). Must be earlier than today, otherwise day, month and year are flagged: the date cannot be in the future.
  - _Requirements: ABTP-REQ-F-111, ABTP-REQ-F-112, ABTP-REQ-F-113, ABTP-REQ-F-126_
  - _Rules: ABTP-BR-135, ABTP-BR-136, ABTP-BR-137, ABTP-BR-150_
  - _After: ABTP-C14-T2, ABTP-C14-T3, ABTP-C14-T4_
- [ ] 6. ABTP-C14-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 17 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C14.json: 16 cases, 14 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-111, ABTP-REQ-F-112, ABTP-REQ-F-113, ABTP-REQ-F-114, ABTP-REQ-F-115, ABTP-REQ-F-116, ABTP-REQ-F-117, ABTP-REQ-F-118, ABTP-REQ-F-119, ABTP-REQ-F-120, ABTP-REQ-F-121, ABTP-REQ-F-122, ABTP-REQ-F-123, ABTP-REQ-F-124, ABTP-REQ-F-125, ABTP-REQ-F-126_
  - _Criteria: ABTP-C14-AC-01, ABTP-C14-AC-02, ABTP-C14-AC-03, ABTP-C14-AC-04, ABTP-C14-AC-05, ABTP-C14-AC-06, ABTP-C14-AC-07, ABTP-C14-AC-08, ABTP-C14-AC-09, ABTP-C14-AC-10, ABTP-C14-AC-11, ABTP-C14-AC-12, ABTP-C14-AC-13, ABTP-C14-AC-14, ABTP-C14-AC-15, ABTP-C14-AC-16, ABTP-C14-AC-17_
  - _Golden cases: ABTP-C14-GD-01, ABTP-C14-GD-02, ABTP-C14-GD-03, ABTP-C14-GD-04, ABTP-C14-GD-05, ABTP-C14-GD-06, ABTP-C14-GD-07, ABTP-C14-GD-08, ABTP-C14-GD-09, ABTP-C14-GD-10, ABTP-C14-GD-11, ABTP-C14-GD-12, ABTP-C14-GD-13, ABTP-C14-GD-14, ABTP-C14-GD-15, ABTP-C14-GD-16_
  - _After: ABTP-C14-T1, ABTP-C14-T2, ABTP-C14-T3, ABTP-C14-T4, ABTP-C14-T5_
- [ ] 7. ABTP-C14-T7 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-111, ABTP-REQ-F-112, ABTP-REQ-F-113, ABTP-REQ-F-114, ABTP-REQ-F-115, ABTP-REQ-F-116, ABTP-REQ-F-117, ABTP-REQ-F-118, ABTP-REQ-F-119, ABTP-REQ-F-120, ABTP-REQ-F-121, ABTP-REQ-F-122, ABTP-REQ-F-123, ABTP-REQ-F-124, ABTP-REQ-F-125, ABTP-REQ-F-126_
  - _After: ABTP-C14-T1, ABTP-C14-T2, ABTP-C14-T3, ABTP-C14-T4, ABTP-C14-T5_
