# Feature specification: Filter the transaction type list

**Feature:** TTRDM-C03 · Transaction Type Reference Data Maintenance · Transaction Type Reference Maintenance

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TTRDM-C03)

As an online operator, I want to filter the transaction type list by type code and description text, so that I see only the transaction types I am looking for.

Lets online operators narrow the transaction type list by an exact two-digit type code and by text contained in the description. It must reject a malformed type code, tell the operator plainly when the filters match nothing, and restart the list from the first match whenever a filter changes.

**Acceptance scenarios:**

1. **Given** Type Code filter: (blank), **when** the Transaction Type List processes these inputs, **then** All transaction types are listed; no type filter is applied. (TTRDM-C03-AC-01)
2. **Given** Type Code filter: 00, **when** the Transaction Type List processes these inputs, **then** Treated as not supplied; all transaction types are listed. (TTRDM-C03-AC-02)
3. **Given** Type Code filter: A1, **when** the Transaction Type List processes these inputs, **then** Message 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER'; filter shown in red; rows cannot be selected. (TTRDM-C03-AC-03)
4. **Given** Type Code filter: 5 (one digit followed by a space), **when** the Transaction Type List processes these inputs, **then** Rejected with 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER'. (TTRDM-C03-AC-04)
5. **Given** Type Code filter: 05, **when** the Transaction Type List processes these inputs, **then** Only transaction type '05' is listed. (TTRDM-C03-AC-05)
6. **Given** Description filter: (blank), **when** the Transaction Type List processes these inputs, **then** All transaction types are listed, subject to any type-code filter (TTRDM-C03-AC-06)
7. **Given** Description filter: blank, **when** the Transaction Type List processes these inputs, **then** All types (subject to the type filter) are listed (TTRDM-C03-AC-07)
8. **Given** Type filter: '02'; Description filter: blank, **when** the transaction type list processes these inputs, **then** Transaction types with code '02' are counted (TTRDM-C03-AC-08)
9. **Given** Type filter: blank; Description filter: blank, **when** the transaction type list processes these inputs, **then** No count is made and the list is shown unfiltered (TTRDM-C03-AC-09)
10. **Given** Type filter: '99'; Transaction types with code 99: none, **when** the transaction type list processes these inputs, **then** Type filter shown in red, rows cannot be selected, message 'No Records found for these filter conditions' (TTRDM-C03-AC-10)
11. **Given** page shown: 3, no filter; type code filter entered: 02; key: Enter, **when** the transaction type list processes these inputs, **then** The list is shown from the first type matching '02', as page 1 (TTRDM-C03-AC-11)
12. **Given** type code filter applied before: blank; type code filter entered: 00; page shown: 2, **when** the transaction type list processes these inputs, **then** The filter is treated as unchanged and the list stays on page 2 (TTRDM-C03-AC-12)
13. **Given** description filter applied before: PAYMENT; description filter entered: PAYMENT, **when** the transaction type list processes these inputs, **then** The filter is unchanged and the current page position is kept (TTRDM-C03-AC-13)
14. **Given** Types exist with descriptions 'Purchase', 'Purchase Return' and 'Payment', and the operator enters ' Purchase ' as the description filter, **when** The list is submitted, **then** Only 'Purchase' and 'Purchase Return' are listed (the filter is trimmed and matched anywhere in the description as '%Purchase%') (TTRDM-C03-AC-14)
15. **Given** A type exists with description 'Purchase' and the operator enters 'purchase' as the description filter, **when** The list is submitted, **then** 'Purchase' is not matched, because letter case is matched as typed (TTRDM-C03-AC-15)
16. **Given** The operator submits a valid type-code or description filter and counting the matching transaction types fails in the database, **when** The list is submitted, **then** The input is treated as an error and the message shown is 'No Records found for these filter conditions', not 'Error reading TRANSACTION_TYPE table ' (TTRDM-C03-AC-16)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C03-N-01**: The system shall let the operator filter the list to a single type code given as a 2-digit number, treat a blank or '00' code as no filter, and reject any other entry with 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER', highlighting the field. (restates TTRDM-REQ-F-023, TTRDM-REQ-F-024, TTRDM-REQ-F-025)
- **TTRDM-C03-N-02**: The system shall let the operator filter the list to types whose description contains the entered text (trimmed, case as typed), applying no description filter when it is blank. (restates TTRDM-REQ-F-026, TTRDM-REQ-F-027)
- **TTRDM-C03-N-03**: The system shall reject filters that match no transaction type, highlighting the filter fields and showing 'No Records found for these filter conditions', including when the match count cannot be read. (restates TTRDM-REQ-F-028, TTRDM-REQ-F-029, TTRDM-REQ-F-030)
- **TTRDM-C03-N-04**: The system shall restart the list from the first matching type whenever the operator changes either filter, without counting a still-blank (or '00') filter as a change. (restates TTRDM-REQ-F-031, TTRDM-REQ-F-032)

## Requirements

### Functional requirements

