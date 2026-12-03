# Design: Filter the transaction type list (TTRDM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Lets online operators narrow the transaction type list by an exact two-digit type code and by text contained in the description. It must reject a malformed type code, tell the operator plainly when the filters match nothing, and restart the list from the first match whenever a filter changes.

Runs as online. Journeys: J17.

## Screens and components

### Transaction types (S-TRANTYPE-LIST)

Browse, filter and maintain the transaction type reference table in one place: filter by code or description, page through the table, edit a description in its row or delete a type after a confirmation, and start adding a new type.

Prototype: `ui-reference/index.html#/S-TRANTYPE-LIST`. Replaces the legacy screens CTRTLIA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Type code | text | Optional 2-digit type code; blank or 00 lists all types | If supplied, must be a 2-digit number: 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER' (shown under the field, field marked in error and focus moved to it; row actions disabled until fixed). |  | TTRDM-REQ-F-023, TTRDM-REQ-F-024, TTRDM-REQ-F-025, TTRDM-REQ-F-031 |
| Description contains | search | Text found anywhere in the description, surrounding spaces trimmed, matched as typed; blank means no description filter |  |  | TTRDM-REQ-F-026, TTRDM-REQ-F-027, TTRDM-REQ-F-032 |
| Apply filters | button | Re-reads the table from the first page with the new filters; a row edit or delete in progress is cancelled, never saved | On a filter error the message says what to fix; the current page is re-read only when neither filter was rejected. |  | TTRDM-REQ-F-028 |
| No matching transaction types | message | Error under the filters, linked to the filter fields, with no other information message | When the filters match nothing: 'No Records found for these filter conditions' (filter fields marked, focus on the first) - change or clear the filters; when nothing matches on the first page: 'No records found for this search condition.'; when the count cannot be read: 'Error reading TRANSACTION_TYPE table' with the database code. |  | TTRDM-REQ-F-029, TTRDM-REQ-F-030 |


## Data models

#### TRANSACTION_TYPE

Table of COTRTLIC. Source: `app/app-transaction-type-db2/ddl/TRNTYPE.ddl`.

Table `TRANSACTION_TYPE`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TR_TYPE | primary | CHAR(2) NOT NULL | text, 2 characters |  |  |  |
| TR_DESCRIPTION |  | VARCHAR(50) NOT NULL | text, 50 characters |  |  |  |

Host variables: copybook DCLTRTYP, declared as the table is.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.

