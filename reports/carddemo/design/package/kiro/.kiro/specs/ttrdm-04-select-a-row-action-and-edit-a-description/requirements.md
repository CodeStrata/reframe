# Requirements: Select a row action and edit a description (TTRDM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Type Reference Maintenance · Transaction Type Reference Data Maintenance · runs as online · risk medium

## Introduction

Lets an online operator mark exactly one transaction type on the list for update ('U') or delete ('D') and type a new description for an update. It must never prepare more than one change at a time, never accept an invalid action code, and never offer an update whose description is missing, unchanged or contains anything but letters, digits and spaces.

**User story:** As an online operator, I want to mark one transaction type for update or delete and enter a new description, so that only one valid change is prepared for confirmation.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C04-N-01**: The system shall accept only one row action per submission, rejecting any code other than 'D', 'U' or blank with 'Action code selected is invalid' and more than one marked row with 'Please select only 1 action', highlighting the offending rows. (restates TTRDM-REQ-F-033, TTRDM-REQ-F-035, TTRDM-REQ-F-036)
- **TTRDM-C04-N-02**: The system shall ignore every row selection in a submission in which the operator changed a filter, so no delete or update follows from it. (restates TTRDM-REQ-F-034)
- **TTRDM-C04-N-03**: The system shall check a new description entered for an update: tell the operator 'No change detected with respect to database values.' when it matches the stored one apart from case and surrounding spaces, and reject it with 'Transaction Desc must be supplied.' when blank or '*' or 'Transaction Desc can have numbers or alphabets only.' when it holds anything other than letters, digits and spaces. (restates TTRDM-REQ-F-037, TTRDM-REQ-F-038, TTRDM-REQ-F-039, TTRDM-REQ-F-040)
- **TTRDM-C04-N-04**: The system shall show the operator's new description on the row selected for update, and the stored description on every other row or when nothing has really changed. (restates TTRDM-REQ-F-041, TTRDM-REQ-F-042)

## Requirements

### Requirement 1: TTRDM-REQ-F-033 (business rule)

**Business need (TTRDM-C04-N-01):** The system shall accept only one row action per submission, rejecting any code other than 'D', 'U' or blank with 'Action code selected is invalid' and more than one marked row with 'Please select only 1 action', highlighting the offending rows.

**As built today:** The system shall count the actions requested as 7 minus the rows whose selection is blank, so that any non-blank code counts including an invalid one, and shall separately count the rows marked 'D' (delete) and 'U' (update).

#### Acceptance criteria

1. The system shall count the actions requested as 7 minus the rows whose selection is blank, so that any non-blank code counts including an invalid one, and shall separately count the rows marked 'D' (delete) and 'U' (update). (rules TTRDM-BR-039)
2. GIVEN Row 2 selection: 'D'; Row 5 selection: 'U'; Other 5 rows: blank WHEN the transaction type list processes these inputs THEN Actions requested = 2; deletes = 1; updates = 1. (TTRDM-C04-AC-01; TTRDM-BR-039)
3. GIVEN Row 3 selection: 'X'; Other 6 rows: blank WHEN the transaction type list processes these inputs THEN Actions requested = 1; deletes = 0; updates = 0. (TTRDM-C04-AC-02; TTRDM-BR-039)

### Requirement 2: TTRDM-REQ-F-034 (business rule)

**Business need (TTRDM-C04-N-02):** The system shall ignore every row selection in a submission in which the operator changed a filter, so no delete or update follows from it.

**As built today:** When the user has changed the type-code filter or the description filter, the system shall discard every row selection on the screen and process no delete or update for that submission.

#### Acceptance criteria

1. When the user has changed the type-code filter or the description filter, the system shall discard every row selection on the screen and process no delete or update for that submission. (rules TTRDM-BR-040)
2. GIVEN Type-code filter: changed from blank to '01'; Row 2 selection: 'D' WHEN the transaction type list processes these inputs THEN The 'D' on row 2 is ignored and the list is shown again for the new filter; nothing is deleted. (TTRDM-C04-AC-03; TTRDM-BR-040)

### Requirement 3: TTRDM-REQ-F-035 (business rule)

**Business need (TTRDM-C04-N-01):** The system shall accept only one row action per submission, rejecting any code other than 'D', 'U' or blank with 'Action code selected is invalid' and more than one marked row with 'Please select only 1 action', highlighting the offending rows.

**As built today:** If a row's selection code is anything other than 'D', 'U' or blank, then the system shall reject the input, highlight that row's selection field in red and show 'Action code selected is invalid'.

#### Acceptance criteria

