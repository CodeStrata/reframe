# Requirements: Select a card to view or update (CCRM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Credit Card Record Management · Credit Card Record Management · runs as online · risk medium

## Introduction

From the card list, card operations users mark exactly one card with 'S' to view its details or 'U' to update it, and the system opens that card for the right account. It must never open a card when more than one row is marked, when a row has an action code other than 'S' or 'U', or when a filter is invalid.

**User story:** As a card operations user, I want to mark one card in the list with 'S' or 'U', so that I can open that card's details or update it.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C03-N-01**: When exactly one card is marked 'S' and the filters are valid, the system shall open that card's details for its account and card number. (restates CCRM-REQ-F-035)
- **CCRM-C03-N-02**: When exactly one card is marked 'U' and the filters are valid, the system shall open that card for update with its account and card number. (restates CCRM-REQ-F-036)
- **CCRM-C03-N-03**: If more than one card is marked, the system shall open nothing, highlight every marked row for correction and show 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE'. (restates CCRM-REQ-F-037, CCRM-REQ-F-039)
- **CCRM-C03-N-04**: If a row holds an action code other than 'S', 'U' or blank, the system shall open nothing, highlight that row for correction and show 'INVALID ACTION CODE' unless another error is already shown. (restates CCRM-REQ-F-038, CCRM-REQ-F-039)
- **CCRM-C03-N-05**: The system shall check the row action codes only when both filters are valid. (restates CCRM-REQ-F-040)
- **CCRM-C03-N-06**: The system shall treat any card list action other than exit, previous page or next page as a submit. (restates CCRM-REQ-F-041)

## Requirements

### Requirement 1: CCRM-REQ-F-035 (business rule)

**Business need (CCRM-C03-N-01):** When exactly one card is marked 'S' and the filters are valid, the system shall open that card's details for its account and card number.

**As built today:** When the user presses Enter on the card list with no input errors and exactly one row marked 'S', the system shall transfer to the card detail program 'COCRDSLC', passing that row's account number and card number.

#### Acceptance criteria

1. When the user presses Enter on the card list with no input errors and exactly one row marked 'S', the system shall transfer to the card detail program 'COCRDSLC', passing that row's account number and card number. (rules CCRM-BR-038, CCRM-BR-039)
2. GIVEN Row 4 action: S; Other rows: blank WHEN the card list processes these inputs THEN Row 4 is the selected card and its details are opened (CCRM-C03-AC-01; CCRM-BR-039)

### Requirement 2: CCRM-REQ-F-036 (business rule)

**Business need (CCRM-C03-N-02):** When exactly one card is marked 'U' and the filters are valid, the system shall open that card for update with its account and card number.

**As built today:** When the user presses Enter on the card list with no input errors and exactly one row marked 'U', the system shall transfer to the card update program 'COCRDUPC', passing that row's account number and card number.

#### Acceptance criteria

1. When the user presses Enter on the card list with no input errors and exactly one row marked 'U', the system shall transfer to the card update program 'COCRDUPC', passing that row's account number and card number. (rules CCRM-BR-040, CCRM-BR-039)
2. GIVEN The card list shows valid filters (or none), row 2 holds account 00000000001 and card 4111111111111111 with action 'U', and every other row's action is blank WHEN The user presses Enter THEN The card update screen opens for account 00000000001 and card 4111111111111111, and the card list is not redisplayed (CCRM-C03-AC-08; CCRM-BR-040, CCRM-BR-039)

### Requirement 3: CCRM-REQ-F-037 (business rule)

**Business need (CCRM-C03-N-03):** If more than one card is marked, the system shall open nothing, highlight every marked row for correction and show 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE'.

**As built today:** If both filters are valid and more than one card row is marked 'S' or 'U', then the system shall reject the request with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE', show every marked row in red, transfer to no other screen and redisplay the list.

#### Acceptance criteria

