# Feature specification: Edit and validate card details

**Feature:** CCRM-C11 · Credit Card Record Management · Credit Card Record Management

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CCRM-C11)

As a card operations user, I want my changes to the embossed name, active status and expiry date checked before saving, so that only valid card information is offered for saving.

Card operations users have their changes to a card's embossed name, active status and expiry month and year checked before anything can be saved. Invalid data must never be offered for saving. When several fields are wrong, every failing expiry field is highlighted and the message for the first failure is shown.

**Acceptance scenarios:**

1. **Given** Card name entered: (blank), **when** the card update screen processes these inputs, **then** Change rejected with 'Card name not provided'; the name field shows '*' in red (CCRM-C11-AC-01)
2. **Given** Card name entered: JOHN O'BRIEN 2, **when** the card update screen processes these inputs, **then** Change rejected with 'Card name can only contain alphabets and spaces'; the name field is shown in red (CCRM-C11-AC-02)
3. **Given** Card name entered: Jane Doe, **when** the card update screen processes these inputs, **then** Name accepted; the other fields are checked next (CCRM-C11-AC-03)
4. **Given** expiry month: (blank); expiry year: 2030, **when** the card update screen processes these inputs, **then** Rejected with 'Card expiry month must be between 1 and 12'; month shows '*' in red (CCRM-C11-AC-04)
5. **Given** expiry month: 13; expiry year: 2030, **when** the card update screen processes these inputs, **then** Rejected with 'Card expiry month must be between 1 and 12'; the year 2030 passes (CCRM-C11-AC-05)
6. **Given** expiry month: 05, **when** the card update screen processes these inputs, **then** Month accepted (CCRM-C11-AC-06)
7. **Given** expiry year: (blank), **when** the card update screen processes these inputs, **then** Rejected with 'Invalid card expiry year'; year shows '*' in red (CCRM-C11-AC-07)
8. **Given** expiry year: 2100, **when** the card update screen processes these inputs, **then** Rejected with 'Invalid card expiry year' (CCRM-C11-AC-08)
9. **Given** expiry year: 2030, **when** the card update screen processes these inputs, **then** Year accepted (CCRM-C11-AC-09)
10. **Given** expiry year: 1960, **when** the card update screen processes these inputs, **then** Year accepted, although it is in the past (CCRM-C11-AC-10)
11. **Given** expiry month: 13; expiry year: 2100, **when** the card update screen processes these inputs, **then** Message 'Card expiry month must be between 1 and 12'; both month and year shown in red (CCRM-C11-AC-11)
12. **Given** State: 'S'; Expiry year entered: 1899, **when** the Card Update screen processes these inputs, **then** State becomes 'E' and the edited values are shown again with the error message 'Invalid card expiry year'. (CCRM-C11-AC-12)
13. **Given** State: 'S'; Embossed name changed to: JANE Q PUBLIC; Key pressed: Enter, **when** the Card Update screen processes these inputs, **then** State becomes 'N' and the screen shows 'Changes validated.Press F5 to save'. (CCRM-C11-AC-13)
14. **Given** Stored name: JANE PUBLIC; Entered name: jane public; State: 'S', **when** the Card Update screen processes these inputs, **then** State stays 'S'; no save confirmation is requested. (CCRM-C11-AC-14)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C11-N-01**: The system shall require an embossed name of letters A-Z or a-z and spaces only. A name that is blank, '*' or all zeros shall be rejected with 'Card name not provided', and any other character with 'Card name can only contain alphabets and spaces'. (restates CCRM-REQ-F-104, CCRM-REQ-F-105)
- **CCRM-C11-N-02**: The system shall accept only an expiry month from 1 to 12, otherwise showing 'Card expiry month must be between 1 and 12'. (restates CCRM-REQ-F-106, CCRM-REQ-F-107)
- **CCRM-C11-N-03**: The system shall accept only an expiry year from 1950 to 2099, otherwise showing 'Invalid card expiry year'. (restates CCRM-REQ-F-108, CCRM-REQ-F-109)
- **CCRM-C11-N-04**: When several fields fail, the system shall show only the first message in the order name, active status, expiry month, expiry year, while highlighting each failing expiry field. (restates CCRM-REQ-F-110)
- **CCRM-C11-N-05**: The system shall check every changed field. It shall keep the screen for correction when any check fails, and otherwise ask the user to confirm with 'Changes validated.Press F5 to save'. (restates CCRM-REQ-F-111, CCRM-REQ-F-112)
- **CCRM-C11-N-06**: When the entered details match the stored details, ignoring case, the system shall treat them as no change and not ask for confirmation. (restates CCRM-REQ-F-113)

## Requirements

### Functional requirements

