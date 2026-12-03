# Requirements: Change and save a card's details (CCRM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Credit Card Record Management · Credit Card Record Management · runs as online · risk medium

## Introduction

Card operations users change a card's embossed name, active status and expiry month and year, review the validated change, and confirm it to save it to the card record. The save must never overwrite changes someone else made since the card was fetched. It must never change the expiry day, and must never save without explicit confirmation. Every outcome must be reported clearly: no change, errors, awaiting confirmation, saved, could not lock, update failed.

**User story:** As a card operations user, I want to change a card's embossed name, active status and expiry date and confirm the change, so that the card master record holds the correct details without overwriting someone else's changes.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C08-N-01**: The system shall handle each submission on the card update screen as a fresh read of what the user entered and move the edit to its next step, with nothing carried over from earlier entries. (restates CCRM-REQ-F-080, CCRM-REQ-F-082)
- **CCRM-C08-N-02**: The system shall treat a name, active status, expiry month or expiry year entered as '*' or blank as not supplied. The expiry day is not editable: the card keeps its original expiry day. (restates CCRM-REQ-F-081, CCRM-REQ-F-083)
- **CCRM-C08-N-03**: When the entered name, active status and expiry date match the fetched values, ignoring case, the system shall show 'No change detected with respect to values fetched.' and shall not ask for confirmation. (restates CCRM-REQ-F-084)
- **CCRM-C08-N-04**: The system shall accept only 'Y' or 'N' as the card active status, otherwise showing 'Card Active Status must be Y or N'. (restates CCRM-REQ-F-085)
- **CCRM-C08-N-05**: Once changes have passed the checks and are awaiting confirmation or have been saved, the system shall not check them again. (restates CCRM-REQ-F-086)
- **CCRM-C08-N-06**: When the changes fail a check, the system shall save nothing and show the user's entered values, with the card's original expiry day, for correction, together with the error and 'Update card details presented above.'. (restates CCRM-REQ-F-087, CCRM-REQ-F-096)
- **CCRM-C08-N-07**: The system shall save validated changes only when the user explicitly confirms with F5; any other action leaves them unsaved and awaiting confirmation. (restates CCRM-REQ-F-088)
- **CCRM-C08-N-08**: If the card cannot be locked for update, or the update fails, the system shall leave the card unchanged and tell the user 'Could not lock record for update' or 'Update of record failed' respectively, with 'Changes unsuccessful. Please try again'. (restates CCRM-REQ-F-089, CCRM-REQ-F-092)
- **CCRM-C08-N-09**: If the stored card's CVV, name, expiry date or active status differs from what was fetched, the system shall not save, shall show 'Record changed by some one else. Please review' and shall refresh the details to the stored values. (restates CCRM-REQ-F-090)
- **CCRM-C08-N-10**: When the user confirms and no one else has changed the card, the system shall save the new name, active status, the searched account number and an expiry date made of the entered year and month and the original day. (restates CCRM-REQ-F-091)
- **CCRM-C08-N-11**: If the edit reaches a state the system does not recognise, the system shall stop with 'UNEXPECTED DATA SCENARIO' rather than continue. (restates CCRM-REQ-F-093)
- **CCRM-C08-N-12**: The system shall show the information message for the current step on the information line and any error on the error line. Just after fetch or when no change is detected, it shall show the stored details with 'Details of selected card shown above'. (restates CCRM-REQ-F-094, CCRM-REQ-F-095)

## Requirements

### Requirement 1: CCRM-REQ-F-080 (design note)

**Business need (CCRM-C08-N-01):** The system shall handle each submission on the card update screen as a fresh read of what the user entered and move the edit to its next step, with nothing carried over from earlier entries.

**As built today:** When the operator is not exiting with PF3, not just arriving from the menu or card list (first entry or PF12 return), and the update is neither completed ('C') nor failed ('L', 'F'), the system shall read and check the screen input, decide the next update step from the update state and redisplay the card update screen.

#### Acceptance criteria

