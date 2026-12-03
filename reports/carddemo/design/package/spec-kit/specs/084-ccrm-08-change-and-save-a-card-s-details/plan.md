# Implementation plan: Change and save a card's details (CCRM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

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

## Data model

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

