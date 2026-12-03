# Feature specification: Select a card to view or update

**Feature:** CCRM-C03 · Credit Card Record Management · Credit Card Record Management

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CCRM-C03)

As a card operations user, I want to mark one card in the list with 'S' or 'U', so that I can open that card's details or update it.

From the card list, card operations users mark exactly one card with 'S' to view its details or 'U' to update it, and the system opens that card for the right account. It must never open a card when more than one row is marked, when a row has an action code other than 'S' or 'U', or when a filter is invalid.

**Acceptance scenarios:**

1. **Given** Row 4 action: S; Other rows: blank, **when** the card list processes these inputs, **then** Row 4 is the selected card and its details are opened (CCRM-C03-AC-01)
2. **Given** Row 2 action: S; Row 5 action: U; Key: Enter, **when** the card list processes these inputs, **then** Message 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE'; rows 2 and 5 shown in red; the list stays on screen (CCRM-C03-AC-02)
3. **Given** Row 3 action: X; Key: Enter, **when** the card list processes these inputs, **then** Row 3 shown in red with message 'INVALID ACTION CODE'; no transfer (CCRM-C03-AC-03)
4. **Given** Row 1 action: S; Row 2 action: U; Row 4 action: X, **when** the card list processes these inputs, **then** Message stays 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE'; rows 1, 2 and 4 shown in red (CCRM-C03-AC-04)
5. **Given** Row 3 selection: X, **when** the Card List screen processes these inputs, **then** Row 3 selection is red with 'INVALID ACTION CODE'; the cursor is placed on it. (CCRM-C03-AC-05)
6. **Given** Row 1 selection: S; Row 2 selection: U, **when** the Card List screen processes these inputs, **then** Rows 1 and 2 selection fields are red with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE'. (CCRM-C03-AC-06)
7. **Given** Account filter: ABC12345678; Row 2 action: S; Row 5 action: U, **when** the card list processes these inputs, **then** Only 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' is shown; the selections are not checked (CCRM-C03-AC-07)
8. **Given** The card list shows valid filters (or none), row 2 holds account 00000000001 and card 4111111111111111 with action 'U', and every other row's action is blank, **when** The user presses Enter, **then** The card update screen opens for account 00000000001 and card 4111111111111111, and the card list is not redisplayed (CCRM-C03-AC-08)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C03-N-01**: When exactly one card is marked 'S' and the filters are valid, the system shall open that card's details for its account and card number. (restates CCRM-REQ-F-035)
- **CCRM-C03-N-02**: When exactly one card is marked 'U' and the filters are valid, the system shall open that card for update with its account and card number. (restates CCRM-REQ-F-036)
- **CCRM-C03-N-03**: If more than one card is marked, the system shall open nothing, highlight every marked row for correction and show 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE'. (restates CCRM-REQ-F-037, CCRM-REQ-F-039)
- **CCRM-C03-N-04**: If a row holds an action code other than 'S', 'U' or blank, the system shall open nothing, highlight that row for correction and show 'INVALID ACTION CODE' unless another error is already shown. (restates CCRM-REQ-F-038, CCRM-REQ-F-039)
- **CCRM-C03-N-05**: The system shall check the row action codes only when both filters are valid. (restates CCRM-REQ-F-040)
- **CCRM-C03-N-06**: The system shall treat any card list action other than exit, previous page or next page as a submit. (restates CCRM-REQ-F-041)

## Requirements

### Functional requirements