- COCOM01Y (working storage of COTRTLIC): see data-contracts.md.
- COTTL01Y (working storage of COTRTLIC): see data-contracts.md.
- CSDAT01Y (working storage of COTRTLIC): see data-contracts.md.
- CSDB2RPY (working storage of COTRTLIC): see data-contracts.md.
- CSDB2RWY (working storage of COTRTLIC): see data-contracts.md.
- CSMSG01Y (working storage of COTRTLIC): see data-contracts.md.
- CSSTRPFY (working storage of COTRTLIC): see data-contracts.md.
- CSUSR01Y (working storage of COTRTLIC): see data-contracts.md.
- CVACT02Y (working storage of COTRTLIC): see data-contracts.md.
- CVCRD01Y (working storage of COTRTLIC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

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

### Worked examples

- TTRDM-BR-027: Type Code filter = (blank) → All transaction types are listed; no type filter is applied.
- TTRDM-BR-027: Type Code filter = 00 → Treated as not supplied; all transaction types are listed.
- TTRDM-BR-028: Type Code filter = A1 → Message 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER'; filter shown in red; rows cannot be selected.
- TTRDM-BR-028: Type Code filter = 5 (one digit followed by a space) → Rejected with 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER'.
- TTRDM-BR-029: Type Code filter = 05 → Only transaction type '05' is listed.
- TTRDM-BR-032: Description filter = (blank) → All transaction types are listed, subject to any type-code filter
- TTRDM-BR-033: Description filter = blank → All types (subject to the type filter) are listed
- TTRDM-BR-034: Type filter = '02'; Description filter = blank → Transaction types with code '02' are counted
- TTRDM-BR-034: Type filter = blank; Description filter = blank → No count is made and the list is shown unfiltered
- TTRDM-BR-035: Type filter = '99'; Transaction types with code 99 = none → Type filter shown in red, rows cannot be selected, message 'No Records found for these filter conditions'
- TTRDM-BR-037: page shown = 3, no filter; type code filter entered = 02; key = Enter → The list is shown from the first type matching '02', as page 1
- TTRDM-BR-037: type code filter applied before = blank; type code filter entered = 00; page shown = 2 → The filter is treated as unchanged and the list stays on page 2
- TTRDM-BR-038: description filter applied before = PAYMENT; description filter entered = PAYMENT → The filter is unchanged and the current page position is kept

## Decision tables

#### Type code and description filter handling

| Type Code filter | Description filter | Valid filters match a type | Filter applied or input rejected | Rule |
|---|---|---|---|---|
| blank, low values or '00' | - | - | No type code filter | TTRDM-BR-027 |
| not a 2-digit number | - | - | Reject 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER'; field red; row selections protected | TTRDM-BR-028 |
| 2-digit number other than '00' | - | - | List only the type with that code | TTRDM-BR-029 |
| - | entered | - | List types whose description contains the trimmed text ('%text%') | TTRDM-BR-030 |
| - | blank | - | No description filter | TTRDM-BR-032 |
| valid number, or not supplied | non-blank, or blank | no | Error 'No Records found for these filter conditions'; valid filter fields red; row selections protected | TTRDM-BR-035 |


## Design notes

None.

## Open questions

- SME-175: On the transaction type list screen, what should PF3 do? One rule says it returns to the screen the user came from. Other rules say that in some cases it clears the list and shows the first page again, or treats the key press as Enter (for example, when the user came from the add/update transaction). Which behaviour takes precedence, and when? (Business analyst) On TTRDM-BR-031, TTRDM-BR-033, TTRDM-BR-027, TTRDM-BR-028, TTRDM-BR-029, TTRDM-BR-034, TTRDM-BR-036.
- SME-179: On the transaction type list, what counts as the type-code filter or the description filter having 'changed', and what check runs when the type-code filter is blank? (Business analyst) On TTRDM-BR-031, TTRDM-BR-033, TTRDM-BR-027, TTRDM-BR-028, TTRDM-BR-029, TTRDM-BR-034, TTRDM-BR-036.
- SME-180: The type-code filter's error message says it must be a 2-digit number, but only numeric entry is checked. Should exactly 2 digits be required? (Business analyst) On TTRDM-BR-031, TTRDM-BR-033, TTRDM-BR-027, TTRDM-BR-028, TTRDM-BR-029, TTRDM-BR-034, TTRDM-BR-036.
- SME-181: On the transaction type list, what should PF3 do when there is no recorded screen to return to? (Business analyst) On TTRDM-BR-031, TTRDM-BR-033, TTRDM-BR-027, TTRDM-BR-028, TTRDM-BR-029, TTRDM-BR-034, TTRDM-BR-036.
- DEF-035: Is this intended? When the filter count query fails, the database error message is unconditionally overwritten by 'No Records found for these filter conditions' because the record count is still zero, so the user is told no records matched rather than that the table could not be read. (Subject-matter expert) On TTRDM-BR-034, TTRDM-BR-035, TTRDM-BR-036.
- DEF-068: Is this intended? The code is meant to clear row actions ('D'/'U') when a filter changes (lines 991-994), but it checks the filter-changed flags before the filter edits set them. The flags are reset at the start of every exchange, so a 'D' or 'U' typed together with a new filter is kept. It is then applied to whichever record falls in that row position on the re-read first page. (Subject-matter expert) On TTRDM-BR-037, TTRDM-BR-038.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (16 in all).