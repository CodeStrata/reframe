# Implementation plan: Record fraud actions in the authorization fraud table (CADFM-C17)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 132 of 144, money, security and audit. Money, security or audit, so last: it touches audit, card data, personal data, record updates; high risk. Follows Decide card authorization requests: they share CIPAUDTY.

- [ ] 1. CADFM-C17-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): AUTHFRDS (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY.
  - _Requirements: CADFM-REQ-F-129, CADFM-REQ-F-130, CADFM-REQ-F-131, CADFM-REQ-F-132, CADFM-REQ-F-133, CADFM-REQ-F-134, CADFM-REQ-F-135_
- [ ] 2. CADFM-C17-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CADFM-REQ-F-129, CADFM-REQ-F-131, CADFM-REQ-F-132, CADFM-REQ-F-133_
  - _Rules: CADFM-BR-126, CADFM-BR-133, CADFM-BR-136, CADFM-BR-137, CADFM-BR-138_
  - _After: CADFM-C17-T1_
- [ ] 3. CADFM-C17-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CADFM-REQ-F-134, CADFM-REQ-F-135_
  - _Rules: CADFM-BR-128, CADFM-BR-129_
  - _After: CADFM-C17-T1_
- [ ] 4. CADFM-C17-T4 [api] Build the services behind the screens
  - CADFM-BR-134: The fraud record store needs a unique key of card number plus authorization timestamp (YY-MM-DD HH.MI.SS plus milliseconds), so that an authorization has at most one fraud record. The duplicate-key rejection on insert is what triggers the update path, so use an upsert or an insert-then-update on a unique-constraint violation.
  - CADFM-BR-135: The legacy authorization stores its time of day complemented (999999999 minus the time) so that newer authorizations sort first. The new application should store the real authorization timestamp and sort newest-first in its queries. When migrating legacy data, rebuild the timestamp from the original authorization date and 999999999 minus the complemented time, so fraud records stay linked to the right authorization.
  - _Requirements: CADFM-REQ-F-130_
  - _Rules: CADFM-BR-134, CADFM-BR-135_
  - _After: CADFM-C17-T1, CADFM-C17-T2, CADFM-C17-T3_
- [ ] 5. CADFM-C17-T5 [ui-modernization] Build the screen Authorization details (S-AUTH-DETAIL)
  - To the prototype: ui-reference/index.html#/S-AUTH-DETAIL.
  - dialog "Confirm fraud change"
  - _Requirements: CADFM-REQ-F-129, CADFM-REQ-F-130, CADFM-REQ-F-131, CADFM-REQ-F-132, CADFM-REQ-F-133, CADFM-REQ-F-134, CADFM-REQ-F-135_
  - _Rules: CADFM-BR-126, CADFM-BR-128, CADFM-BR-129, CADFM-BR-133, CADFM-BR-134, CADFM-BR-135, CADFM-BR-136, CADFM-BR-137, CADFM-BR-138_
  - _After: CADFM-C17-T2, CADFM-C17-T3, CADFM-C17-T4_
- [ ] 6. CADFM-C17-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C17.json: 7 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CADFM-REQ-F-129, CADFM-REQ-F-130, CADFM-REQ-F-131, CADFM-REQ-F-132, CADFM-REQ-F-133, CADFM-REQ-F-134, CADFM-REQ-F-135_
  - _Criteria: CADFM-C17-AC-01, CADFM-C17-AC-02, CADFM-C17-AC-03, CADFM-C17-AC-04, CADFM-C17-AC-05, CADFM-C17-AC-06, CADFM-C17-AC-07_
  - _Golden cases: CADFM-C17-GD-01, CADFM-C17-GD-02, CADFM-C17-GD-03, CADFM-C17-GD-04, CADFM-C17-GD-05, CADFM-C17-GD-06, CADFM-C17-GD-07_
  - _After: CADFM-C17-T1, CADFM-C17-T2, CADFM-C17-T3, CADFM-C17-T4, CADFM-C17-T5_
- [ ] 7. CADFM-C17-T7 [compliance] Review the handling of audit, card data, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CADFM-REQ-F-129, CADFM-REQ-F-130, CADFM-REQ-F-131, CADFM-REQ-F-132, CADFM-REQ-F-133, CADFM-REQ-F-134, CADFM-REQ-F-135_
  - _After: CADFM-C17-T1, CADFM-C17-T2, CADFM-C17-T3, CADFM-C17-T4, CADFM-C17-T5_