1. When the operator is not exiting with PF3, not just arriving from the menu or card list (first entry or PF12 return), and the update is neither completed ('C') nor failed ('L', 'F'), the system shall read and check the screen input, decide the next update step from the update state and redisplay the card update screen. (rules CCRM-BR-091, CCRM-BR-092)
2. GIVEN Screen state: card details shown; Key pressed: Enter WHEN the Card Update program processes these inputs THEN Input checked, next step decided and screen redisplayed (CCRM-C08-AC-01; CCRM-BR-091) *Legacy interaction: PF3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN key pressed: Enter; change action: 'S'; new cardholder name: JOHN SMITH WHEN the update is neither completed ('C') nor failed ('L', 'F'), and this is not a first entry or a PF12 return from the card list, THE Card Update function processes these inputs THEN The inputs are checked and the screen is shown again with the next prompt, for example 'Changes validated.Press F5 to save' (CCRM-C08-AC-02; CCRM-BR-092) *Legacy interaction: PF3, PF12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN key pressed: PF3 WHEN the update is neither completed ('C') nor failed ('L', 'F'), and this is not a first entry or a PF12 return from the card list, THE Card Update function processes these inputs THEN This path is not taken; the user leaves the screen instead (CCRM-C08-AC-03; CCRM-BR-092) *Legacy interaction: PF3, PF12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: CCRM-REQ-F-081 (design note)

**Business need (CCRM-C08-N-02):** The system shall treat a name, active status, expiry month or expiry year entered as '*' or blank as not supplied. The expiry day is not editable: the card keeps its original expiry day.

**As built today:** When the user submits the card update screen, the system shall treat the cardholder name, active status, expiry month or expiry year entered as '*' or left blank as not supplied, and otherwise take the entered value as the new value.

#### Acceptance criteria

1. When the user submits the card update screen, the system shall treat the cardholder name, active status, expiry month or expiry year entered as '*' or left blank as not supplied, and otherwise take the entered value as the new value. (rules CCRM-BR-093, CCRM-BR-094, CCRM-BR-095, CCRM-BR-096, CCRM-BR-097)
2. GIVEN Active status entered: * WHEN the card update processes these inputs THEN Status treated as not supplied (later rejected with 'Card Active Status must be Y or N') (CCRM-C08-AC-04; CCRM-BR-093)
3. GIVEN Active status entered: N WHEN the card update processes these inputs THEN 'N' taken as the new status (CCRM-C08-AC-05; CCRM-BR-093)
4. GIVEN Card name entered: *; Expiry month entered: 09 WHEN the Card Update program processes these inputs THEN Name treated as not supplied; new expiry month '09' (CCRM-C08-AC-06; CCRM-BR-094)
5. GIVEN Expiry year entered: * WHEN the Card Update program processes these inputs THEN Expiry year treated as not supplied (CCRM-C08-AC-07; CCRM-BR-095)
6. GIVEN expiry month entered: '*' WHEN the Card Update function processes these inputs THEN New expiry month treated as empty (later reported as missing) (CCRM-C08-AC-08; CCRM-BR-096)
7. GIVEN expiry month entered: 07 WHEN the Card Update function processes these inputs THEN New expiry month is 07 (CCRM-C08-AC-09; CCRM-BR-096)
8. GIVEN cardholder name entered: (blank) WHEN the Card Update function processes these inputs THEN New name treated as empty (later reported as 'Card name not provided') (CCRM-C08-AC-10; CCRM-BR-097)
9. GIVEN cardholder name entered: JANE DOE WHEN the Card Update function processes these inputs THEN New cardholder name is JANE DOE (CCRM-C08-AC-11; CCRM-BR-097)

### Requirement 3: CCRM-REQ-F-082 (design note)

**Business need (CCRM-C08-N-01):** The system shall handle each submission on the card update screen as a fresh read of what the user entered and move the edit to its next step, with nothing carried over from earlier entries.

**As built today:** The system shall clear the previous new-value details before reading the card update screen.

#### Acceptance criteria

1. The system shall clear the previous new-value details before reading the card update screen. (rules CCRM-BR-098)
2. GIVEN On the previous submission the user entered the new name 'JANE SMITH' on the card update screen WHEN The user submits the screen again with the name field blank THEN The new name is treated as not supplied; 'JANE SMITH' is not carried over from the earlier submission (CCRM-C08-AC-37; CCRM-BR-098)

### Requirement 4: CCRM-REQ-F-083 (design note)

