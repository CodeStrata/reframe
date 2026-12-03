# Design: Change and save a card's details (CCRM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Card operations users change a card's embossed name, active status and expiry month and year, review the validated change, and confirm it to save it to the card record. The save must never overwrite changes someone else made since the card was fetched. It must never change the expiry day, and must never save without explicit confirmation. Every outcome must be reported clearly: no change, errors, awaiting confirmation, saved, could not lock, update failed.

Runs as online. Journeys: J12, J13.

## Screens and components

### Update card (S-CARD-UPDATE)

Change a card's name on card, status or expiry month/year and save it safely: find the card (or arrive with it from the list or details), edit, review the checked changes, then save; a change by someone else since loading is caught. Tab order: account number, card number, Find card, name, status, expiry month, expiry year, Review changes, Save changes, Discard changes.

Prototype: `ui-reference/index.html#/S-CARD-UPDATE`. Replaces the legacy screens CCRDUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Card details | form | Editable once a card is loaded. Shows the stored values after a fetch and the user's entered values after a review or save attempt; the expiry day is kept unchanged and not shown. |  |  | CCRM-REQ-F-081, CCRM-REQ-F-082, CCRM-REQ-F-083, CCRM-REQ-F-095, CCRM-REQ-F-096 |
| Card status | radio | Active (Y) or Inactive (N) as a labelled radio group, replacing the typed Y/N | One must be chosen: 'Card Active Status must be Y or N'; choose Active or Inactive. |  | CCRM-REQ-F-085 |
| Review changes | button | Checks every changed field; each failing field is marked inline and the summary shows the first message in the order name, status, expiry month, expiry year, with 'Update card details presented above.'. If nothing differs from the stored values (ignoring case): 'No change detected with respect to values fetched.' and no save is offered. When all pass: 'Changes validated.Press F5 to save', worded 'Changes validated. Press Save changes (Ctrl+S) to save.' | Shows the first failing field's message in the order name, active status, expiry month, expiry year, while marking every failing field. |  | CCRM-REQ-F-084, CCRM-REQ-F-086, CCRM-REQ-F-087 |
| Save changes | button | Primary action, enabled only after Review changes passes and nothing has been edited since; any other action saves nothing and keeps the changes waiting. Locks and re-reads the card: if anyone else changed it since it was loaded, nothing is saved and the fresh values show with 'Record changed by some one else. Please review'. Success: 'Changes committed to database'. Lock failure: 'Could not lock record for update'; rewrite failure: 'Update of record failed'; both with 'Changes unsuccessful. Please try again'. |  |  | CCRM-REQ-F-088, CCRM-REQ-F-089, CCRM-REQ-F-090, CCRM-REQ-F-091, CCRM-REQ-F-092 |
| Status message | message | One message region (status / alert) replacing the information and error lines: the message for the current step ('Please enter Account and Card Number', 'Details of selected card shown above', 'Update card details presented above.', 'Changes validated', 'Changes committed to database', 'Changes unsuccessful. Please try again') and any error; an unexpected state shows 'UNEXPECTED DATA SCENARIO' and offers to start again instead of ending the session. |  |  | CCRM-REQ-F-093, CCRM-REQ-F-094 |