1. If a row's selection code is anything other than 'D', 'U' or blank, then the system shall reject the input, highlight that row's selection field in red and show 'Action code selected is invalid'. (rules TTRDM-BR-041)
2. GIVEN Row 3 selection: 'X'; Other rows: blank WHEN the transaction type list processes these inputs THEN Message 'Action code selected is invalid'; row 3's selection field is shown in red. (TTRDM-C04-AC-04; TTRDM-BR-041)

### Requirement 4: TTRDM-REQ-F-036 (business rule)

**Business need (TTRDM-C04-N-01):** The system shall accept only one row action per submission, rejecting any code other than 'D', 'U' or blank with 'Action code selected is invalid' and more than one marked row with 'Please select only 1 action', highlighting the offending rows.

**As built today:** If two or more rows have a non-blank selection, then the system shall reject the input, highlight in red the selection of each row marked 'D' or 'U' and show 'Please select only 1 action', replacing any invalid-code message.

#### Acceptance criteria

1. If two or more rows have a non-blank selection, then the system shall reject the input, highlight in red the selection of each row marked 'D' or 'U' and show 'Please select only 1 action', replacing any invalid-code message. (rules TTRDM-BR-042)
2. GIVEN Row 2 selection: 'D'; Row 5 selection: 'U' WHEN the transaction type list processes these inputs THEN Message 'Please select only 1 action'; the selection fields of rows 2 and 5 are shown in red. (TTRDM-C04-AC-05; TTRDM-BR-042)
3. GIVEN Row 1 selection: 'D'; Row 4 selection: 'X' WHEN the transaction type list processes these inputs THEN Message 'Please select only 1 action' (not 'Action code selected is invalid'); rows 1 and 4 are shown in red. (TTRDM-C04-AC-06; TTRDM-BR-042)

### Requirement 5: TTRDM-REQ-F-037 (business rule)

**Business need (TTRDM-C04-N-03):** The system shall check a new description entered for an update: tell the operator 'No change detected with respect to database values.' when it matches the stored one apart from case and surrounding spaces, and reject it with 'Transaction Desc must be supplied.' when blank or '*' or 'Transaction Desc can have numbers or alphabets only.' when it holds anything other than letters, digits and spaces.

**As built today:** When a row is marked 'U' and no filter has changed, the system shall check the description entered on that row against the description shown before, and rows left blank shall need no action and pass.

#### Acceptance criteria

1. When a row is marked 'U' and no filter has changed, the system shall check the description entered on that row against the description shown before, and rows left blank shall need no action and pass. (rules TTRDM-BR-043)
2. GIVEN Row 5 selection: 'U'; Row 5 description: same as shown, different case WHEN the transaction type list processes these inputs THEN Message 'No change detected with respect to database values.' (TTRDM-C04-AC-07; TTRDM-BR-043)

### Requirement 6: TTRDM-REQ-F-038 (business rule)

**Business need (TTRDM-C04-N-03):** The system shall check a new description entered for an update: tell the operator 'No change detected with respect to database values.' when it matches the stored one apart from case and surrounding spaces, and reject it with 'Transaction Desc must be supplied.' when blank or '*' or 'Transaction Desc can have numbers or alphabets only.' when it holds anything other than letters, digits and spaces.

**As built today:** When a row is marked 'U' and its entered description matches the stored description apart from letter case and surrounding spaces, the system shall show 'No change detected with respect to database values.' and skip the description checks.

#### Acceptance criteria

1. When a row is marked 'U' and its entered description matches the stored description apart from letter case and surrounding spaces, the system shall show 'No change detected with respect to database values.' and skip the description checks. (rules TTRDM-BR-044, TTRDM-BR-045)
2. GIVEN Row select: U; Displayed description: Purchase; Entered description: "PURCHASE " WHEN the Row Update Validation processes these inputs THEN Message 'No change detected with respect to database values.' and the description is not edited further (TTRDM-C04-AC-08; TTRDM-BR-044)
3. GIVEN Row select: U; Displayed description: Purchase; Entered description: Purchase Return WHEN the Row Update Validation processes these inputs THEN A change is recorded and the new description goes on to the 'Transaction Desc' checks (TTRDM-C04-AC-09; TTRDM-BR-044)
4. GIVEN Row action: U; Stored description: Purchase; Entered description: PURCHASE WHEN the Transaction Type List processes these inputs THEN 'No change detected with respect to database values.' is shown (TTRDM-C04-AC-10; TTRDM-BR-045)

### Requirement 7: TTRDM-REQ-F-039 (business rule)