- **CCRM-REQ-F-104** (business rule): The system shall require an embossed name of letters A-Z or a-z and spaces only. A name that is blank, '*' or all zeros shall be rejected with 'Card name not provided', and any other character with 'Card name can only contain alphabets and spaces'. *As built today:* If the user has changed the card details and the embossed name is blank, an asterisk or all zeros, then the system shall reject the change with 'Card name not provided', show '*' in the name field and highlight it in red. Rules: CCRM-BR-125.
- **CCRM-REQ-F-105** (business rule): The system shall require an embossed name of letters A-Z or a-z and spaces only. A name that is blank, '*' or all zeros shall be rejected with 'Card name not provided', and any other character with 'Card name can only contain alphabets and spaces'. *As built today:* If the user has changed the card details and the embossed name contains any character other than the letters A-Z or a-z and spaces, then the system shall reject the change with 'Card name can only contain alphabets and spaces', keep the update in the 'changes not OK' state ('E') and highlight the name field in red. Rules: CCRM-BR-126.
- **CCRM-REQ-F-106** (business rule): The system shall accept only an expiry month from 1 to 12, otherwise showing 'Card expiry month must be between 1 and 12'. *As built today:* If the user submits edited card details and the expiry month is blank, '*', or '00', then the system shall reject the change with 'Card expiry month must be between 1 and 12', show '*' in the month field and highlight it in red. Rules: CCRM-BR-127.
- **CCRM-REQ-F-107** (business rule): The system shall accept only an expiry month from 1 to 12, otherwise showing 'Card expiry month must be between 1 and 12'. *As built today:* If the user submits edited card details and the expiry month is not a number from 1 to 12, then the system shall reject the change with 'Card expiry month must be between 1 and 12' and highlight the month in red, and otherwise accept the month. Rules: CCRM-BR-128.
- **CCRM-REQ-F-108** (business rule): The system shall accept only an expiry year from 1950 to 2099, otherwise showing 'Invalid card expiry year'. *As built today:* If the user submits edited card details and the expiry year is blank, '*', or '0000', then the system shall reject the change with 'Invalid card expiry year', show '*' in the year field and highlight it in red. Rules: CCRM-BR-129.
- **CCRM-REQ-F-109** (business rule): The system shall accept only an expiry year from 1950 to 2099, otherwise showing 'Invalid card expiry year'. *As built today:* If the user submits edited card details and the expiry year is not a number from 1950 to 2099, then the system shall reject the change with 'Invalid card expiry year' and highlight the year in red, and accept any year from 1950 to 2099. Rules: CCRM-BR-130.
- **CCRM-REQ-F-110** (business rule): When several fields fail, the system shall show only the first message in the order name, active status, expiry month, expiry year, while highlighting each failing expiry field. *As built today:* When more than one edited field fails its check, the system shall show only the message of the first failing check, in the order name, active status, expiry month, expiry year, while still highlighting each failing expiry field. Rules: CCRM-BR-131.
- **CCRM-REQ-F-111** (business rule): The system shall check every changed field. It shall keep the screen for correction when any check fails, and otherwise ask the user to confirm with 'Changes validated.Press F5 to save'. *As built today:* While card details are shown, when the user has changed the embossed name, status, or expiry month or year, the system shall check each changed field and, if any check fails, keep the screen in the 'changes have errors' state ('E') showing the entered values for correction. Rules: CCRM-BR-132.
- **CCRM-REQ-F-112** (business rule): The system shall check every changed field. It shall keep the screen for correction when any check fails, and otherwise ask the user to confirm with 'Changes validated.Press F5 to save'. *As built today:* While card details are shown, when all changed fields pass their checks, the system shall move to awaiting confirmation (state 'N') and show the message 'Changes validated.Press F5 to save'. Rules: CCRM-BR-133.
- **CCRM-REQ-F-113** (business rule): When the entered details match the stored details, ignoring case, the system shall treat them as no change and not ask for confirmation. *As built today:* When the entered card data is the same as the stored data, ignoring upper and lower case, the system shall treat it as no change, skip the field checks and not ask for confirmation. Rules: CCRM-BR-134.

### Business rules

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

### Key entities

- CSMSG02Y (file record)
- CVACT02Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CVCRD01Y (working storage)
- CVCUS01Y (working storage)

### Needs clarification

- SME-109: On the card update screen, should the operator be allowed to change the card's expiry day? (Card operations business owner) On CCRM-BR-126, CCRM-BR-131, CCRM-BR-133, CCRM-BR-134.
- SME-110: When the card update process reaches a state it does not recognise, what should the operator see, what diagnostic details should be recorded, and how should the system recover? (Application architecture) On CCRM-BR-126, CCRM-BR-128, CCRM-BR-130, CCRM-BR-131, CCRM-BR-133, CCRM-BR-134.
- SME-111: When a card update finds that someone else changed the card in the meantime, should the screen show the newly stored values or the operator's own entries? Which message should take priority? (Card operations business owner) On CCRM-BR-126, CCRM-BR-131, CCRM-BR-133, CCRM-BR-134.
- SME-112: On the card update screen, a cardholder name made up only of zeros is treated as 'not entered'. Should it still be treated that way? (Card operations business analyst) On CCRM-BR-126, CCRM-BR-128, CCRM-BR-130, CCRM-BR-133.
- SME-113: Should the expiry day entered on the card update screen be validated, or is it meant to be carried through without any checks? (Card operations business analyst) On CCRM-BR-126, CCRM-BR-128, CCRM-BR-130, CCRM-BR-133.
- SME-114: On the card update screen, exactly which situations count as 'returning from or going to the card list' (which keys or originating screens)? (Application architecture) On CCRM-BR-126, CCRM-BR-128, CCRM-BR-130, CCRM-BR-133.
- DEF-053: Is this intended? The only expiry-year check is the 1950-2099 range, so an expiry date already in the past is accepted. The year paragraph also carries the month's comment 'Must be 1 to 12', which suggests it was copied and not adapted. (Subject-matter expert) On CCRM-BR-128, CCRM-BR-130, CCRM-BR-131.
- DEF-080: Is this intended? The decision paragraph has a branch for the committed state ('C') that resets the screen to show details and clears the account and card when there is no calling transaction, but it can never run: the main routine always handles 'C' (and 'L'/'F') before the decision paragraph is performed. (Subject-matter expert) On CCRM-BR-133, CCRM-BR-134.

### Decision table gaps

None.
