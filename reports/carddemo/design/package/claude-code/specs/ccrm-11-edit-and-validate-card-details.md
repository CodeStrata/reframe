# Edit and validate card details (CCRM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Credit Card Record Management · Credit Card Record Management · runs as online · risk medium

## Introduction

Card operations users have their changes to a card's embossed name, active status and expiry month and year checked before anything can be saved. Invalid data must never be offered for saving. When several fields are wrong, every failing expiry field is highlighted and the message for the first failure is shown.

**User story:** As a card operations user, I want my changes to the embossed name, active status and expiry date checked before saving, so that only valid card information is offered for saving.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C11-N-01**: The system shall require an embossed name of letters A-Z or a-z and spaces only. A name that is blank, '*' or all zeros shall be rejected with 'Card name not provided', and any other character with 'Card name can only contain alphabets and spaces'. (restates CCRM-REQ-F-104, CCRM-REQ-F-105)
- **CCRM-C11-N-02**: The system shall accept only an expiry month from 1 to 12, otherwise showing 'Card expiry month must be between 1 and 12'. (restates CCRM-REQ-F-106, CCRM-REQ-F-107)
- **CCRM-C11-N-03**: The system shall accept only an expiry year from 1950 to 2099, otherwise showing 'Invalid card expiry year'. (restates CCRM-REQ-F-108, CCRM-REQ-F-109)
- **CCRM-C11-N-04**: When several fields fail, the system shall show only the first message in the order name, active status, expiry month, expiry year, while highlighting each failing expiry field. (restates CCRM-REQ-F-110)
- **CCRM-C11-N-05**: The system shall check every changed field. It shall keep the screen for correction when any check fails, and otherwise ask the user to confirm with 'Changes validated.Press F5 to save'. (restates CCRM-REQ-F-111, CCRM-REQ-F-112)
- **CCRM-C11-N-06**: When the entered details match the stored details, ignoring case, the system shall treat them as no change and not ask for confirmation. (restates CCRM-REQ-F-113)

## Requirements

### Requirement 1: CCRM-REQ-F-104 (business rule)

**Business need (CCRM-C11-N-01):** The system shall require an embossed name of letters A-Z or a-z and spaces only. A name that is blank, '*' or all zeros shall be rejected with 'Card name not provided', and any other character with 'Card name can only contain alphabets and spaces'.

**As built today:** If the user has changed the card details and the embossed name is blank, an asterisk or all zeros, then the system shall reject the change with 'Card name not provided', show '*' in the name field and highlight it in red.

#### Acceptance criteria

1. If the user has changed the card details and the embossed name is blank, an asterisk or all zeros, then the system shall reject the change with 'Card name not provided', show '*' in the name field and highlight it in red. (rules CCRM-BR-125)
2. GIVEN Card name entered: (blank) WHEN the card update screen processes these inputs THEN Change rejected with 'Card name not provided'; the name field shows '*' in red (CCRM-C11-AC-01; CCRM-BR-125)

### Requirement 2: CCRM-REQ-F-105 (business rule)

**Business need (CCRM-C11-N-01):** The system shall require an embossed name of letters A-Z or a-z and spaces only. A name that is blank, '*' or all zeros shall be rejected with 'Card name not provided', and any other character with 'Card name can only contain alphabets and spaces'.

**As built today:** If the user has changed the card details and the embossed name contains any character other than the letters A-Z or a-z and spaces, then the system shall reject the change with 'Card name can only contain alphabets and spaces', keep the update in the 'changes not OK' state ('E') and highlight the name field in red.

#### Acceptance criteria

1. If the user has changed the card details and the embossed name contains any character other than the letters A-Z or a-z and spaces, then the system shall reject the change with 'Card name can only contain alphabets and spaces', keep the update in the 'changes not OK' state ('E') and highlight the name field in red. (rules CCRM-BR-126)
2. GIVEN Card name entered: JOHN O'BRIEN 2 WHEN the card update screen processes these inputs THEN Change rejected with 'Card name can only contain alphabets and spaces'; the name field is shown in red (CCRM-C11-AC-02; CCRM-BR-126)
3. GIVEN Card name entered: Jane Doe WHEN the card update screen processes these inputs THEN Name accepted; the other fields are checked next (CCRM-C11-AC-03; CCRM-BR-126)