- **TTRDM-REQ-F-023** (business rule): The system shall let the operator filter the list to a single type code given as a 2-digit number, treat a blank or '00' code as no filter, and reject any other entry with 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER', highlighting the field. *As built today:* When the Type Code filter is blank, low values or zeros (for example '00'), the system shall apply no type code filter and list all transaction types, subject to any description filter. Rules: TTRDM-BR-027.
- **TTRDM-REQ-F-024** (business rule): The system shall let the operator filter the list to a single type code given as a 2-digit number, treat a blank or '00' code as no filter, and reject any other entry with 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER', highlighting the field. *As built today:* If a Type Code filter is supplied that is not a 2-digit number, then the system shall reject it with 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER', show the filter field in red with the cursor on it, and protect the row selection fields. Rules: TTRDM-BR-028.
- **TTRDM-REQ-F-025** (business rule): The system shall let the operator filter the list to a single type code given as a 2-digit number, treat a blank or '00' code as no filter, and reject any other entry with 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER', highlighting the field. *As built today:* When a Type Code filter is supplied as a 2-digit number other than '00', the system shall list only the transaction type whose code equals that number. Rules: TTRDM-BR-029.
- **TTRDM-REQ-F-026** (business rule): The system shall let the operator filter the list to types whose description contains the entered text (trimmed, case as typed), applying no description filter when it is blank. *As built today:* When a description filter is entered, the system shall list only transaction types whose description contains the entered text anywhere, with surrounding spaces removed and letter case matched as typed (pattern '%text%'). Rules: TTRDM-BR-030, TTRDM-BR-031.
- **TTRDM-REQ-F-027** (business rule): The system shall let the operator filter the list to types whose description contains the entered text (trimmed, case as typed), applying no description filter when it is blank. *As built today:* When the description filter is blank, the system shall apply no description filter. Rules: TTRDM-BR-032, TTRDM-BR-033.
- **TTRDM-REQ-F-028** (business rule): The system shall reject filters that match no transaction type, highlighting the filter fields and showing 'No Records found for these filter conditions', including when the match count cannot be read. *As built today:* When the user submits a valid type code filter or a non-blank description filter, the system shall count the transaction types whose code equals the type filter and whose description contains the description text, applying each filter only when it was supplied and valid, and skipping the count when neither filter is valid. Rules: TTRDM-BR-034.
- **TTRDM-REQ-F-029** (business rule): The system shall reject filters that match no transaction type, highlighting the filter fields and showing 'No Records found for these filter conditions', including when the match count cannot be read. *As built today:* If the valid filters match no transaction type, then the system shall treat the input as an error, show each valid filter field in red with the cursor on it, protect the row selection fields, and show 'No Records found for these filter conditions'. Rules: TTRDM-BR-035.
- **TTRDM-REQ-F-030** (error handling): The system shall reject filters that match no transaction type, highlighting the filter fields and showing 'No Records found for these filter conditions', including when the match count cannot be read. *As built today:* If the count of matching transaction types fails in the database, then the system shall treat the input as an error and show 'No Records found for these filter conditions', because the prepared message 'Error reading TRANSACTION_TYPE table ' with the database code is replaced while the count stays zero. Rules: TTRDM-BR-036.
- **TTRDM-REQ-F-031** (business rule): The system shall restart the list from the first matching type whenever the operator changes either filter, without counting a still-blank (or '00') filter as a change. *As built today:* When the type code filter entered differs from the one last applied, the system shall forget its page position (first and last codes shown, page number, next-page indicator), remember the new filter and show the list again from the first matching type, counting a blank or '00' filter as unchanged when no type filter was applied before. Rules: TTRDM-BR-037.
- **TTRDM-REQ-F-032** (business rule): The system shall restart the list from the first matching type whenever the operator changes either filter, without counting a still-blank (or '00') filter as a change. *As built today:* When the description filter entered differs from the one last applied, the system shall forget its page position (first and last codes shown, page number, next-page indicator), remember the new filter and show the list again from the first matching type, counting a blank filter as unchanged when no description filter was applied before. Rules: TTRDM-BR-038.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-027 | Treat blank type code filter as no filter | business rule | WHEN the Type Code filter on the transaction type list screen is blank, low values or zeros (for example '00'), THE Transaction Type List SHALL apply no type code filter and list all transaction types (subject to any description filter). | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1096-1123, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:103-106, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:338-351, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1339-1341 |
| TTRDM-BR-028 | Reject non-numeric type code filter | business rule | WHEN a Type Code filter is supplied that is not a 2-digit number, THE Transaction Type List SHALL reject it with 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER', show the filter field in red with the cursor on it, and protect the row selection fields. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1096-1123, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:103-106, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:338-351, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1339-1341 |
| TTRDM-BR-029 | Apply numeric type code filter | business rule | WHEN a Type Code filter is supplied as a 2-digit number other than '00', THE Transaction Type List SHALL list only the transaction type whose code equals that number. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1096-1123, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:103-106, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:338-351, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1339-1341 |
| TTRDM-BR-030 | Build description filter pattern | business rule | WHEN a description filter is entered, THE Transaction Type List SHALL list only transaction types whose description contains the entered text, with surrounding spaces removed and letter case matched as typed (a LIKE match on '%text%'). | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1142-1164, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:340-350 |
| TTRDM-BR-031 | Build contains-match description filter | business rule | WHEN a description filter is entered, THE Transaction Type List SHALL trim it and list only transaction types whose description contains that text anywhere (pattern '%text%'). | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1142-1164, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:338-351 |
| TTRDM-BR-032 | Build description filter pattern | business rule | WHEN the description filter is left blank, THE Transaction Type List SHALL apply no description filter. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1142-1164, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:340-350 |
| TTRDM-BR-033 | Treat blank description as no filter | business rule | WHEN the description filter is blank, THE Transaction Type List SHALL apply no description condition. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1142-1164, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:338-351 |
| TTRDM-BR-034 | Skip filter check without valid filters | business rule | WHEN the user submits a valid type code filter (a number) or a non-blank description filter, THE transaction type list SHALL count the transaction types whose code equals the type filter and whose description contains the description text, applying each filter only when it was supplied and valid; with neither filter valid the count is skipped. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1239-1268, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1801-1840, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1096-1176, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1477-1485 |
| TTRDM-BR-035 | Reject filters matching no records | business rule | WHEN the valid filters match no transaction type, THE transaction type list SHALL treat the input as an error, show each valid filter field in red with the cursor on it, protect the row selection fields, and show 'No Records found for these filter conditions'. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1239-1268, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1801-1840, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1096-1176, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1477-1485 |
| TTRDM-BR-036 | Count transaction types matching filters | error handling | WHEN the count of matching transaction types fails in the database, THE transaction type list SHALL treat the input as an error and prepare the message 'Error reading TRANSACTION_TYPE table ' with the database code, but because the count stays zero that message is replaced by 'No Records found for these filter conditions'. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1239-1268, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1801-1840, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1096-1176, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1477-1485 |
| TTRDM-BR-037 | Detect type filter change | business rule | WHEN the type code filter entered differs from the one last applied, THE transaction type list SHALL forget its page position (first and last codes shown, page number, next-page indicator), remember the new filter and show the list again from the first matching type; a blank or '00' filter counts as unchanged when no type filter was applied before. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1125-1137, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1165-1175, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:397-410, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-678 |
| TTRDM-BR-038 | Detect description filter change | business rule | WHEN the description filter entered differs from the one last applied, THE transaction type list SHALL forget its page position (first and last codes shown, page number, next-page indicator), remember the new filter and show the list again from the first matching type; a blank filter counts as unchanged when no description filter was applied before. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1125-1137, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1165-1175, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:397-410, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-678 |

