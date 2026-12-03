# Tasks: Record fraud actions in the authorization fraud table (CADFM-C17)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 132 of 144, money, security and audit. Money, security or audit, so last: it touches audit, card data, personal data, record updates; high risk. Follows Decide card authorization requests: they share CIPAUDTY.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CADFM-C17-T1 [data] Model the data the capability reads and writes. Requirements: CADFM-REQ-F-129, CADFM-REQ-F-130, CADFM-REQ-F-131, CADFM-REQ-F-132, CADFM-REQ-F-133, CADFM-REQ-F-134, CADFM-REQ-F-135.
  - Stored records (file records, tables or entities): AUTHFRDS (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY.
- [ ] CADFM-C17-T2 [business-rules] Implement the business rules. Requirements: CADFM-REQ-F-129, CADFM-REQ-F-131, CADFM-REQ-F-132, CADFM-REQ-F-133. Rules: CADFM-BR-126, CADFM-BR-133, CADFM-BR-136, CADFM-BR-137, CADFM-BR-138. After: CADFM-C17-T1.
  - Keep each business rule exactly as specified.
- [ ] CADFM-C17-T3 [business-rules] Implement error handling and messages. Requirements: CADFM-REQ-F-134, CADFM-REQ-F-135. Rules: CADFM-BR-128, CADFM-BR-129. After: CADFM-C17-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CADFM-C17-T4 [api] Build the services behind the screens. Requirements: CADFM-REQ-F-130. Rules: CADFM-BR-134, CADFM-BR-135. After: CADFM-C17-T1, CADFM-C17-T2, CADFM-C17-T3.
  - CADFM-BR-134: The fraud record store needs a unique key of card number plus authorization timestamp (YY-MM-DD HH.MI.SS plus milliseconds), so that an authorization has at most one fraud record. The duplicate-key rejection on insert is what triggers the update path, so use an upsert or an insert-then-update on a unique-constraint violation.
  - CADFM-BR-135: The legacy authorization stores its time of day complemented (999999999 minus the time) so that newer authorizations sort first. The new application should store the real authorization timestamp and sort newest-first in its queries. When migrating legacy data, rebuild the timestamp from the original authorization date and 999999999 minus the complemented time, so fraud records stay linked to the right authorization.
- [ ] CADFM-C17-T5 [ui-modernization] Build the screen Authorization details (S-AUTH-DETAIL). Requirements: CADFM-REQ-F-129, CADFM-REQ-F-130, CADFM-REQ-F-131, CADFM-REQ-F-132, CADFM-REQ-F-133, CADFM-REQ-F-134, CADFM-REQ-F-135. Rules: CADFM-BR-126, CADFM-BR-128, CADFM-BR-129, CADFM-BR-133, CADFM-BR-134, CADFM-BR-135, CADFM-BR-136, CADFM-BR-137, CADFM-BR-138. After: CADFM-C17-T2, CADFM-C17-T3, CADFM-C17-T4.
  - To the prototype: ui-reference/index.html#/S-AUTH-DETAIL.
  - dialog "Confirm fraud change"
- [ ] CADFM-C17-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CADFM-REQ-F-129, CADFM-REQ-F-130, CADFM-REQ-F-131, CADFM-REQ-F-132, CADFM-REQ-F-133, CADFM-REQ-F-134, CADFM-REQ-F-135. Criteria: CADFM-C17-AC-01, CADFM-C17-AC-02, CADFM-C17-AC-03, CADFM-C17-AC-04, CADFM-C17-AC-05, CADFM-C17-AC-06, CADFM-C17-AC-07. Golden cases: CADFM-C17-GD-01, CADFM-C17-GD-02, CADFM-C17-GD-03, CADFM-C17-GD-04, CADFM-C17-GD-05, CADFM-C17-GD-06, CADFM-C17-GD-07. After: CADFM-C17-T1, CADFM-C17-T2, CADFM-C17-T3, CADFM-C17-T4, CADFM-C17-T5.
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C17.json: 7 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CADFM-C17-T7 [compliance] Review the handling of audit, card data, personal data. Requirements: CADFM-REQ-F-129, CADFM-REQ-F-130, CADFM-REQ-F-131, CADFM-REQ-F-132, CADFM-REQ-F-133, CADFM-REQ-F-134, CADFM-REQ-F-135. After: CADFM-C17-T1, CADFM-C17-T2, CADFM-C17-T3, CADFM-C17-T4, CADFM-C17-T5.
  - Check storage, logs, screens and audit against the rules.