### Requirement 3: CCRM-REQ-F-106 (business rule)

**Business need (CCRM-C11-N-02):** The system shall accept only an expiry month from 1 to 12, otherwise showing 'Card expiry month must be between 1 and 12'.

**As built today:** If the user submits edited card details and the expiry month is blank, '*', or '00', then the system shall reject the change with 'Card expiry month must be between 1 and 12', show '*' in the month field and highlight it in red.

#### Acceptance criteria

1. If the user submits edited card details and the expiry month is blank, '*', or '00', then the system shall reject the change with 'Card expiry month must be between 1 and 12', show '*' in the month field and highlight it in red. (rules CCRM-BR-127)
2. GIVEN expiry month: (blank); expiry year: 2030 WHEN the card update screen processes these inputs THEN Rejected with 'Card expiry month must be between 1 and 12'; month shows '*' in red (CCRM-C11-AC-04; CCRM-BR-127)

### Requirement 4: CCRM-REQ-F-107 (business rule)

**Business need (CCRM-C11-N-02):** The system shall accept only an expiry month from 1 to 12, otherwise showing 'Card expiry month must be between 1 and 12'.

**As built today:** If the user submits edited card details and the expiry month is not a number from 1 to 12, then the system shall reject the change with 'Card expiry month must be between 1 and 12' and highlight the month in red, and otherwise accept the month.

#### Acceptance criteria

1. If the user submits edited card details and the expiry month is not a number from 1 to 12, then the system shall reject the change with 'Card expiry month must be between 1 and 12' and highlight the month in red, and otherwise accept the month. (rules CCRM-BR-128)
2. GIVEN expiry month: 13; expiry year: 2030 WHEN the card update screen processes these inputs THEN Rejected with 'Card expiry month must be between 1 and 12'; the year 2030 passes (CCRM-C11-AC-05; CCRM-BR-128)
3. GIVEN expiry month: 05 WHEN the card update screen processes these inputs THEN Month accepted (CCRM-C11-AC-06; CCRM-BR-128)

### Requirement 5: CCRM-REQ-F-108 (business rule)

**Business need (CCRM-C11-N-03):** The system shall accept only an expiry year from 1950 to 2099, otherwise showing 'Invalid card expiry year'.

**As built today:** If the user submits edited card details and the expiry year is blank, '*', or '0000', then the system shall reject the change with 'Invalid card expiry year', show '*' in the year field and highlight it in red.

#### Acceptance criteria

1. If the user submits edited card details and the expiry year is blank, '*', or '0000', then the system shall reject the change with 'Invalid card expiry year', show '*' in the year field and highlight it in red. (rules CCRM-BR-129)
2. GIVEN expiry year: (blank) WHEN the card update screen processes these inputs THEN Rejected with 'Invalid card expiry year'; year shows '*' in red (CCRM-C11-AC-07; CCRM-BR-129)

### Requirement 6: CCRM-REQ-F-109 (business rule)

**Business need (CCRM-C11-N-03):** The system shall accept only an expiry year from 1950 to 2099, otherwise showing 'Invalid card expiry year'.

**As built today:** If the user submits edited card details and the expiry year is not a number from 1950 to 2099, then the system shall reject the change with 'Invalid card expiry year' and highlight the year in red, and accept any year from 1950 to 2099.

#### Acceptance criteria

1. If the user submits edited card details and the expiry year is not a number from 1950 to 2099, then the system shall reject the change with 'Invalid card expiry year' and highlight the year in red, and accept any year from 1950 to 2099. (rules CCRM-BR-130)
2. GIVEN expiry year: 2100 WHEN the card update screen processes these inputs THEN Rejected with 'Invalid card expiry year' (CCRM-C11-AC-08; CCRM-BR-130)
3. GIVEN expiry year: 2030 WHEN the card update screen processes these inputs THEN Year accepted (CCRM-C11-AC-09; CCRM-BR-130)
4. GIVEN expiry year: 1960 WHEN the card update screen processes these inputs THEN Year accepted, although it is in the past (CCRM-C11-AC-10; CCRM-BR-130)