Also in its journeys, with nothing of this capability: Credit cards (S-CARD-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CCRM-BR-106 Handle unconfirmed, completed and unexpected states: an unsupported key.
- CCRM-BR-116 Announce selected card details shown: session plumbing.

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
| CCRM-BR-091 | Process operator input and respond | design note | WHEN the operator is not exiting with PF3, not just arriving from the menu or card list, and no save has just completed or failed, THE Card Update program SHALL read and check the screen input, decide the next update step and redisplay the card update screen. | medium | app/cbl/COCRDUPC.cbl:535-543 |
| CCRM-BR-092 | Route ordinary requests to input processing | design note | WHEN the user responds to the card update screen without pressing PF3, the update is neither completed ('C') nor failed ('L', 'F'), and this is not a first entry or a PF12 return from the card list, THE Card Update function SHALL read and check the screen inputs, decide the next step from the update state and redisplay the screen. | medium | app/cbl/COCRDUPC.cbl:429-543, app/cbl/COCRDUPC.cbl:564-573, app/cbl/COCRDUPC.cbl:948-1027 |
| CCRM-BR-093 | Interpret entered card active status | design note | WHEN the user submits the card update screen, THE card update SHALL treat an active status entered as '*' or left blank as not supplied, and otherwise take the entered status as the new active status. | medium | app/cbl/COCRDUPC.cbl:614-619, app/cbl/COCRDUPC.cbl:850-858 |
| CCRM-BR-094 | Interpret placeholder entries as not supplied | design note | WHEN the operator submits the card update screen with the card name, card status, expiry month or expiry year entered as '*' or left blank, THE Card Update program SHALL treat that field as not supplied, and otherwise SHALL take the entered value as the new value. | medium | app/cbl/COCRDUPC.cbl:586, app/cbl/COCRDUPC.cbl:607-635 |
| CCRM-BR-095 | Interpret entered expiry year | design note | WHEN the operator submits the card update screen with the expiry year entered as '*' or left blank, THE Card Update program SHALL treat the new expiry year as not supplied, and otherwise SHALL take the entered year as the new expiry year. | medium | app/cbl/COCRDUPC.cbl:630-635 |
| CCRM-BR-096 | Interpret entered expiry month | design note | WHEN the user submits the card update screen with the expiry month entered as '*' or left blank, THE Card Update function SHALL treat the new expiry month as not supplied; otherwise it SHALL take the entered value as the new expiry month. | medium | app/cbl/COCRDUPC.cbl:623-628 |
| CCRM-BR-097 | Interpret entered cardholder name | design note | WHEN the user submits the card update screen with the cardholder name entered as '*' or left blank, THE Card Update function SHALL treat the new name as not supplied; otherwise it SHALL take the entered value as the new cardholder name. | medium | app/cbl/COCRDUPC.cbl:607-612 |
| CCRM-BR-098 | Interpret placeholder entries as not supplied | design note | THE Card Update program SHALL clear the previous new-value details before reading the screen and SHALL take the expiry day exactly as returned by the screen, with no '*' or blank handling. | medium | app/cbl/COCRDUPC.cbl:586, app/cbl/COCRDUPC.cbl:607-635 |
| CCRM-BR-099 | Accept entered expiry day as is | design note | WHEN the operator submits the card update screen, THE Card Update program SHALL take the expiry day exactly as it comes back from the screen, without the '*' or blank handling used for other fields; the day field is hidden and protected, so it carries back the day originally read from the card and is written unchanged into the new expiry date. | medium | app/cbl/COCRDUPC.cbl:621, app/bms/COCRDUP.bms:142-146, app/cbl/COCRDUPC.cbl:1107-1123, app/cbl/COCRDUPC.cbl:1467-1474 |
| CCRM-BR-100 | Detect absence of changes to card details | business rule | WHEN the card name, active status and expiry date the user submits match the values fetched for the card, ignoring upper/lower case, THE card update screen SHALL show 'No change detected with respect to values fetched.', skip the field checks and not ask for confirmation to save. | high | app/cbl/COCRDUPC.cbl:187-188, app/cbl/COCRDUPC.cbl:641-693, app/cbl/COCRDUPC.cbl:971-977, app/cbl/COCRDUPC.cbl:1170-1197 |
| CCRM-BR-101 | Validate card active status | business rule | IF the card status is missing or is not 'Y' or 'N', THEN THE Card Status Validation SHALL flag an input error | medium | app/cbl/COCRDUPC.cbl:845,850-853,858-859,861,863,865-866,871-872, app/cbl/COCRDUPC.cbl:845-873 |
| CCRM-BR-102 | Validate card active status | business rule | IF the active status is missing or is not 'Y' or 'N', THEN THE Card Detail Validation SHALL flag the input in error with 'Card Active Status must be Y or N'; otherwise mark the status valid | medium | app/cbl/COCRDUPC.cbl:845,850-859,861,863-872, app/cbl/COCRDUPC.cbl:845-873 |
| CCRM-BR-103 | Detect absence of changes to card details | design note | WHEN the changes have already passed the checks and await confirmation (state 'N') or have been saved (state 'C'), THE card update screen SHALL treat the card fields as valid and not check them again. | high | app/cbl/COCRDUPC.cbl:187-188, app/cbl/COCRDUPC.cbl:641-693, app/cbl/COCRDUPC.cbl:971-977, app/cbl/COCRDUPC.cbl:1170-1197 |
| CCRM-BR-104 | Redisplay when edits fail or await confirmation | business rule | WHEN the entered changes fail validation (change state 'E'), THE Card Update decision SHALL save nothing and redisplay the entered values for correction. | medium | app/cbl/COCRDUPC.cbl:696-714, app/cbl/COCRDUPC.cbl:982-983, app/cbl/COCRDUPC.cbl:1006-1007, app/cbl/COCRDUPC.cbl:1113-1123 |
| CCRM-BR-105 | Prompt user to correct card changes | formatting | WHEN the user's changes to the card failed validation (change action 'E'), THE Card Update screen SHALL show the information message 'Update card details presented above.' alongside the validation error. | medium | app/cbl/COCRDUPC.cbl:1147-1148, app/cbl/COCRDUPC.cbl:164-165, app/cbl/COCRDUPC.cbl:696-712 |
| CCRM-BR-106 | Handle unconfirmed, completed and unexpected states | legacy interaction | WHEN changes have been validated and are awaiting confirmation (change state 'N') and the operator presses any key other than PF5, THE Card Update decision SHALL save nothing and keep the changes awaiting confirmation. | medium | app/cbl/COCRDUPC.cbl:1006-1007, app/cbl/COCRDUPC.cbl:1019-1027, app/cbl/COCRDUPC.cbl:1531-1553, app/cbl/COCRDUPC.cbl:276-290 |
| CCRM-BR-107 | Redisplay when edits fail or await confirmation | business rule | WHEN changes are validated and awaiting confirmation (change state 'N') and the operator does not press PF5, THE Card Update decision SHALL save nothing and redisplay the entered values awaiting confirmation. | medium | app/cbl/COCRDUPC.cbl:696-714, app/cbl/COCRDUPC.cbl:982-983, app/cbl/COCRDUPC.cbl:1006-1007, app/cbl/COCRDUPC.cbl:1113-1123 |
| CCRM-BR-108 | Lock card record for update | error handling | WHEN the user confirms a save with PF5 and the card record (file 'CARDDAT') cannot be read and locked for update, THE Card Update function SHALL not change the card, show 'Could not lock record for update' unless another error message is already set, and show 'Changes unsuccessful. Please try again'. | medium | app/cbl/COCRDUPC.cbl:1420-1449, app/cbl/COCRDUPC.cbl:988-994, app/cbl/COCRDUPC.cbl:205-206, app/cbl/COCRDUPC.cbl:1153-1154 |
| CCRM-BR-109 | Inform user card update failed | formatting | WHEN a confirmed (PF5) save of card changes fails because the card record could not be locked (change state 'L') or the rewrite failed (change state 'F'), THE Card Update screen SHALL show the information message 'Changes unsuccessful. Please try again'. | medium | app/cbl/COCRDUPC.cbl:988-1001, app/cbl/COCRDUPC.cbl:1153-1156, app/cbl/COCRDUPC.cbl:170-171, app/cbl/COCRDUPC.cbl:289-290 |
| CCRM-BR-110 | Detect concurrent change before saving | error handling | IF any of the stored card's CVV, name, expiry year, month, day or active status differs from the originally fetched values, THEN THE Card Update Concurrency Check SHALL flag 'Record changed by some one else. Please review', refresh the original details from the stored record and skip the update | medium | app/cbl/COCRDUPC.cbl:1453-1457,1498-1501,1503-1511,1513-1519, app/cbl/COCRDUPC.cbl:1420-1520 |
| CCRM-BR-111 | Write updated card record | business rule | WHEN the user confirms validated changes with F5 and the locked card record has not been changed by anyone else, THE card update SHALL rewrite the card master record (CARDDAT) with the new name, the entered active status, the account number from the search and the expiry date as year-month-day, using the entered year and month and the original day. | high | app/cbl/COCRDUPC.cbl:1420-1492, app/cbl/COCRDUPC.cbl:987-1001, app/cbl/COCRDUPC.cbl:621, app/cbl/COCRDUPC.cbl:1153-1156 |
| CCRM-BR-112 | Write updated card record | error handling | WHEN the rewrite of the card record fails, THE card update SHALL report 'Update of record failed' and show 'Changes unsuccessful. Please try again'. | high | app/cbl/COCRDUPC.cbl:1420-1492, app/cbl/COCRDUPC.cbl:987-1001, app/cbl/COCRDUPC.cbl:621, app/cbl/COCRDUPC.cbl:1153-1156 |
| CCRM-BR-113 | Handle unconfirmed, completed and unexpected states | error handling | WHEN the card update decision meets a change state it does not recognise, THE Card Update program SHALL send the message 'UNEXPECTED DATA SCENARIO' (code '0001') to the terminal and end abnormally with abend code '9999'. | medium | app/cbl/COCRDUPC.cbl:1006-1007, app/cbl/COCRDUPC.cbl:1019-1027, app/cbl/COCRDUPC.cbl:1531-1553, app/cbl/COCRDUPC.cbl:276-290 |
| CCRM-BR-114 | Default search prompt and show messages | formatting | THE card update screen SHALL show the information message chosen for the current update state on the information line, and any pending error or return message on the error line. | medium | app/cbl/COCRDUPC.cbl:1139-1164 |
| CCRM-BR-115 | Show stored card details after fetch | formatting | WHEN the card update screen is redisplayed (not a fresh entry) with card details just fetched or no change detected (change state 'S'), THE Card Update screen SHALL show the card name, active status, expiry day, month and year as read from the card record. | medium | app/cbl/COCRDUPC.cbl:1084-1086, app/cbl/COCRDUPC.cbl:1107-1112 |
| CCRM-BR-116 | Announce selected card details shown | legacy interaction | WHEN the screen is redisplayed on re-entry with the card's details shown and not yet edited (change action 'S'), THE Card Update screen SHALL show the information message 'Details of selected card shown above'. | medium | app/cbl/COCRDUPC.cbl:1138-1161, app/cbl/COCRDUPC.cbl:160-161, app/cbl/COCRDUPC.cbl:281 |
| CCRM-BR-117 | Show user-entered changes with original day | formatting | WHEN the card update screen is redisplayed after the user has entered changes (state 'E', 'N', 'C', 'L' or 'F'), THE card update screen SHALL show the user's entered name, active status, expiry month and expiry year, and the card's original expiry day, which the user cannot change. | medium | app/cbl/COCRDUPC.cbl:1100-1123, app/cbl/COCRDUPC.cbl:1269 |

### Worked examples

- CCRM-BR-091: Screen state = card details shown; Key pressed = Enter → Input checked, next step decided and screen redisplayed
- CCRM-BR-092: key pressed = Enter; change action = 'S'; new cardholder name = JOHN SMITH → The inputs are checked and the screen is shown again with the next prompt, for example 'Changes validated.Press F5 to save'
- CCRM-BR-092: key pressed = PF3 → This path is not taken; the user leaves the screen instead
- CCRM-BR-093: Active status entered = * → Status treated as not supplied (later rejected with 'Card Active Status must be Y or N')
- CCRM-BR-093: Active status entered = N → 'N' taken as the new status
- CCRM-BR-094: Card name entered = *; Expiry month entered = 09 → Name treated as not supplied; new expiry month '09'
- CCRM-BR-095: Expiry year entered = * → Expiry year treated as not supplied
- CCRM-BR-096: expiry month entered = '*' → New expiry month treated as empty (later reported as missing)
- CCRM-BR-096: expiry month entered = 07 → New expiry month is 07
- CCRM-BR-097: cardholder name entered = (blank) → New name treated as empty (later reported as 'Card name not provided')
- CCRM-BR-097: cardholder name entered = JANE DOE → New cardholder name is JANE DOE
- CCRM-BR-098: Expiry day returned = 31 → New expiry day '31'
- CCRM-BR-100: fetched name = JOHN SMITH; fetched status / expiry = Y / 2027-05; entered name = john smith; entered status / expiry = Y / 05 / 2027 → 'No change detected with respect to values fetched.'; no confirmation prompt
- CCRM-BR-100: fetched name = JOHN SMITH; entered name = JOHN SMYTH → Change detected; fields are checked
- CCRM-BR-101: Card Active Status = '0' → An input error is flagged ('Card Active Status must be Y or N').
- CCRM-BR-101: Card Active Status = 'Y' → No error; the status is valid.
- CCRM-BR-102: Card Active Status = 'X' → The input is in error and 'Card Active Status must be Y or N' is shown.
- CCRM-BR-102: Card Active Status = blank → The input is in error and 'Card Active Status must be Y or N' is shown.
- CCRM-BR-102: Card Active Status = 'N' → The status is accepted as valid.
- CCRM-BR-103: update state = 'N' (awaiting confirmation) → Card fields are not re-checked; the fields are protected on the screen
- CCRM-BR-104: Card name entered = J0HN; Key pressed = Enter → No update; entered values shown with 'Update card details presented above.'
- CCRM-BR-105: new card active status = X → Error 'Card Active Status must be Y or N' and information 'Update card details presented above.'
- CCRM-BR-106: Change state = 'N'; Key pressed = Enter → No update; screen again shows 'Changes validated.Press F5 to save'
- CCRM-BR-107: Change state = 'N'; Key pressed = Enter → No update; 'Changes validated.Press F5 to save' shown again
- CCRM-BR-108: key pressed = PF5; change action = 'N'; lock read result = record held by another task → No update; error 'Could not lock record for update' and information 'Changes unsuccessful. Please try again'; change action becomes 'L'
- CCRM-BR-109: Key pressed = PF5 on 'Changes validated.Press F5 to save'; Card record lock = not obtained → Screen shows 'Changes unsuccessful. Please try again'
- CCRM-BR-109: Key pressed = PF5; Card record rewrite = failed after lock → Screen shows 'Changes unsuccessful. Please try again'
- CCRM-BR-110: name shown when the card was fetched = JOHN SMITH; name now on the card file = JOHN A SMITH (changed by another user); key pressed = PF5 to save changes → The card is not updated; the message 'Record changed by some one else. Please review' is shown with the details refreshed from the stored card.
- CCRM-BR-110: active status shown when fetched = 'Y'; active status now on the card file = 'N'; key pressed = PF5 → The update is skipped, 'Record changed by some one else. Please review' is shown and the original status becomes 'N'.
- CCRM-BR-110: stored CVV, name, expiry and status = same as when fetched; key pressed = PF5 → No change is detected and the card is rewritten with the new values.
- CCRM-BR-112: Rewrite result = not NORMAL → Message 'Update of record failed'; info line 'Changes unsuccessful. Please try again'
- CCRM-BR-113: Change state carried between screens = 'X' (corrupted) → 'UNEXPECTED DATA SCENARIO' sent and task abends with '9999'
- CCRM-BR-114: Update state = changes validated ('N'); Pending message = (none) → Information line 'Changes validated.Press F5 to save'; error line blank
- CCRM-BR-114: Update state = not fetched; Pending message = 'Card number not provided' → Information line 'Please enter Account and Card Number'; error line 'Card number not provided'
- CCRM-BR-116: change action = 'S'; first entry = no → Information line reads 'Details of selected card shown above'
- CCRM-BR-117: Entered name / status / month / year = JANE DOE / N / 11 / 2028; Original expiry day = 30; Update state = 'N' → Screen shows JANE DOE, N, 11, 2028 and day 30

## Decision tables

#### Card update decision by change state

| Change state | Key pressed | Card record locked | Stored record matches originally fetched values | Rewrite succeeds | Card update action | Rule |
|---|---|---|---|---|---|---|
| E (validation failed) | any | - | - | - | Save nothing; redisplay entered values for correction | CCRM-BR-104 |
| N (awaiting confirmation) | not PF5 | - | - | - | Save nothing; keep changes awaiting confirmation | CCRM-BR-107 |
| N (awaiting confirmation) | PF5 | no | - | - | Card not changed; 'Could not lock record for update'; 'Changes unsuccessful. Please try again' | CCRM-BR-108 |
| N (awaiting confirmation) | PF5 | yes | no | - | Flag 'Record changed by some one else. Please review'; refresh originals; skip update | CCRM-BR-110 |
| N (awaiting confirmation) | PF5 | yes | yes | yes | Rewrite card master record with new name, status, account and expiry date | CCRM-BR-111 |
| N (awaiting confirmation) | PF5 | yes | yes | no | 'Update of record failed'; 'Changes unsuccessful. Please try again' | CCRM-BR-112 |
| not recognised | any | - | - | - | 'UNEXPECTED DATA SCENARIO' (code '0001'); abend '9999' | CCRM-BR-113 |
| S (details shown, no change detected) | PF5 | - | - | - | **Gap:** No rule says what happens when PF5 is pressed while the card details are shown unchanged; R33 and R38 only describe the display. | |
| C, L or F (saved or failed) | any key, user not from the card list | - | - | - | **Gap:** R48 covers the return to the card list and R23 says a completed or failed save resets the search, but no rule states the full next step for a user who came from the menu. | |


## Design notes

- CCRM-BR-091: Model the edit as an explicit server-side state machine kept in the edit session. States: not fetched, details shown 'S', errors 'E', awaiting confirmation 'N', committed 'C', lock failed 'L', update failed 'F'. Each request that is not exit, first entry or a return from the card list reads the input, applies the transition and returns the screen.
- CCRM-BR-092: This is the same dispatch: route ordinary submissions to input processing. Completed or failed saves ('C', 'L', 'F') and first entries or PF12 returns from the card list go to their own handlers.
- CCRM-BR-093: Normalise the active status input: '*' or blank becomes 'not supplied'; otherwise the value is taken as the new status, before validation.
- CCRM-BR-094: Apply one input-normalisation step to name, status, expiry month and year: '*' or blank becomes 'not supplied', and anything else is the new value.
- CCRM-BR-095: Normalise the expiry year input: '*' or blank becomes 'not supplied'.
- CCRM-BR-096: Normalise the expiry month input: '*' or blank becomes 'not supplied'.
- CCRM-BR-097: Normalise the cardholder name input: '*' or blank becomes 'not supplied'.
- CCRM-BR-098: Build the new values from the current request only. Never merge them with the previous request's values. The expiry day is not taken from user input.
- CCRM-BR-099: Take the expiry day from the fetched snapshot on the server, not from a hidden form field, so a client can never change it.
- CCRM-BR-103: In the 'awaiting confirmation' and 'committed' states, skip field validation and treat the held values as valid.

## Open questions

- SME-109: On the card update screen, should the operator be allowed to change the card's expiry day? (Card operations business owner) On CCRM-BR-110, CCRM-BR-102, CCRM-BR-093, CCRM-BR-114, CCRM-BR-117, CCRM-BR-109, CCRM-BR-113, CCRM-BR-099, CCRM-BR-091, CCRM-BR-115, CCRM-BR-095, CCRM-BR-116, CCRM-BR-108, CCRM-BR-096, CCRM-BR-097, CCRM-BR-105, CCRM-BR-112, CCRM-BR-103.
- SME-110: When the card update process reaches a state it does not recognise, what should the operator see, what diagnostic details should be recorded, and how should the system recover? (Application architecture) On CCRM-BR-110, CCRM-BR-101, CCRM-BR-102, CCRM-BR-093, CCRM-BR-114, CCRM-BR-117, CCRM-BR-109, CCRM-BR-113, CCRM-BR-099, CCRM-BR-091, CCRM-BR-098, CCRM-BR-107, CCRM-BR-115, CCRM-BR-095, CCRM-BR-116, CCRM-BR-092, CCRM-BR-108, CCRM-BR-096, CCRM-BR-097, CCRM-BR-105, CCRM-BR-112, CCRM-BR-103.
- SME-111: When a card update finds that someone else changed the card in the meantime, should the screen show the newly stored values or the operator's own entries? Which message should take priority? (Card operations business owner) On CCRM-BR-110, CCRM-BR-102, CCRM-BR-093, CCRM-BR-114, CCRM-BR-117, CCRM-BR-109, CCRM-BR-113, CCRM-BR-099, CCRM-BR-091, CCRM-BR-115, CCRM-BR-095, CCRM-BR-116, CCRM-BR-108, CCRM-BR-096, CCRM-BR-097, CCRM-BR-105, CCRM-BR-112, CCRM-BR-103.
- SME-112: On the card update screen, a cardholder name made up only of zeros is treated as 'not entered'. Should it still be treated that way? (Card operations business analyst) On CCRM-BR-101, CCRM-BR-098, CCRM-BR-107, CCRM-BR-092, CCRM-BR-103.
- SME-113: Should the expiry day entered on the card update screen be validated, or is it meant to be carried through without any checks? (Card operations business analyst) On CCRM-BR-101, CCRM-BR-098, CCRM-BR-107, CCRM-BR-092, CCRM-BR-103.
- SME-114: On the card update screen, exactly which situations count as 'returning from or going to the card list' (which keys or originating screens)? (Application architecture) On CCRM-BR-101, CCRM-BR-098, CCRM-BR-107, CCRM-BR-092, CCRM-BR-103.
- SME-115: When a card is updated, should its CVV and account be kept from the existing card record? Today the update writes an uninitialised CVV and the account number the operator typed. (Card operations business owner) On CCRM-BR-111.
- DEF-008: Is this intended? The card's security code (CVV) is rewritten from a field the program never fills, so the stored CVV is replaced with blanks or zero. The account number written is the one the user typed as a search key, not the one already on the card record. (Subject-matter expert) On CCRM-BR-111, CCRM-BR-112.
- DEF-051: Confirm this is deliberate: Because the comparison ignores case, a change that only alters the case of the embossed name (e.g. 'John Smith' to 'JOHN SMITH') is reported as no change and cannot be saved. (Subject-matter expert) On CCRM-BR-100, CCRM-BR-103.
- DEF-140: Confirm this is deliberate: The final 'no information message' branch, which defaults to 'Please enter Account and Card Number', can never be reached because the earlier branches cover every state the program sets. (Subject-matter expert) On CCRM-BR-114.
- DEF-141: Is this intended? The decision branch for a committed update (state 'C': set show-details and clear account/card when there is no calling transaction) can never run, because the main dispatcher handles state 'C' (and 'L'/'F') first by resetting to a fresh search; the abend branch is likewise reachable only with a corrupted state value. (Subject-matter expert) On CCRM-BR-113.
- DEF-142: Confirm this is deliberate: The expiry day is kept from the old card while month and year may change, so the saved date can be invalid (for example day 31 with a 30-day month); the comment 'NOT ALLOWING USER TO CHANGE(FOR NOW)' shows keeping the day was deliberate. (Subject-matter expert) On CCRM-BR-099.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (37 in all).