**Business need (CCRM-C08-N-02):** The system shall treat a name, active status, expiry month or expiry year entered as '*' or blank as not supplied. The expiry day is not editable: the card keeps its original expiry day.

**As built today:** The system shall take the expiry day exactly as it comes back from the screen, without '*' or blank handling, so that the day originally read from the card, held in a hidden and protected field, is written unchanged into the new expiry date.

#### Acceptance criteria

1. The system shall take the expiry day exactly as it comes back from the screen, without '*' or blank handling, so that the day originally read from the card, held in a hidden and protected field, is written unchanged into the new expiry date. (rules CCRM-BR-099, CCRM-BR-098)
2. GIVEN Expiry day returned: 31 WHEN the Card Update program processes these inputs THEN New expiry day '31' (CCRM-C08-AC-12; CCRM-BR-098) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: CCRM-REQ-F-084 (business rule)

**Business need (CCRM-C08-N-03):** When the entered name, active status and expiry date match the fetched values, ignoring case, the system shall show 'No change detected with respect to values fetched.' and shall not ask for confirmation.

**As built today:** When the card name, active status and expiry date the user submits match the values fetched for the card, ignoring upper/lower case, the system shall show 'No change detected with respect to values fetched.', skip the field checks and not ask for confirmation to save.

#### Acceptance criteria

1. When the card name, active status and expiry date the user submits match the values fetched for the card, ignoring upper/lower case, the system shall show 'No change detected with respect to values fetched.', skip the field checks and not ask for confirmation to save. (rules CCRM-BR-100)
2. GIVEN fetched name: JOHN SMITH; fetched status / expiry: Y / 2027-05; entered name: john smith; entered status / expiry: Y / 05 / 2027 WHEN the card update screen processes these inputs THEN 'No change detected with respect to values fetched.'; no confirmation prompt (CCRM-C08-AC-13; CCRM-BR-100)
3. GIVEN fetched name: JOHN SMITH; entered name: JOHN SMYTH WHEN the card update screen processes these inputs THEN Change detected; fields are checked (CCRM-C08-AC-14; CCRM-BR-100)

### Requirement 6: CCRM-REQ-F-085 (business rule)

**Business need (CCRM-C08-N-04):** The system shall accept only 'Y' or 'N' as the card active status, otherwise showing 'Card Active Status must be Y or N'.

**As built today:** If the card active status is missing or is not 'Y' or 'N', then the system shall flag the input in error with 'Card Active Status must be Y or N', and otherwise mark the status valid.

#### Acceptance criteria

1. If the card active status is missing or is not 'Y' or 'N', then the system shall flag the input in error with 'Card Active Status must be Y or N', and otherwise mark the status valid. (rules CCRM-BR-101, CCRM-BR-102)
2. GIVEN Card Active Status: '0' WHEN the Card Status Validation processes these inputs THEN An input error is flagged ('Card Active Status must be Y or N'). (CCRM-C08-AC-15; CCRM-BR-101)
3. GIVEN Card Active Status: 'Y' WHEN the Card Status Validation processes these inputs THEN No error; the status is valid. (CCRM-C08-AC-16; CCRM-BR-101)
4. GIVEN Card Active Status: 'X' WHEN the Card Detail Validation processes these inputs THEN The input is in error and 'Card Active Status must be Y or N' is shown. (CCRM-C08-AC-17; CCRM-BR-102) *Legacy interaction: Y or N. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
5. GIVEN Card Active Status: blank WHEN the Card Detail Validation processes these inputs THEN The input is in error and 'Card Active Status must be Y or N' is shown. (CCRM-C08-AC-18; CCRM-BR-102) *Legacy interaction: Y or N. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
6. GIVEN Card Active Status: 'N' WHEN the Card Detail Validation processes these inputs THEN The status is accepted as valid. (CCRM-C08-AC-19; CCRM-BR-102) *Legacy interaction: Y or N. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: CCRM-REQ-F-086 (design note)

**Business need (CCRM-C08-N-05):** Once changes have passed the checks and are awaiting confirmation or have been saved, the system shall not check them again.

**As built today:** While the changes have already passed the checks and await confirmation (state 'N') or have been saved (state 'C'), the system shall treat the card fields as valid and not check them again.