### Requirement 7: CCRM-REQ-F-110 (business rule)

**Business need (CCRM-C11-N-04):** When several fields fail, the system shall show only the first message in the order name, active status, expiry month, expiry year, while highlighting each failing expiry field.

**As built today:** When more than one edited field fails its check, the system shall show only the message of the first failing check, in the order name, active status, expiry month, expiry year, while still highlighting each failing expiry field.

#### Acceptance criteria

1. When more than one edited field fails its check, the system shall show only the message of the first failing check, in the order name, active status, expiry month, expiry year, while still highlighting each failing expiry field. (rules CCRM-BR-131)
2. GIVEN expiry month: 13; expiry year: 2100 WHEN the card update screen processes these inputs THEN Message 'Card expiry month must be between 1 and 12'; both month and year shown in red (CCRM-C11-AC-11; CCRM-BR-131)

### Requirement 8: CCRM-REQ-F-111 (business rule)

**Business need (CCRM-C11-N-05):** The system shall check every changed field. It shall keep the screen for correction when any check fails, and otherwise ask the user to confirm with 'Changes validated.Press F5 to save'.

**As built today:** While card details are shown, when the user has changed the embossed name, status, or expiry month or year, the system shall check each changed field and, if any check fails, keep the screen in the 'changes have errors' state ('E') showing the entered values for correction.

#### Acceptance criteria

1. While card details are shown, when the user has changed the embossed name, status, or expiry month or year, the system shall check each changed field and, if any check fails, keep the screen in the 'changes have errors' state ('E') showing the entered values for correction. (rules CCRM-BR-132)
2. GIVEN State: 'S'; Expiry year entered: 1899 WHEN the Card Update screen processes these inputs THEN State becomes 'E' and the edited values are shown again with the error message 'Invalid card expiry year'. (CCRM-C11-AC-12; CCRM-BR-132)

### Requirement 9: CCRM-REQ-F-112 (business rule)

**Business need (CCRM-C11-N-05):** The system shall check every changed field. It shall keep the screen for correction when any check fails, and otherwise ask the user to confirm with 'Changes validated.Press F5 to save'.

**As built today:** While card details are shown, when all changed fields pass their checks, the system shall move to awaiting confirmation (state 'N') and show the message 'Changes validated.Press F5 to save'.

#### Acceptance criteria

1. While card details are shown, when all changed fields pass their checks, the system shall move to awaiting confirmation (state 'N') and show the message 'Changes validated.Press F5 to save'. (rules CCRM-BR-133)
2. GIVEN State: 'S'; Embossed name changed to: JANE Q PUBLIC; Key pressed: Enter WHEN the Card Update screen processes these inputs THEN State becomes 'N' and the screen shows 'Changes validated.Press F5 to save'. (CCRM-C11-AC-13; CCRM-BR-133) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 10: CCRM-REQ-F-113 (business rule)

**Business need (CCRM-C11-N-06):** When the entered details match the stored details, ignoring case, the system shall treat them as no change and not ask for confirmation.

**As built today:** When the entered card data is the same as the stored data, ignoring upper and lower case, the system shall treat it as no change, skip the field checks and not ask for confirmation.

#### Acceptance criteria

1. When the entered card data is the same as the stored data, ignoring upper and lower case, the system shall treat it as no change, skip the field checks and not ask for confirmation. (rules CCRM-BR-134)
2. GIVEN Stored name: JANE PUBLIC; Entered name: jane public; State: 'S' WHEN the Card Update screen processes these inputs THEN State stays 'S'; no save confirmation is requested. (CCRM-C11-AC-14; CCRM-BR-134)

## Screens and components

### Update card (S-CARD-UPDATE)

Change a card's name on card, status or expiry month/year and save it safely: find the card (or arrive with it from the list or details), edit, review the checked changes, then save; a change by someone else since loading is caught. Tab order: account number, card number, Find card, name, status, expiry month, expiry year, Review changes, Save changes, Discard changes.