**Business need (TTRDM-C04-N-03):** The system shall check a new description entered for an update: tell the operator 'No change detected with respect to database values.' when it matches the stored one apart from case and surrounding spaces, and reject it with 'Transaction Desc must be supplied.' when blank or '*' or 'Transaction Desc can have numbers or alphabets only.' when it holds anything other than letters, digits and spaces.

**As built today:** If a row is marked 'U' and its changed description is blank or '*', then the system shall reject the update with 'Transaction Desc must be supplied.' (unless another message is already pending), redisplay the description as '*' and show it in red.

#### Acceptance criteria

1. If a row is marked 'U' and its changed description is blank or '*', then the system shall reject the update with 'Transaction Desc must be supplied.' (unless another message is already pending), redisplay the description as '*' and show it in red. (rules TTRDM-BR-046, TTRDM-BR-047)
2. GIVEN A row with stored description 'Purchase' is marked 'U', its description is cleared to blank, and no other message is pending WHEN The list is submitted THEN The update is rejected with 'Transaction Desc must be supplied.', and the row's description is redisplayed as '*' in red (TTRDM-C04-AC-13; TTRDM-BR-047, TTRDM-BR-046)
3. GIVEN A row is marked 'U' with its description blank while another message is already pending WHEN The list is submitted THEN The pending message is kept rather than replaced, and the description is still redisplayed as '*' in red (TTRDM-C04-AC-14; TTRDM-BR-047)

### Requirement 8: TTRDM-REQ-F-040 (business rule)

**Business need (TTRDM-C04-N-03):** The system shall check a new description entered for an update: tell the operator 'No change detected with respect to database values.' when it matches the stored one apart from case and surrounding spaces, and reject it with 'Transaction Desc must be supplied.' when blank or '*' or 'Transaction Desc can have numbers or alphabets only.' when it holds anything other than letters, digits and spaces.

**As built today:** If a row is marked 'U' and its changed description of up to 50 characters contains any character other than letters, digits and spaces, then the system shall reject the update with 'Transaction Desc can have numbers or alphabets only.' (unless another message is already pending) and show the description in red.

#### Acceptance criteria

1. If a row is marked 'U' and its changed description of up to 50 characters contains any character other than letters, digits and spaces, then the system shall reject the update with 'Transaction Desc can have numbers or alphabets only.' (unless another message is already pending) and show the description in red. (rules TTRDM-BR-048, TTRDM-BR-049)
2. GIVEN Row action: U; Entered description: Cash back 2 WHEN the Transaction Type List processes these inputs THEN The description is accepted (TTRDM-C04-AC-11; TTRDM-BR-048)
3. GIVEN Row action: U; New description: Cash Advance 2 WHEN the Transaction Type List processes these inputs THEN Description accepted as valid. (TTRDM-C04-AC-12; TTRDM-BR-049)

### Requirement 9: TTRDM-REQ-F-041 (formatting)

**Business need (TTRDM-C04-N-04):** The system shall show the operator's new description on the row selected for update, and the stored description on every other row or when nothing has really changed.

**As built today:** When a single row is validly marked 'U' and the user has entered a changed description that is not blank, the system shall show the user's entered description in that row instead of the stored one.

#### Acceptance criteria

1. When a single row is validly marked 'U' and the user has entered a changed description that is not blank, the system shall show the user's entered description in that row instead of the stored one. (rules TTRDM-BR-050)
2. GIVEN Only one row is marked 'U', its stored description is 'Purchase', and the operator entered 'Purchase Return' WHEN The list is redisplayed THEN That row shows 'Purchase Return' (TTRDM-C04-AC-15; TTRDM-BR-050)

### Requirement 10: TTRDM-REQ-F-042 (formatting)

**Business need (TTRDM-C04-N-04):** The system shall show the operator's new description on the row selected for update, and the stored description on every other row or when nothing has really changed.

**As built today:** When a listed row is not the single valid 'U' selection, or is the single valid 'U' selection with an entered description matching the stored one apart from letter case and surrounding spaces, the system shall show the stored transaction type description in that row.

#### Acceptance criteria

1. When a listed row is not the single valid 'U' selection, or is the single valid 'U' selection with an entered description matching the stored one apart from letter case and surrounding spaces, the system shall show the stored transaction type description in that row. (rules TTRDM-BR-051, TTRDM-BR-052)
2. GIVEN A listed row with stored description 'Payment' is not the single valid 'U' selection WHEN The list is redisplayed THEN That row shows 'Payment' (TTRDM-C04-AC-16; TTRDM-BR-051)
3. GIVEN The single valid 'U' row has stored description 'Purchase' and the operator entered ' PURCHASE ' WHEN The list is redisplayed THEN That row shows the stored 'Purchase' (TTRDM-C04-AC-17; TTRDM-BR-052)