#### Acceptance criteria

1. While the changes have already passed the checks and await confirmation (state 'N') or have been saved (state 'C'), the system shall treat the card fields as valid and not check them again. (rules CCRM-BR-103)
2. GIVEN update state: 'N' (awaiting confirmation) WHEN the card update screen processes these inputs THEN Card fields are not re-checked; the fields are protected on the screen (CCRM-C08-AC-20; CCRM-BR-103)

### Requirement 8: CCRM-REQ-F-087 (business rule)

**Business need (CCRM-C08-N-06):** When the changes fail a check, the system shall save nothing and show the user's entered values, with the card's original expiry day, for correction, together with the error and 'Update card details presented above.'.

**As built today:** When the entered changes fail validation (change state 'E'), the system shall save nothing, redisplay the entered values for correction and show the information message 'Update card details presented above.' alongside the validation error.

#### Acceptance criteria

1. When the entered changes fail validation (change state 'E'), the system shall save nothing, redisplay the entered values for correction and show the information message 'Update card details presented above.' alongside the validation error. (rules CCRM-BR-104, CCRM-BR-105)
2. GIVEN Card name entered: J0HN; Key pressed: Enter WHEN the Card Update decision processes these inputs THEN No update; entered values shown with 'Update card details presented above.' (CCRM-C08-AC-21; CCRM-BR-104)
3. GIVEN new card active status: X WHEN the Card Update screen processes these inputs THEN Error 'Card Active Status must be Y or N' and information 'Update card details presented above.' (CCRM-C08-AC-22; CCRM-BR-105)

### Requirement 9: CCRM-REQ-F-088 (business rule)

**Business need (CCRM-C08-N-07):** The system shall save validated changes only when the user explicitly confirms with F5; any other action leaves them unsaved and awaiting confirmation.

**As built today:** While changes have been validated and are awaiting confirmation (change state 'N'), when the operator presses any key other than PF5, the system shall save nothing and redisplay the entered values, keeping the changes awaiting confirmation.

#### Acceptance criteria

1. While changes have been validated and are awaiting confirmation (change state 'N'), when the operator presses any key other than PF5, the system shall save nothing and redisplay the entered values, keeping the changes awaiting confirmation. (rules CCRM-BR-106, CCRM-BR-107)
2. GIVEN Change state: 'N'; Key pressed: Enter WHEN the Card Update decision processes these inputs THEN No update; 'Changes validated.Press F5 to save' shown again (CCRM-C08-AC-23; CCRM-BR-107) *Legacy interaction: PF5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 10: CCRM-REQ-F-089 (error handling)

**Business need (CCRM-C08-N-08):** If the card cannot be locked for update, or the update fails, the system shall leave the card unchanged and tell the user 'Could not lock record for update' or 'Update of record failed' respectively, with 'Changes unsuccessful. Please try again'.

**As built today:** If the user confirms a save with PF5 and the card record (file 'CARDDAT') cannot be read and locked for update, then the system shall not change the card, show 'Could not lock record for update' unless another error message is already set, and show 'Changes unsuccessful. Please try again'.

#### Acceptance criteria

1. If the user confirms a save with PF5 and the card record (file 'CARDDAT') cannot be read and locked for update, then the system shall not change the card, show 'Could not lock record for update' unless another error message is already set, and show 'Changes unsuccessful. Please try again'. (rules CCRM-BR-108, CCRM-BR-109)
2. GIVEN key pressed: PF5; change action: 'N'; lock read result: record held by another task WHEN the Card Update function processes these inputs THEN No update; error 'Could not lock record for update' and information 'Changes unsuccessful. Please try again'; change action becomes 'L' (CCRM-C08-AC-24; CCRM-BR-108) *Legacy interaction: PF5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Key pressed: PF5 on 'Changes validated.Press F5 to save'; Card record lock: not obtained WHEN the Card Update screen processes these inputs THEN Screen shows 'Changes unsuccessful. Please try again' (CCRM-C08-AC-25; CCRM-BR-109) *Legacy interaction: PF5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 11: CCRM-REQ-F-090 (error handling)

**Business need (CCRM-C08-N-09):** If the stored card's CVV, name, expiry date or active status differs from what was fetched, the system shall not save, shall show 'Record changed by some one else. Please review' and shall refresh the details to the stored values.