- **CCRM-REQ-F-035** (business rule): When exactly one card is marked 'S' and the filters are valid, the system shall open that card's details for its account and card number. *As built today:* When the user presses Enter on the card list with no input errors and exactly one row marked 'S', the system shall transfer to the card detail program 'COCRDSLC', passing that row's account number and card number. Rules: CCRM-BR-038, CCRM-BR-039.
- **CCRM-REQ-F-036** (business rule): When exactly one card is marked 'U' and the filters are valid, the system shall open that card for update with its account and card number. *As built today:* When the user presses Enter on the card list with no input errors and exactly one row marked 'U', the system shall transfer to the card update program 'COCRDUPC', passing that row's account number and card number. Rules: CCRM-BR-040, CCRM-BR-039.
- **CCRM-REQ-F-037** (business rule): If more than one card is marked, the system shall open nothing, highlight every marked row for correction and show 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE'. *As built today:* If both filters are valid and more than one card row is marked 'S' or 'U', then the system shall reject the request with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE', show every marked row in red, transfer to no other screen and redisplay the list. Rules: CCRM-BR-041.
- **CCRM-REQ-F-038** (business rule): If a row holds an action code other than 'S', 'U' or blank, the system shall open nothing, highlight that row for correction and show 'INVALID ACTION CODE' unless another error is already shown. *As built today:* If both filters are valid and a card row holds an action code other than 'S', 'U' or blank, then the system shall show that row in red and reject the request with 'INVALID ACTION CODE', unless another error message is already set. Rules: CCRM-BR-042.
- **CCRM-REQ-F-039** (formatting): If more than one card is marked, the system shall open nothing, highlight every marked row for correction and show 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE'. If a row holds an action code other than 'S', 'U' or blank, the system shall open nothing, highlight that row for correction and show 'INVALID ACTION CODE' unless another error is already shown. *As built today:* When a row with a card had a selection error (more than one row selected, or a code other than 'S' or 'U'), the system shall show that row's selection field in red and keep it enterable. Rules: CCRM-BR-043.
- **CCRM-REQ-F-040** (business rule): The system shall check the row action codes only when both filters are valid. *As built today:* If the account or card filter has failed its check, then the system shall skip checking the row action codes. Rules: CCRM-BR-044.
- **CCRM-REQ-F-041** (legacy interaction): The system shall treat any card list action other than exit, previous page or next page as a submit. *As built today:* When the user presses any key other than Enter, PF3, PF7 or PF8 on the card list (for example PF5), the system shall treat it as Enter. Rules: CCRM-BR-045.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CCRM-BR-038 | Routing of selected card to detail view or update program | legacy interaction | WHEN the user presses Enter on the card list with no input errors and exactly one row marked 'S', THE Card List SHALL transfer to the card detail program 'COCRDSLC', passing that row's account number and card number. | medium | app/cbl/COCRDLIC.cbl:514-569, app/cbl/COCRDLIC.cbl:195-210, app/cbl/COCRDLIC.cbl:1073-1115, app/cbl/COCRDLIC.cbl:252-260 |
| CCRM-BR-039 | Validate each row action code | business rule | WHEN exactly one card row is marked 'S' (view) or 'U' (update), blank rows are ignored and no error was found, THE card list SHALL take that row as the selected card. | high | app/cbl/COCRDLIC.cbl:1073-1121, app/cbl/COCRDLIC.cbl:72-88, app/cbl/COCRDLIC.cbl:123-126, app/cbl/COCRDLIC.cbl:418-438 |
| CCRM-BR-040 | Routing of selected card to detail view or update program | legacy interaction | WHEN the user presses Enter on the card list with no input errors and exactly one row marked 'U', THE Card List SHALL transfer to the card update program 'COCRDUPC', passing that row's account number and card number. | medium | app/cbl/COCRDLIC.cbl:514-569, app/cbl/COCRDLIC.cbl:195-210, app/cbl/COCRDLIC.cbl:1073-1115, app/cbl/COCRDLIC.cbl:252-260 |
| CCRM-BR-041 | Reject multiple row selections | business rule | WHEN both filters are valid and more than one card row is marked 'S' or 'U', THE card list SHALL reject the request with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE', show every marked row in red, transfer to no other screen and redisplay the list. | high | app/cbl/COCRDLIC.cbl:1073-1121, app/cbl/COCRDLIC.cbl:72-88, app/cbl/COCRDLIC.cbl:123-126, app/cbl/COCRDLIC.cbl:418-438 |
| CCRM-BR-042 | Validate each row action code | business rule | WHEN both filters are valid and a card row holds an action code other than 'S', 'U' or blank, THE card list SHALL show that row in red and reject the request with 'INVALID ACTION CODE', unless another error message is already set. | high | app/cbl/COCRDLIC.cbl:1073-1121, app/cbl/COCRDLIC.cbl:72-88, app/cbl/COCRDLIC.cbl:123-126, app/cbl/COCRDLIC.cbl:418-438 |
| CCRM-BR-043 | Selection rows protected when empty or after filter error | formatting | WHEN a row with a card had a selection error (more than one row selected, or a code other than 'S' or 'U'), THE Card List screen SHALL show that row's selection field in red and keep it enterable. | medium | app/cbl/COCRDLIC.cbl:748-832, app/cbl/COCRDLIC.cbl:1017-1020, app/cbl/COCRDLIC.cbl:1052-1055, app/cbl/COCRDLIC.cbl:1084-1113 |
| CCRM-BR-044 | Reject multiple row selections | business rule | WHEN the account or card filter has failed its check, THE card list SHALL skip checking the row action codes. | high | app/cbl/COCRDLIC.cbl:1073-1121, app/cbl/COCRDLIC.cbl:72-88, app/cbl/COCRDLIC.cbl:123-126, app/cbl/COCRDLIC.cbl:418-438 |
| CCRM-BR-045 | Function key handling and exit to main menu | legacy interaction | WHEN the user presses any key other than Enter, PF3, PF7 or PF8 on the card list (for example PF5), THE card list SHALL treat it as Enter. | high | app/cbl/COCRDLIC.cbl:363-414, app/cbl/COCRDLIC.cbl:119-120, app/cbl/COCRDLIC.cbl:187-188, app/cpy/CSSTRPFY.cpy:38-39 |

### Key entities

- CVACT02Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- SME-096: The card list filter messages ask for an 11-digit account number and a 16-digit card number, but the screen only checks that the entries are numeric. Should the digit length be enforced? (Card operations business analyst) On CCRM-BR-042, CCRM-BR-044.
- SME-102: On the card list, the first selection row is handled slightly differently from rows 2 to 7 (screen attribute and cursor). Is this an accident, and should row 1 behave exactly like the other rows? (Application subject-matter expert) On CCRM-BR-043.
- DEF-178: Is this intended? Row 1 is handled differently from rows 2-7: it is protected with a different attribute, gets a '*' marker when blank, and never receives the cursor on error; and a stray 'I' after row 4's protect statement also moves the attribute into the loop counter. (Subject-matter expert) On CCRM-BR-043.

### Decision table gaps

None.