Prototype: `ui-reference/index.html#/S-CARD-UPDATE`. Replaces the legacy screens CCRDUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Name on card | text | Embossed name, up to 50 characters, shown in upper case | Required: 'Card name not provided'. Letters and spaces only: 'Card name can only contain alphabets and spaces'; remove digits and symbols. |  | CCRM-REQ-F-104, CCRM-REQ-F-105 |
| Expiry month | select | Month 01-12 with month names; grouped with the year under the fieldset legend Expiry date | Required, 1 to 12: 'Card expiry month must be between 1 and 12'; choose a month. |  | CCRM-REQ-F-106, CCRM-REQ-F-107 |
| Expiry year | number | 4-digit expiry year | Required, 1950 to 2099: 'Invalid card expiry year'; enter a 4-digit year from 1950 to 2099. |  | CCRM-REQ-F-108, CCRM-REQ-F-109 |
| Review changes | button | Checks every changed field; each failing field is marked inline and the summary shows the first message in the order name, status, expiry month, expiry year, with 'Update card details presented above.'. If nothing differs from the stored values (ignoring case): 'No change detected with respect to values fetched.' and no save is offered. When all pass: 'Changes validated.Press F5 to save', worded 'Changes validated. Press Save changes (Ctrl+S) to save.' | Shows the first failing field's message in the order name, active status, expiry month, expiry year, while marking every failing field. |  | CCRM-REQ-F-110, CCRM-REQ-F-111, CCRM-REQ-F-112, CCRM-REQ-F-113 |

Also in its journeys, with nothing of this capability: Credit cards (S-CARD-LIST).

## Data models

#### CSMSG02Y

File record of COCRDUPC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters |  |  |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters |  |  |  |
| ABEND-REASON |  | X(50) | text, 50 characters |  |  |  |
| ABEND-MSG |  | X(72) | text, 72 characters |  |  |  |

#### CVACT02Y

File record of COCRDUPC. Source: `app/cpy/CVACT02Y.cpy`.