**As built today:** If any of the stored card's CVV, name, expiry year, month, day or active status differs from the originally fetched values, then the system shall flag 'Record changed by some one else. Please review', refresh the original details from the stored record and skip the update.

#### Acceptance criteria

1. If any of the stored card's CVV, name, expiry year, month, day or active status differs from the originally fetched values, then the system shall flag 'Record changed by some one else. Please review', refresh the original details from the stored record and skip the update. (rules CCRM-BR-110)
2. GIVEN name shown when the card was fetched: JOHN SMITH; name now on the card file: JOHN A SMITH (changed by another user); key pressed: PF5 to save changes WHEN the Card Update Concurrency Check processes these inputs THEN The card is not updated; the message 'Record changed by some one else. Please review' is shown with the details refreshed from the stored card. (CCRM-C08-AC-27; CCRM-BR-110)
3. GIVEN active status shown when fetched: 'Y'; active status now on the card file: 'N'; key pressed: PF5 WHEN the Card Update Concurrency Check processes these inputs THEN The update is skipped, 'Record changed by some one else. Please review' is shown and the original status becomes 'N'. (CCRM-C08-AC-28; CCRM-BR-110)
4. GIVEN stored CVV, name, expiry and status: same as when fetched; key pressed: PF5 WHEN the Card Update Concurrency Check processes these inputs THEN No change is detected and the card is rewritten with the new values. (CCRM-C08-AC-29; CCRM-BR-110)

### Requirement 12: CCRM-REQ-F-091 (business rule)

**Business need (CCRM-C08-N-10):** When the user confirms and no one else has changed the card, the system shall save the new name, active status, the searched account number and an expiry date made of the entered year and month and the original day.

**As built today:** When the user confirms validated changes with PF5 and the locked card record has not been changed by anyone else, the system shall rewrite the card master record (CARDDAT) with the new name, the entered active status, the account number from the search and the expiry date as year-month-day, using the entered year and month and the original day.

#### Acceptance criteria

1. When the user confirms validated changes with PF5 and the locked card record has not been changed by anyone else, the system shall rewrite the card master record (CARDDAT) with the new name, the entered active status, the account number from the search and the expiry date as year-month-day, using the entered year and month and the original day. (rules CCRM-BR-111)
2. GIVEN Card 4111111111111111 was fetched for account 00000000001 with name 'JOHN SMITH', active status 'Y' and expiry date '2027-09-30'. The user entered name 'JANE SMITH', active status 'N', expiry month '12' and expiry year '2028', and the changes are awaiting confirmation. The stored card has not changed since it was fetched. WHEN The user presses F5 THEN The card record is rewritten with name 'JANE SMITH', active status 'N', account number 00000000001 and expiry date '2028-12-30' (CCRM-C08-AC-35; CCRM-BR-111)

### Requirement 13: CCRM-REQ-F-092 (error handling)

**Business need (CCRM-C08-N-08):** If the card cannot be locked for update, or the update fails, the system shall leave the card unchanged and tell the user 'Could not lock record for update' or 'Update of record failed' respectively, with 'Changes unsuccessful. Please try again'.

**As built today:** If the rewrite of the card record fails (change state 'F'), then the system shall report 'Update of record failed' and show 'Changes unsuccessful. Please try again'.

#### Acceptance criteria

1. If the rewrite of the card record fails (change state 'F'), then the system shall report 'Update of record failed' and show 'Changes unsuccessful. Please try again'. (rules CCRM-BR-112, CCRM-BR-109)
2. GIVEN Key pressed: PF5; Card record rewrite: failed after lock WHEN the Card Update screen processes these inputs THEN Screen shows 'Changes unsuccessful. Please try again' (CCRM-C08-AC-26; CCRM-BR-109) *Legacy interaction: PF5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Rewrite result: not NORMAL WHEN the card update processes these inputs THEN Message 'Update of record failed'; info line 'Changes unsuccessful. Please try again' (CCRM-C08-AC-30; CCRM-BR-112)

### Requirement 14: CCRM-REQ-F-093 (error handling)

