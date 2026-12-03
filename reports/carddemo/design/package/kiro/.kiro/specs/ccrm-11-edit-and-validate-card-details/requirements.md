# Requirements: Edit and validate card details (CCRM-C11)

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
