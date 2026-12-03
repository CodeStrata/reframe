# Design: View card details (CCRM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Card operations users look up one card by account number and card number to see its embossed name, expiry month and year, and active status. The search must reject a missing or malformed account number (11 digits) or card number (16 digits) with a clear message. The card is found by card number alone; the account number is checked for format only.

Runs as online. Journeys: J10, J11.

## Screens and components

### Card details (S-CARD-DETAIL)

Look up a card by account and card number, or open it from the card list, and see its name on card, expiry date and status, with a new direct way to edit it. Tab order: account number, card number, Find card, details, Edit this card, Back to card list.

Prototype: `ui-reference/index.html#/S-CARD-DETAIL`. Replaces the legacy screens CCRDSLA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Card details | page | Opened from a card list row it looks the card up at once; opened from the navigation it shows the empty search and the prompt 'Please enter Account and Card Number' |  |  |  |
| Find a card | form | Account number and card number submitted together; the searched values stay in the fields (a zero value shows blank); '*' or blank counts as not supplied |  |  | CCRM-REQ-F-044, CCRM-REQ-F-053 |
| Account number | text | Account number, 11 digits; focused when the screen opens empty | Required. Blank, '*' or all zeros: 'Account number not provided'. Not an 11-digit number: 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. The field is marked invalid and focused; enter the 11-digit account number. |  | CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047 |
| Card number | text | Card number, 16 digits | Required. Blank, '*' or all zeros: 'Card number not provided'. Not a 16-digit number: 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'. The field is marked invalid; the summary shows the first failing message, account first; enter the 16-digit card number. |  | CCRM-REQ-F-048, CCRM-REQ-F-049, CCRM-REQ-F-050 |
| Find card | button | Checks both numbers, then looks the card up by its card number (the account number is not checked against the card) | Both blank, '*' or zero: 'No input received' and no lookup; enter the account number and card number. Card not on file: 'Did not find cards for this search condition', both fields marked invalid; check both numbers. |  | CCRM-REQ-F-051 |
| Status message | message | One message region (status for information, alert for errors) replacing the information and error lines: 'Please enter Account and Card Number' before a search, 'Displaying requested details' when found, the validation error otherwise; a read failure shows 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>' with Try again; an unexpected session state shows 'UNEXPECTED DATA SCENARIO' and offers to start again. |  |  | CCRM-REQ-F-054, CCRM-REQ-F-055 |
| Name on card | display | Embossed name on the card |  |  | CCRM-REQ-F-052 |
| Expiry date | display | Expiry month and 4-digit year as MM/YYYY; the day is not shown |  |  | CCRM-REQ-F-052 |
| Status | display | Active or Inactive (stored Y/N), as text with an icon, not colour alone |  |  | CCRM-REQ-F-052 |

Also in its journeys, with nothing of this capability: Credit cards (S-CARD-LIST).

## Data models

#### CSMSG02Y

File record of COCRDSLC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters |  |  |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters |  |  |  |
| ABEND-REASON |  | X(50) | text, 50 characters |  |  |  |
| ABEND-MSG |  | X(72) | text, 72 characters |  |  |  |

#### CVACT02Y

File record of COCRDSLC. Source: `app/cpy/CVACT02Y.cpy`.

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