Record `CARD-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| CARD-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| CARD-CVV-CD |  | 9(03) | unsigned integer, 3 digits (zoned decimal) |  |  |  |
| CARD-EMBOSSED-NAME |  | X(50) | text, 50 characters |  |  |  |
| CARD-EXPIRAION-DATE |  | X(10) | text, 10 characters |  |  |  |
| CARD-ACTIVE-STATUS |  | X(01) | text, 1 character |  |  |  |
| FILLER |  | X(59) | text, 59 characters |  |  |  |

- COCOM01Y (working storage of COCRDUPC): see data-contracts.md.
- COTTL01Y (working storage of COCRDUPC): see data-contracts.md.
- CSDAT01Y (working storage of COCRDUPC): see data-contracts.md.
- CSMSG01Y (working storage of COCRDUPC): see data-contracts.md.
- CSSTRPFY (working storage of COCRDUPC): see data-contracts.md.
- CSUSR01Y (working storage of COCRDUPC): see data-contracts.md.
- CVCRD01Y (working storage of COCRDUPC): see data-contracts.md.
- CVCUS01Y (working storage of COCRDUPC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CCRM-BR-125 | Validate cardholder name | business rule | WHEN the user has changed the card details and the embossed name is blank, an asterisk or all zeros, THE card update screen SHALL reject the change with 'Card name not provided', show '*' in the name field and highlight it in red. | high | app/cbl/COCRDUPC.cbl:806-843, app/cbl/COCRDUPC.cbl:255-259, app/cbl/COCRDUPC.cbl:181-184, app/cbl/COCRDUPC.cbl:696-699 |
| CCRM-BR-126 | Validate cardholder name | business rule | WHEN the user has changed the card details and the embossed name contains any character other than the letters A-Z or a-z and spaces, THE card update screen SHALL reject the change with 'Card name can only contain alphabets and spaces', keep the update in the 'changes not OK' state ('E') and highlight the name field in red. | high | app/cbl/COCRDUPC.cbl:806-843, app/cbl/COCRDUPC.cbl:255-259, app/cbl/COCRDUPC.cbl:181-184, app/cbl/COCRDUPC.cbl:696-699 |
| CCRM-BR-127 | Validate card expiry month | business rule | WHEN the user submits edited card details and the expiry month is blank, '*', or '00', THE card update screen SHALL reject the change with 'Card expiry month must be between 1 and 12', show '*' in the month field and highlight it in red. | high | app/cbl/COCRDUPC.cbl:92-99, app/cbl/COCRDUPC.cbl:197-200, app/cbl/COCRDUPC.cbl:623-635, app/cbl/COCRDUPC.cbl:698-714 |
| CCRM-BR-128 | Validate card expiry month | business rule | WHEN the user submits edited card details and the expiry month is not a number from 1 to 12, THE card update screen SHALL reject the change with 'Card expiry month must be between 1 and 12' and highlight the month in red; otherwise the month is accepted. | high | app/cbl/COCRDUPC.cbl:92-99, app/cbl/COCRDUPC.cbl:197-200, app/cbl/COCRDUPC.cbl:623-635, app/cbl/COCRDUPC.cbl:698-714 |
| CCRM-BR-129 | Validate card expiry year | business rule | WHEN the user submits edited card details and the expiry year is blank, '*', or '0000', THE card update screen SHALL reject the change with 'Invalid card expiry year', show '*' in the year field and highlight it in red. | high | app/cbl/COCRDUPC.cbl:92-99, app/cbl/COCRDUPC.cbl:197-200, app/cbl/COCRDUPC.cbl:623-635, app/cbl/COCRDUPC.cbl:698-714 |
| CCRM-BR-130 | Validate card expiry year | business rule | WHEN the user submits edited card details and the expiry year is not a number from 1950 to 2099, THE card update screen SHALL reject the change with 'Invalid card expiry year' and highlight the year in red; any year from 1950 to 2099 is accepted. | high | app/cbl/COCRDUPC.cbl:92-99, app/cbl/COCRDUPC.cbl:197-200, app/cbl/COCRDUPC.cbl:623-635, app/cbl/COCRDUPC.cbl:698-714 |
| CCRM-BR-131 | Validate card expiry month | business rule | WHEN more than one edited field fails its check, THE card update screen SHALL show only the message of the first failing check, in the order name, active status, expiry month, expiry year, while still highlighting each failing expiry field. | high | app/cbl/COCRDUPC.cbl:92-99, app/cbl/COCRDUPC.cbl:197-200, app/cbl/COCRDUPC.cbl:623-635, app/cbl/COCRDUPC.cbl:698-714 |
| CCRM-BR-132 | Set update state from field edits | business rule | WHEN card details are shown and the user has changed the embossed name, status, or expiry month or year, THE Card Update screen SHALL check each changed field and, if any check fails, keep the screen in the 'changes have errors' state ('E') showing the entered values for correction. | high | app/cbl/COCRDUPC.cbl:276-290, app/cbl/COCRDUPC.cbl:413-419, app/cbl/COCRDUPC.cbl:434-475, app/cbl/COCRDUPC.cbl:517-528 |
| CCRM-BR-133 | Set update state from field edits | business rule | WHEN card details are shown and all changed fields pass their checks, THE Card Update screen SHALL move to awaiting confirmation (state 'N') and show the message 'Changes validated.Press F5 to save'. | high | app/cbl/COCRDUPC.cbl:276-290, app/cbl/COCRDUPC.cbl:413-419, app/cbl/COCRDUPC.cbl:434-475, app/cbl/COCRDUPC.cbl:517-528 |
| CCRM-BR-134 | Request confirmation for valid changes | business rule | WHEN the entered card data is the same as the stored data, ignoring upper and lower case, THE Card Update screen SHALL treat it as no change, skip the field checks and not ask for confirmation. | high | app/cbl/COCRDUPC.cbl:276-290, app/cbl/COCRDUPC.cbl:413-419, app/cbl/COCRDUPC.cbl:434-475, app/cbl/COCRDUPC.cbl:517-528 |

### Worked examples

- CCRM-BR-125: Card name entered = (blank) → Change rejected with 'Card name not provided'; the name field shows '*' in red
- CCRM-BR-126: Card name entered = JOHN O'BRIEN 2 → Change rejected with 'Card name can only contain alphabets and spaces'; the name field is shown in red
- CCRM-BR-126: Card name entered = Jane Doe → Name accepted; the other fields are checked next
- CCRM-BR-127: expiry month = (blank); expiry year = 2030 → Rejected with 'Card expiry month must be between 1 and 12'; month shows '*' in red
- CCRM-BR-128: expiry month = 13; expiry year = 2030 → Rejected with 'Card expiry month must be between 1 and 12'; the year 2030 passes
- CCRM-BR-128: expiry month = 05 → Month accepted
- CCRM-BR-129: expiry year = (blank) → Rejected with 'Invalid card expiry year'; year shows '*' in red
- CCRM-BR-130: expiry year = 2100 → Rejected with 'Invalid card expiry year'
- CCRM-BR-130: expiry year = 2030 → Year accepted
- CCRM-BR-130: expiry year = 1960 → Year accepted, although it is in the past
- CCRM-BR-131: expiry month = 13; expiry year = 2100 → Message 'Card expiry month must be between 1 and 12'; both month and year shown in red
- CCRM-BR-132: State = 'S'; Expiry year entered = 1899 → State becomes 'E' and the edited values are shown again with the error message 'Invalid card expiry year'.
- CCRM-BR-133: State = 'S'; Embossed name changed to = JANE Q PUBLIC; Key pressed = Enter → State becomes 'N' and the screen shows 'Changes validated.Press F5 to save'.
- CCRM-BR-134: Stored name = JANE PUBLIC; Entered name = jane public; State = 'S' → State stays 'S'; no save confirmation is requested.

## Decision tables

#### Outcome of submitting edited card details

| Entered data differs from stored data (ignoring case) | All changed fields pass their checks | Update state | Rule |
|---|---|---|---|
| No | - | Treat as no change, skip field checks, do not ask for confirmation | CCRM-BR-134 |
| Yes | No | Stay in 'changes have errors' state ('E') showing entered values for correction | CCRM-BR-132 |
| Yes | Yes | Move to awaiting confirmation (state 'N') and show 'Changes validated.Press F5 to save' | CCRM-BR-133 |


## Design notes

None.

## Open questions

- SME-109: On the card update screen, should the operator be allowed to change the card's expiry day? (Card operations business owner) On CCRM-BR-126, CCRM-BR-131, CCRM-BR-133, CCRM-BR-134.
- SME-110: When the card update process reaches a state it does not recognise, what should the operator see, what diagnostic details should be recorded, and how should the system recover? (Application architecture) On CCRM-BR-126, CCRM-BR-128, CCRM-BR-130, CCRM-BR-131, CCRM-BR-133, CCRM-BR-134.
- SME-111: When a card update finds that someone else changed the card in the meantime, should the screen show the newly stored values or the operator's own entries? Which message should take priority? (Card operations business owner) On CCRM-BR-126, CCRM-BR-131, CCRM-BR-133, CCRM-BR-134.
- SME-112: On the card update screen, a cardholder name made up only of zeros is treated as 'not entered'. Should it still be treated that way? (Card operations business analyst) On CCRM-BR-126, CCRM-BR-128, CCRM-BR-130, CCRM-BR-133.
- SME-113: Should the expiry day entered on the card update screen be validated, or is it meant to be carried through without any checks? (Card operations business analyst) On CCRM-BR-126, CCRM-BR-128, CCRM-BR-130, CCRM-BR-133.
- SME-114: On the card update screen, exactly which situations count as 'returning from or going to the card list' (which keys or originating screens)? (Application architecture) On CCRM-BR-126, CCRM-BR-128, CCRM-BR-130, CCRM-BR-133.
- DEF-053: Is this intended? The only expiry-year check is the 1950-2099 range, so an expiry date already in the past is accepted. The year paragraph also carries the month's comment 'Must be 1 to 12', which suggests it was copied and not adapted. (Subject-matter expert) On CCRM-BR-128, CCRM-BR-130, CCRM-BR-131.
- DEF-080: Is this intended? The decision paragraph has a branch for the committed state ('C') that resets the screen to show details and clears the account and card when there is no calling transaction, but it can never run: the main routine always handles 'C' (and 'L'/'F') before the decision paragraph is performed. (Subject-matter expert) On CCRM-BR-133, CCRM-BR-134.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (14 in all).