1. If both filters are valid and more than one card row is marked 'S' or 'U', then the system shall reject the request with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE', show every marked row in red, transfer to no other screen and redisplay the list. (rules CCRM-BR-041)
2. GIVEN Row 2 action: S; Row 5 action: U; Key: Enter WHEN the card list processes these inputs THEN Message 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE'; rows 2 and 5 shown in red; the list stays on screen (CCRM-C03-AC-02; CCRM-BR-041)

### Requirement 4: CCRM-REQ-F-038 (business rule)

**Business need (CCRM-C03-N-04):** If a row holds an action code other than 'S', 'U' or blank, the system shall open nothing, highlight that row for correction and show 'INVALID ACTION CODE' unless another error is already shown.

**As built today:** If both filters are valid and a card row holds an action code other than 'S', 'U' or blank, then the system shall show that row in red and reject the request with 'INVALID ACTION CODE', unless another error message is already set.

#### Acceptance criteria

1. If both filters are valid and a card row holds an action code other than 'S', 'U' or blank, then the system shall show that row in red and reject the request with 'INVALID ACTION CODE', unless another error message is already set. (rules CCRM-BR-042)
2. GIVEN Row 3 action: X; Key: Enter WHEN the card list processes these inputs THEN Row 3 shown in red with message 'INVALID ACTION CODE'; no transfer (CCRM-C03-AC-03; CCRM-BR-042)
3. GIVEN Row 1 action: S; Row 2 action: U; Row 4 action: X WHEN the card list processes these inputs THEN Message stays 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE'; rows 1, 2 and 4 shown in red (CCRM-C03-AC-04; CCRM-BR-042)

### Requirement 5: CCRM-REQ-F-039 (formatting)

**Business need (CCRM-C03-N-03, CCRM-C03-N-04):** If more than one card is marked, the system shall open nothing, highlight every marked row for correction and show 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE'. If a row holds an action code other than 'S', 'U' or blank, the system shall open nothing, highlight that row for correction and show 'INVALID ACTION CODE' unless another error is already shown.

**As built today:** When a row with a card had a selection error (more than one row selected, or a code other than 'S' or 'U'), the system shall show that row's selection field in red and keep it enterable.

#### Acceptance criteria

1. When a row with a card had a selection error (more than one row selected, or a code other than 'S' or 'U'), the system shall show that row's selection field in red and keep it enterable. (rules CCRM-BR-043)
2. GIVEN Row 3 selection: X WHEN the Card List screen processes these inputs THEN Row 3 selection is red with 'INVALID ACTION CODE'; the cursor is placed on it. (CCRM-C03-AC-05; CCRM-BR-043)
3. GIVEN Row 1 selection: S; Row 2 selection: U WHEN the Card List screen processes these inputs THEN Rows 1 and 2 selection fields are red with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE'. (CCRM-C03-AC-06; CCRM-BR-043)

### Requirement 6: CCRM-REQ-F-040 (business rule)

**Business need (CCRM-C03-N-05):** The system shall check the row action codes only when both filters are valid.

**As built today:** If the account or card filter has failed its check, then the system shall skip checking the row action codes.

#### Acceptance criteria

1. If the account or card filter has failed its check, then the system shall skip checking the row action codes. (rules CCRM-BR-044)
2. GIVEN Account filter: ABC12345678; Row 2 action: S; Row 5 action: U WHEN the card list processes these inputs THEN Only 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' is shown; the selections are not checked (CCRM-C03-AC-07; CCRM-BR-044)

### Requirement 7: CCRM-REQ-F-041 (legacy interaction)

**Business need (CCRM-C03-N-06):** The system shall treat any card list action other than exit, previous page or next page as a submit.

**As built today:** When the user presses any key other than Enter, PF3, PF7 or PF8 on the card list (for example PF5), the system shall treat it as Enter.

#### Acceptance criteria

1. When the user presses any key other than Enter, PF3, PF7 or PF8 on the card list (for example PF5), the system shall treat it as Enter. (rules CCRM-BR-045)