### Key entities

- TRANSACTION_TYPE (table)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSDB2RPY (working storage)
- CSDB2RWY (working storage)
- CSMSG01Y (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CVACT02Y (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- SME-175: On the transaction type list screen, what should PF3 do? One rule says it returns to the screen the user came from. Other rules say that in some cases it clears the list and shows the first page again, or treats the key press as Enter (for example, when the user came from the add/update transaction). Which behaviour takes precedence, and when? (Business analyst) On TTRDM-BR-031, TTRDM-BR-033, TTRDM-BR-027, TTRDM-BR-028, TTRDM-BR-029, TTRDM-BR-034, TTRDM-BR-036.
- SME-179: On the transaction type list, what counts as the type-code filter or the description filter having 'changed', and what check runs when the type-code filter is blank? (Business analyst) On TTRDM-BR-031, TTRDM-BR-033, TTRDM-BR-027, TTRDM-BR-028, TTRDM-BR-029, TTRDM-BR-034, TTRDM-BR-036.
- SME-180: The type-code filter's error message says it must be a 2-digit number, but only numeric entry is checked. Should exactly 2 digits be required? (Business analyst) On TTRDM-BR-031, TTRDM-BR-033, TTRDM-BR-027, TTRDM-BR-028, TTRDM-BR-029, TTRDM-BR-034, TTRDM-BR-036.
- SME-181: On the transaction type list, what should PF3 do when there is no recorded screen to return to? (Business analyst) On TTRDM-BR-031, TTRDM-BR-033, TTRDM-BR-027, TTRDM-BR-028, TTRDM-BR-029, TTRDM-BR-034, TTRDM-BR-036.
- DEF-035: Is this intended? When the filter count query fails, the database error message is unconditionally overwritten by 'No Records found for these filter conditions' because the record count is still zero, so the user is told no records matched rather than that the table could not be read. (Subject-matter expert) On TTRDM-BR-034, TTRDM-BR-035, TTRDM-BR-036.
- DEF-068: Is this intended? The code is meant to clear row actions ('D'/'U') when a filter changes (lines 991-994), but it checks the filter-changed flags before the filter edits set them. The flags are reset at the start of every exchange, so a 'D' or 'U' typed together with a new filter is kept. It is then applied to whichever record falls in that row position on the re-read first page. (Subject-matter expert) On TTRDM-BR-037, TTRDM-BR-038.

### Decision table gaps

None.