**Business need (CCRM-C08-N-11):** If the edit reaches a state the system does not recognise, the system shall stop with 'UNEXPECTED DATA SCENARIO' rather than continue.

**As built today:** If the card update decision meets a change state it does not recognise, then the system shall send the message 'UNEXPECTED DATA SCENARIO' (code '0001') to the terminal and end abnormally with abend code '9999'.

#### Acceptance criteria

1. If the card update decision meets a change state it does not recognise, then the system shall send the message 'UNEXPECTED DATA SCENARIO' (code '0001') to the terminal and end abnormally with abend code '9999'. (rules CCRM-BR-113)
2. GIVEN Change state carried between screens: 'X' (corrupted) WHEN the Card Update program processes these inputs THEN 'UNEXPECTED DATA SCENARIO' sent and task abends with '9999' (CCRM-C08-AC-31; CCRM-BR-113)

### Requirement 15: CCRM-REQ-F-094 (formatting)

**Business need (CCRM-C08-N-12):** The system shall show the information message for the current step on the information line and any error on the error line. Just after fetch or when no change is detected, it shall show the stored details with 'Details of selected card shown above'.

**As built today:** The system shall show the information message chosen for the current update state on the information line of the card update screen, and any pending error or return message on the error line.

#### Acceptance criteria

1. The system shall show the information message chosen for the current update state on the information line of the card update screen, and any pending error or return message on the error line. (rules CCRM-BR-114)
2. GIVEN Update state: changes validated ('N'); Pending message: (none) WHEN the card update screen processes these inputs THEN Information line 'Changes validated.Press F5 to save'; error line blank (CCRM-C08-AC-32; CCRM-BR-114)
3. GIVEN Update state: not fetched; Pending message: 'Card number not provided' WHEN the card update screen processes these inputs THEN Information line 'Please enter Account and Card Number'; error line 'Card number not provided' (CCRM-C08-AC-33; CCRM-BR-114)

### Requirement 16: CCRM-REQ-F-095 (formatting)

**Business need (CCRM-C08-N-12):** The system shall show the information message for the current step on the information line and any error on the error line. Just after fetch or when no change is detected, it shall show the stored details with 'Details of selected card shown above'.

**As built today:** When the card update screen is redisplayed (not a fresh entry) with card details just fetched or no change detected (change state 'S'), the system shall show the card name, active status, expiry day, month and year as read from the card record, with the information message 'Details of selected card shown above'.

#### Acceptance criteria

1. When the card update screen is redisplayed (not a fresh entry) with card details just fetched or no change detected (change state 'S'), the system shall show the card name, active status, expiry day, month and year as read from the card record, with the information message 'Details of selected card shown above'. (rules CCRM-BR-115, CCRM-BR-116)
2. GIVEN Card 4111111111111111 is stored with name 'JOHN SMITH', active status 'Y' and expiry date '2027-09-30', and has just been fetched on the card update screen (change state 'S') WHEN The card update screen is redisplayed THEN It shows name 'JOHN SMITH', active status 'Y', expiry day '30', month '09' and year '2027', with the information message 'Details of selected card shown above' (CCRM-C08-AC-36; CCRM-BR-115, CCRM-BR-116)

### Requirement 17: CCRM-REQ-F-096 (formatting)

**Business need (CCRM-C08-N-06):** When the changes fail a check, the system shall save nothing and show the user's entered values, with the card's original expiry day, for correction, together with the error and 'Update card details presented above.'.

**As built today:** When the card update screen is redisplayed after the user has entered changes (state 'E', 'N', 'C', 'L' or 'F'), the system shall show the user's entered name, active status, expiry month and expiry year, and the card's original expiry day, which the user cannot change.

#### Acceptance criteria

1. When the card update screen is redisplayed after the user has entered changes (state 'E', 'N', 'C', 'L' or 'F'), the system shall show the user's entered name, active status, expiry month and expiry year, and the card's original expiry day, which the user cannot change. (rules CCRM-BR-117)
2. GIVEN Entered name / status / month / year: JANE DOE / N / 11 / 2028; Original expiry day: 30; Update state: 'N' WHEN the card update screen processes these inputs THEN Screen shows JANE DOE, N, 11, 2028 and day 30 (CCRM-C08-AC-34; CCRM-BR-117)
