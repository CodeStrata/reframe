# Tasks: Page through the card list (CCRM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 37 of 144, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CCRM-C02-T1 [data] Model the data the capability reads and writes. Requirements: CCRM-REQ-F-023, CCRM-REQ-F-024, CCRM-REQ-F-025, CCRM-REQ-F-026, CCRM-REQ-F-027, CCRM-REQ-F-028, CCRM-REQ-F-029, CCRM-REQ-F-030, CCRM-REQ-F-031, CCRM-REQ-F-032, CCRM-REQ-F-033, CCRM-REQ-F-034.
  - Stored records (file records, tables or entities): CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
- [ ] CCRM-C02-T2 [business-rules] Implement the business rules. Requirements: CCRM-REQ-F-024, CCRM-REQ-F-030. Rules: CCRM-BR-025, CCRM-BR-031. After: CCRM-C02-T1.
  - Keep each business rule exactly as specified.
- [ ] CCRM-C02-T3 [business-rules] Implement error handling and messages. Requirements: CCRM-REQ-F-025, CCRM-REQ-F-026, CCRM-REQ-F-027. Rules: CCRM-BR-026, CCRM-BR-027, CCRM-BR-028. After: CCRM-C02-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CCRM-C02-T4 [api] Build the services behind the screens. Requirements: CCRM-REQ-F-029, CCRM-REQ-F-034. Rules: CCRM-BR-030, CCRM-BR-036, CCRM-BR-037. After: CCRM-C02-T1, CCRM-C02-T2, CCRM-C02-T3.
  - CCRM-BR-030: Page backward with a keyset query: read cards whose number is below the current page's first card, in descending card number order, applying the filters, until 7 match. Show them in ascending order. Remember the current page's first card as the start of the next page and mark that a next page exists.
  - CCRM-BR-036: Keep a per-session 'last page shown' flag. Every request other than next page sets it to false, so the two-step end-of-list warning starts over.
  - CCRM-BR-037: This is the same reset as the 'last page shown' flag: clear it on every list action except next page. One flag in the browse session serves both rules.
- [ ] CCRM-C02-T5 [ui-modernization] Build the screen Credit cards (S-CARD-LIST). Requirements: CCRM-REQ-F-023, CCRM-REQ-F-024, CCRM-REQ-F-025, CCRM-REQ-F-026, CCRM-REQ-F-027, CCRM-REQ-F-028, CCRM-REQ-F-029, CCRM-REQ-F-030, CCRM-REQ-F-034, CCRM-REQ-F-031, CCRM-REQ-F-032, CCRM-REQ-F-033. Rules: CCRM-BR-024, CCRM-BR-025, CCRM-BR-026, CCRM-BR-027, CCRM-BR-028, CCRM-BR-029, CCRM-BR-030, CCRM-BR-031, CCRM-BR-032, CCRM-BR-033, CCRM-BR-034, CCRM-BR-035, CCRM-BR-036, CCRM-BR-037. After: CCRM-C02-T2, CCRM-C02-T3, CCRM-C02-T4.
  - To the prototype: ui-reference/index.html#/S-CARD-LIST.
  - table "Cards"
  - message "List status"
- [ ] CCRM-C02-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CCRM-REQ-F-023, CCRM-REQ-F-024, CCRM-REQ-F-025, CCRM-REQ-F-026, CCRM-REQ-F-027, CCRM-REQ-F-028, CCRM-REQ-F-029, CCRM-REQ-F-030, CCRM-REQ-F-031, CCRM-REQ-F-032, CCRM-REQ-F-033, CCRM-REQ-F-034. Criteria: CCRM-C02-AC-01, CCRM-C02-AC-02, CCRM-C02-AC-03, CCRM-C02-AC-04, CCRM-C02-AC-05, CCRM-C02-AC-06, CCRM-C02-AC-07, CCRM-C02-AC-08, CCRM-C02-AC-09. Golden cases: CCRM-C02-GD-01, CCRM-C02-GD-02, CCRM-C02-GD-03, CCRM-C02-GD-04, CCRM-C02-GD-05, CCRM-C02-GD-06, CCRM-C02-GD-07, CCRM-C02-GD-08, CCRM-C02-GD-09, CCRM-C02-GD-10. After: CCRM-C02-T1, CCRM-C02-T2, CCRM-C02-T3, CCRM-C02-T4, CCRM-C02-T5.
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C02.json: 10 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CCRM-C02-T7 [compliance] Review the handling of card data. Requirements: CCRM-REQ-F-023, CCRM-REQ-F-024, CCRM-REQ-F-025, CCRM-REQ-F-026, CCRM-REQ-F-027, CCRM-REQ-F-028, CCRM-REQ-F-029, CCRM-REQ-F-030, CCRM-REQ-F-031, CCRM-REQ-F-032, CCRM-REQ-F-033, CCRM-REQ-F-034. After: CCRM-C02-T1, CCRM-C02-T2, CCRM-C02-T3, CCRM-C02-T4, CCRM-C02-T5.
  - Check storage, logs, screens and audit against the rules.