- COCOM01Y (working storage of COCRDSLC): see data-contracts.md.
- COTTL01Y (working storage of COCRDSLC): see data-contracts.md.
- CSDAT01Y (working storage of COCRDSLC): see data-contracts.md.
- CSMSG01Y (working storage of COCRDSLC): see data-contracts.md.
- CSSTRPFY (working storage of COCRDSLC): see data-contracts.md.
- CSUSR01Y (working storage of COCRDSLC): see data-contracts.md.
- CVCRD01Y (working storage of COCRDSLC): see data-contracts.md.
- CVCUS01Y (working storage of COCRDSLC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CCRM-BR-048 | Treat asterisk or blank as not supplied | business rule | WHEN the operator submits the card detail screen with the account number or the card number entered as '*' or left blank, THE Card Detail Inquiry SHALL treat that search criterion as not supplied, and otherwise take the entered value for validation. | high | app/cbl/COCRDSLC.cbl:608-627, app/cbl/COCRDSLC.cbl:647-679, app/cbl/COCRDSLC.cbl:134-140, app/cbl/COCRDSLC.cbl:533-545 |
| CCRM-BR-049 | Reject missing account number | business rule | WHEN the account number on a submitted card detail screen is not supplied or is all zeros, THE Card Detail Inquiry SHALL reject the search, show the message 'Account number not provided' if no earlier message was set, clear the remembered account number to 0, and redisplay the account field as '*' in red. | high | app/cbl/COCRDSLC.cbl:608-627, app/cbl/COCRDSLC.cbl:647-679, app/cbl/COCRDSLC.cbl:134-140, app/cbl/COCRDSLC.cbl:533-545 |
| CCRM-BR-050 | Reject non-numeric account number | business rule | WHEN the account number on a submitted card detail screen is supplied but is not entirely digits, THE Card Detail Inquiry SHALL reject the search, show the message 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' if no earlier message was set, clear the remembered account number to 0, and show the account field in red. | high | app/cbl/COCRDSLC.cbl:608-627, app/cbl/COCRDSLC.cbl:647-679, app/cbl/COCRDSLC.cbl:134-140, app/cbl/COCRDSLC.cbl:533-545 |
| CCRM-BR-051 | Accept valid account number | business rule | WHEN the account number on a submitted card detail screen is an 11-digit number other than all zeros, THE Card Detail Inquiry SHALL accept it as the account to search on and remember it for the session (CDEMO-ACCT-ID). | high | app/cbl/COCRDSLC.cbl:608-627, app/cbl/COCRDSLC.cbl:647-679, app/cbl/COCRDSLC.cbl:134-140, app/cbl/COCRDSLC.cbl:533-545 |
| CCRM-BR-052 | Reject missing card number | business rule | WHEN the user submits the card detail screen and the card number is blank, '*', or all zeros, THE card detail screen SHALL treat the card number as not provided: reject the search, store the card number as 0, show '*' in red in the card field and give the message 'Card number not provided' unless an account message is already set. | high | app/cbl/COCRDSLC.cbl:622-627, app/cbl/COCRDSLC.cbl:685-720, app/cbl/COCRDSLC.cbl:134-141, app/cbl/COCRDSLC.cbl:537-551 |
| CCRM-BR-053 | Reject non-numeric card number | business rule | WHEN the user submits a card number that is not a 16-digit number, THE card detail screen SHALL reject the search, store the card number as 0, show the card field in red and give the message 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless an account message is already set. | high | app/cbl/COCRDSLC.cbl:622-627, app/cbl/COCRDSLC.cbl:685-720, app/cbl/COCRDSLC.cbl:134-141, app/cbl/COCRDSLC.cbl:537-551 |
| CCRM-BR-054 | Accept valid card number | business rule | WHEN the user submits a card number that is a non-zero 16-digit number, THE card detail screen SHALL accept it as the card to look up and keep it for the session (CDEMO-CARD-NUM). | high | app/cbl/COCRDSLC.cbl:622-627, app/cbl/COCRDSLC.cbl:685-720, app/cbl/COCRDSLC.cbl:134-141, app/cbl/COCRDSLC.cbl:537-551 |
| CCRM-BR-055 | Look up card by card number | business rule | WHEN a card lookup runs, THE card detail screen SHALL read the card file (CARDDAT) by the card number alone, without checking that the card belongs to the account number entered. | high | app/cbl/COCRDSLC.cbl:736-773, app/cbl/COCRDSLC.cbl:97-121, app/cbl/COCRDSLC.cbl:126-130, app/cbl/COCRDSLC.cbl:151-154 |
| CCRM-BR-056 | Show search criteria and found card | formatting | WHEN the card was found, THE card detail screen SHALL show the card's embossed name, the expiry month and the 4-digit expiry year taken from its expiry date, and the active status; the expiry day is not shown. | high | app/cbl/COCRDSLC.cbl:457-496, app/cbl/COCRDSLC.cbl:84-92, app/cbl/COCRDSLC.cbl:126-132, app/bms/COCRDSL.bms:126-136 |
| CCRM-BR-057 | Show search criteria and found card | formatting | WHEN the screen is shown during a session, THE card detail screen SHALL show the account and card numbers being searched, leaving a field blank when its number is 0. | high | app/cbl/COCRDSLC.cbl:457-496, app/cbl/COCRDSLC.cbl:84-92, app/cbl/COCRDSLC.cbl:126-132, app/bms/COCRDSL.bms:126-136 |
| CCRM-BR-058 | Set information and error messages | formatting | WHEN the card detail screen is shown and no information message has been set, THE Card Detail Inquiry SHALL show the information message 'Please enter Account and Card Number'. | medium | app/cbl/COCRDSLC.cbl:125-141, app/cbl/COCRDSLC.cbl:489-497, app/cbl/COCRDSLC.cbl:754 |
| CCRM-BR-059 | Show search criteria and found card | formatting | WHEN the transaction starts without session data, or no other information message is set, THE card detail screen SHALL show the information message 'Please enter Account and Card Number'. | high | app/cbl/COCRDSLC.cbl:457-496, app/cbl/COCRDSLC.cbl:84-92, app/cbl/COCRDSLC.cbl:126-132, app/bms/COCRDSL.bms:126-136 |
| CCRM-BR-060 | Set information and error messages | formatting | THE Card Detail Inquiry SHALL show the current error message, if any, in the error line of the card detail screen and the information message in the information line. | medium | app/cbl/COCRDSLC.cbl:125-141, app/cbl/COCRDSLC.cbl:489-497, app/cbl/COCRDSLC.cbl:754 |

### Worked examples

- CCRM-BR-048: Account number entered = '*' → The account number is treated as not supplied.
- CCRM-BR-048: Card number entered = (blank) → The card number is treated as not supplied.
- CCRM-BR-048: Account number entered = 00000012345 → The value is passed on to the account number checks.
- CCRM-BR-049: Account number entered = 00000000000; Card number entered = 4111111111111111 → Search rejected with 'Account number not provided'; the account field shows '*' in red.
- CCRM-BR-049: Account number entered = (blank); Card number entered = 4111111111111111 → Search rejected with 'Account number not provided'; the remembered account number becomes 0.
- CCRM-BR-050: Account number entered = 1234ABC → Search rejected with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'; account field red.
- CCRM-BR-050: Account number entered = 12345 → Search rejected with the same message, because the unfilled positions are not digits.
- CCRM-BR-051: Account number entered = 00000012345 → The account number is accepted and used for the card lookup.
- CCRM-BR-052: Account number = 00000000001; Card number = (blank) → No card is looked up; the card field shows '*' in red and the message is 'Card number not provided'.
- CCRM-BR-052: Account number = 00000000001; Card number = 0000000000000000 → Treated as not provided: 'Card number not provided', card field '*' in red.
- CCRM-BR-052: Account number = (blank); Card number = (blank) → The card message is not set because the account message 'Account number not provided' was set first (it is then replaced by 'No input received').
- CCRM-BR-053: Account number = 00000000001; Card number = 4111-1111 → No card is looked up; card field in red; message 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'.
- CCRM-BR-053: Account number = ABC; Card number = 4111-1111 → Both fields are rejected; the account message 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' is shown, not the card message.
- CCRM-BR-054: Account number = 00000000001; Card number = 4111111111111111 → The card number is accepted and, with a valid account, the card is looked up.
- CCRM-BR-055: Account number = 00000000001; Card number = 4111111111111111 (belongs to account 00000000099) → The card is found and its details are shown, even though it belongs to another account.
- CCRM-BR-056: Embossed name = JOHN DOE; Expiry date = 2027-09-30; Active status = Y → Screen shows name JOHN DOE, expiry month 09, expiry year 2027, status Y.
- CCRM-BR-057: Account number = 00000000001; Card number = 0 → The account field shows 00000000001 and the card field is blank.
- CCRM-BR-058: Entry = first display from the menu → Information line reads 'Please enter Account and Card Number'.
- CCRM-BR-058: Card lookup = card found → Information line reads ' Displaying requested details' instead.
- CCRM-BR-059: Session data = none (transaction CCDL started directly) → Screen shows 'Please enter Account and Card Number'.
- CCRM-BR-059: Card number = 4999999999999999 (not on file) → The information line also shows 'Please enter Account and Card Number', beside the error message.
- CCRM-BR-060: Account number entered = blank → Error line shows 'Account number not provided'.

## Decision tables

#### Account number on the card detail screen

| Account number entry | Card detail behaviour | Rule |
|---|---|---|
| Blank, '*' or all zeros | Reject search, 'Account number not provided' if no earlier message, account set to 0, field shown as '*' in red | CCRM-BR-049 |
| Supplied but not entirely digits | Reject search, 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' if no earlier message, account set to 0, field in red | CCRM-BR-050 |
| 11-digit number other than all zeros | Accept as the account to search on and remember it for the session | CCRM-BR-051 |
| All digits but fewer than 11 digits | **Gap:** No rule says whether a shorter all-digit account number is accepted or rejected. | |

#### Card number on the card detail screen

| Card number entry | Card detail behaviour | Rule |
|---|---|---|
| Blank, '*' or all zeros | Reject search, card number stored as 0, '*' in red, 'Card number not provided' unless an account message is already set | CCRM-BR-052 |
| Not a 16-digit number | Reject search, card number stored as 0, field in red, 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless an account message is already set | CCRM-BR-053 |
| Non-zero 16-digit number | Accept as the card to look up and keep it for the session | CCRM-BR-054 |


## Design notes

None.

## Open questions

- SME-106: Today a card's details are shown when its card number is found, even if the card does not belong to the account number that was entered. Must the system check that the card belongs to the entered account before showing it? (Security and access control) On CCRM-BR-060, CCRM-BR-059, CCRM-BR-048, CCRM-BR-049, CCRM-BR-050, CCRM-BR-051, CCRM-BR-052, CCRM-BR-053, CCRM-BR-054, CCRM-BR-055.
- SME-107: On the card detail screen, when reading the card data fails for a reason other than 'not found', what message should the operator see and what should happen next? (Application architecture) On CCRM-BR-060, CCRM-BR-059, CCRM-BR-048, CCRM-BR-049, CCRM-BR-050, CCRM-BR-051, CCRM-BR-052, CCRM-BR-053, CCRM-BR-054, CCRM-BR-055.
- DEF-049: Is this intended? The lookup ignores the account number entered, so a card that belongs to another account is displayed, even though the paragraph name and the 'not found' message treat the search as an account-and-card combination. (Subject-matter expert) On CCRM-BR-055.
- DEF-147: Is this intended? Because a blank information message is always replaced by the prompt, the later check that dims the information line when no message is present (1300-SETUP-SCREEN-ATTRS) can never take effect. (Subject-matter expert) On CCRM-BR-060.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (22 in all).