# Look up an account's pending authorizations (CADFM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Card Authorization Decision and Fraud Management · runs as online · risk high

## Introduction

Lets a customer service representative enter an account and see its customer details, credit and cash limits and pending-authorization totals, with the first page of its pending authorizations. It must never show details for an account id that is blank or not numeric, and must say plainly when the account, its card link or its customer cannot be found or read.

**User story:** As a customer service representative, I want to enter an account and see its customer details, limits and pending-authorization totals, so that I can review the account's authorization activity.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C11-N-01**: The system shall open the pending authorization view on the account passed by the calling screen when it is numeric, and blank otherwise. (restates CADFM-REQ-F-074)
- **CADFM-C11-N-02**: The system shall require an account id, showing 'Please enter Acct Id...' when it is blank and 'Acct Id must be Numeric ...' when it is not all digits. (restates CADFM-REQ-F-075, CADFM-REQ-F-076)
- **CADFM-C11-N-03**: The system shall show, for an entered account, the customer id and name, two address lines, phone number, credit limit and cash limit, and keep that account as the one being viewed. (restates CADFM-REQ-F-077, CADFM-REQ-F-078, CADFM-REQ-F-079)
- **CADFM-C11-N-04**: The system shall tell the user when the account has no card link, the account does not exist or the customer does not exist, naming the account or customer and the response and reason codes. (restates CADFM-REQ-F-080, CADFM-REQ-F-081)
- **CADFM-C11-N-05**: The system shall tell the user of a system error, with the response and reason codes, and list no pending authorizations when the account's card link, account or customer cannot be read. (restates CADFM-REQ-F-082)
- **CADFM-C11-N-06**: The system shall show the account's pending approved and declined counts and amounts and its credit and cash balances, as zero when it has no pending authorizations, and list its first page of pending authorizations when it has some. (restates CADFM-REQ-F-077, CADFM-REQ-F-083, CADFM-REQ-F-084, CADFM-REQ-F-085)
- **CADFM-C11-N-07**: The system shall let the user return to the main menu from the pending authorization view, and show 'Invalid key pressed. Please see below...' for any action it does not offer. (restates CADFM-REQ-F-086, CADFM-REQ-F-087)

## Requirements

### Requirement 1: CADFM-REQ-F-074 (legacy interaction)

**Business need (CADFM-C11-N-01):** The system shall open the pending authorization view on the account passed by the calling screen when it is numeric, and blank otherwise.

**As built today:** When the list is opened from another screen for the first time, the system shall use the account number passed by the caller when it is numeric (otherwise leave the account blank), gather the account and authorization details, and display the screen cleared.

#### Acceptance criteria

1. When the list is opened from another screen for the first time, the system shall use the account number passed by the caller when it is numeric (otherwise leave the account blank), gather the account and authorization details, and display the screen cleared. (rules CADFM-BR-072)

### Requirement 2: CADFM-REQ-F-075 (business rule)

**Business need (CADFM-C11-N-02):** The system shall require an account id, showing 'Please enter Acct Id...' when it is blank and 'Acct Id must be Numeric ...' when it is not all digits.

**As built today:** If the user presses Enter with the Account ID blank, then the system shall show 'Please enter Acct Id...', flag an error, clear the account being viewed and place the cursor on the Account ID field.

#### Acceptance criteria

1. If the user presses Enter with the Account ID blank, then the system shall show 'Please enter Acct Id...', flag an error, clear the account being viewed and place the cursor on the Account ID field. (rules CADFM-BR-073)
2. GIVEN Key pressed: Enter; Account ID: (blank) WHEN the Pending Authorization summary screen processes these inputs THEN Message 'Please enter Acct Id...' is shown, the Account ID field is shown blank and no account or authorization details are loaded (CADFM-C11-AC-01; CADFM-BR-073) *Legacy interaction: Enter, enter, clear, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: CADFM-REQ-F-076 (business rule)

**Business need (CADFM-C11-N-02):** The system shall require an account id, showing 'Please enter Acct Id...' when it is blank and 'Acct Id must be Numeric ...' when it is not all digits.

**As built today:** If the user presses Enter with an Account ID that is not all digits, then the system shall show 'Acct Id must be Numeric ...', flag an error, clear the account being viewed and place the cursor on the Account ID field.

#### Acceptance criteria

1. If the user presses Enter with an Account ID that is not all digits, then the system shall show 'Acct Id must be Numeric ...', flag an error, clear the account being viewed and place the cursor on the Account ID field. (rules CADFM-BR-074)
2. GIVEN Key pressed: Enter; Account ID: 12A45678901 WHEN the Pending Authorization summary screen processes these inputs THEN Message 'Acct Id must be Numeric ...' is shown and the Account ID field is redisplayed blank (CADFM-C11-AC-02; CADFM-BR-074) *Legacy interaction: Enter, clear, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: CADFM-REQ-F-077 (business rule)

**Business need (CADFM-C11-N-03, CADFM-C11-N-06):** The system shall show, for an entered account, the customer id and name, two address lines, phone number, credit limit and cash limit, and keep that account as the one being viewed. The system shall show the account's pending approved and declined counts and amounts and its credit and cash balances, as zero when it has no pending authorizations, and list its first page of pending authorizations when it has some.

**As built today:** When the user presses Enter with a numeric Account ID, the system shall keep it as the current account for the session, load that account's details and its first page of pending authorizations, and redisplay the screen showing the account number.

#### Acceptance criteria

1. When the user presses Enter with a numeric Account ID, the system shall keep it as the current account for the session, load that account's details and its first page of pending authorizations, and redisplay the screen showing the account number. (rules CADFM-BR-075, CADFM-BR-076)
2. GIVEN Key pressed: Enter; Account ID: 00000000011 WHEN the Pending Authorization summary screen processes these inputs THEN Account 00000000011 is kept for the session, its details and first five pending authorizations are shown, and the Account ID field shows 00000000011 (CADFM-C11-AC-03; CADFM-BR-075) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Account number: 00000000011; Row 3 selection: S; Row 4 selection: S WHEN the Pending Authorization List processes these inputs THEN Row 3's selection code and authorization key are kept; row 4 is ignored (CADFM-C11-AC-04; CADFM-BR-076) *Legacy interaction: Enter, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN Account number: 00000000011; Row selections: all blank WHEN the Pending Authorization List processes these inputs THEN No selection is kept; the list for the account is shown (CADFM-C11-AC-05; CADFM-BR-076) *Legacy interaction: Enter, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: CADFM-REQ-F-078 (business rule)

**Business need (CADFM-C11-N-03):** The system shall show, for an entered account, the customer id and name, two address lines, phone number, credit limit and cash limit, and keep that account as the one being viewed.

**As built today:** When an account number is present for the inquiry, the system shall find the account's card cross-reference by account number, read the account master by the cross-reference account and the customer master by the cross-reference customer, clear the five list rows and restart at page 0.

#### Acceptance criteria

1. When an account number is present for the inquiry, the system shall find the account's card cross-reference by account number, read the account master by the cross-reference account and the customer master by the cross-reference customer, clear the five list rows and restart at page 0. (rules CADFM-BR-077, CADFM-BR-078)
2. GIVEN Account ID: 00000000011; Cross-reference: exists with customer 000000011 WHEN the Pending Authorization summary screen processes these inputs THEN Account limits and customer name and address for customer 000000011 are shown (CADFM-C11-AC-06; CADFM-BR-077)
3. GIVEN Account number: 00000000011; Pending summary: exists, 12 authorizations WHEN the Pending Authorization Inquiry processes these inputs THEN Account and customer details are shown and page 1 of the authorizations is listed (CADFM-C11-AC-07; CADFM-BR-078) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN Account number: 00000000022; Pending summary: none WHEN the Pending Authorization Inquiry processes these inputs THEN Account details are shown with zero counts and an empty list (CADFM-C11-AC-08; CADFM-BR-078) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: CADFM-REQ-F-079 (formatting)

**Business need (CADFM-C11-N-03):** The system shall show, for an entered account, the customer id and name, two address lines, phone number, credit limit and cash limit, and keep that account as the one being viewed.

**As built today:** When account details are gathered, the system shall show the customer id, customer name, two address lines, phone number, credit limit and cash limit.

#### Acceptance criteria

1. When account details are gathered, the system shall show the customer id, customer name, two address lines, phone number, credit limit and cash limit. (rules CADFM-BR-079)
2. GIVEN Account id: 00000000011; Account credit limit: 5000.00; Account cash limit: 1500.00 WHEN the Pending Authorization View processes these inputs THEN The screen shows the customer id, name, address lines and phone, credit limit 5000.00 and cash limit 1500.00 (CADFM-C11-AC-09; CADFM-BR-079)

### Requirement 7: CADFM-REQ-F-080 (business rule)

**Business need (CADFM-C11-N-04):** The system shall tell the user when the account has no card link, the account does not exist or the customer does not exist, naming the account or customer and the response and reason codes.

**As built today:** If no card cross-reference exists for the entered account, then the system shall show 'Account:<account> not found in XREF file. Resp:<code> Reas:<code>' with the cursor on the Account ID field.

#### Acceptance criteria

1. If no card cross-reference exists for the entered account, then the system shall show 'Account:<account> not found in XREF file. Resp:<code> Reas:<code>' with the cursor on the Account ID field. (rules CADFM-BR-080)
2. GIVEN the user enters Account ID 00000000099 and no card cross-reference exists for it WHEN the user presses Enter THEN 'Account:00000000099 not found in XREF file. Resp:<code> Reas:<code>' is shown with the response and reason codes, and the cursor is on the Account ID field (CADFM-C11-AC-14; CADFM-BR-080)

### Requirement 8: CADFM-REQ-F-081 (business rule)

**Business need (CADFM-C11-N-04):** The system shall tell the user when the account has no card link, the account does not exist or the customer does not exist, naming the account or customer and the response and reason codes.

**As built today:** If the account master or customer master record is not found, then the system shall show 'Account:<account> not found in ACCT file. Resp:<code> Reas:<code>' or 'Customer:<customer> not found in CUST file. Resp:<code> Reas:<code>' respectively.

#### Acceptance criteria

1. If the account master or customer master record is not found, then the system shall show 'Account:<account> not found in ACCT file. Resp:<code> Reas:<code>' or 'Customer:<customer> not found in CUST file. Resp:<code> Reas:<code>' respectively. (rules CADFM-BR-081)
2. GIVEN the user enters Account ID 00000000011, its card cross-reference exists but no account master record exists for it WHEN the user presses Enter THEN 'Account:00000000011 not found in ACCT file. Resp:<code> Reas:<code>' is shown with the response and reason codes (CADFM-C11-AC-15; CADFM-BR-081)
3. GIVEN the user enters Account ID 00000000011, its card cross-reference names customer 000000011 and no customer master record exists for it WHEN the user presses Enter THEN 'Customer:000000011 not found in CUST file. Resp:<code> Reas:<code>' is shown with the response and reason codes (CADFM-C11-AC-16; CADFM-BR-081)

### Requirement 9: CADFM-REQ-F-082 (error handling)

**Business need (CADFM-C11-N-05):** The system shall tell the user of a system error, with the response and reason codes, and list no pending authorizations when the account's card link, account or customer cannot be read.

**As built today:** If reading the cross-reference, account master or customer master fails for any reason other than not found, then the system shall flag an error, show 'Account:<key> System error while reading XREF file.', '... ACCT file.' or 'Customer:<key> System error while reading CUST file.' with the response and reason codes, and not list pending authorizations.

#### Acceptance criteria

1. If reading the cross-reference, account master or customer master fails for any reason other than not found, then the system shall flag an error, show 'Account:<key> System error while reading XREF file.', '... ACCT file.' or 'Customer:<key> System error while reading CUST file.' with the response and reason codes, and not list pending authorizations. (rules CADFM-BR-082)
2. GIVEN the user enters Account ID 00000000011 and reading its card cross-reference fails for a reason other than not found WHEN the user presses Enter THEN an error is flagged, 'Account:00000000011 System error while reading XREF file.' is shown with the response and reason codes, and no pending authorizations are listed (CADFM-C11-AC-17; CADFM-BR-082)
3. GIVEN the user enters Account ID 00000000011 and reading the customer master for customer 000000011 fails for a reason other than not found WHEN the user presses Enter THEN an error is flagged, 'Customer:000000011 System error while reading CUST file.' is shown with the response and reason codes, and no pending authorizations are listed (CADFM-C11-AC-18; CADFM-BR-082)

### Requirement 10: CADFM-REQ-F-083 (design note)

**Business need (CADFM-C11-N-06):** The system shall show the account's pending approved and declined counts and amounts and its credit and cash balances, as zero when it has no pending authorizations, and list its first page of pending authorizations when it has some.

**As built today:** When account details are gathered, the system shall read the account's pending-authorization summary by account id, treating it as found when the read succeeds and as not found when no summary exists, and load the first page of authorizations only when a summary exists.

#### Acceptance criteria

1. When account details are gathered, the system shall read the account's pending-authorization summary by account id, treating it as found when the read succeeds and as not found when no summary exists, and load the first page of authorizations only when a summary exists. (rules CADFM-BR-083, CADFM-BR-078)
2. GIVEN Account number: 00000000011; Pending summary: exists, 12 authorizations WHEN the Pending Authorization Inquiry processes these inputs THEN Account and customer details are shown and page 1 of the authorizations is listed (CADFM-C11-AC-07; CADFM-BR-078) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Account number: 00000000022; Pending summary: none WHEN the Pending Authorization Inquiry processes these inputs THEN Account details are shown with zero counts and an empty list (CADFM-C11-AC-08; CADFM-BR-078) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN Account id: 00000000011; Summary record: exists WHEN the Pending Authorization View processes these inputs THEN The summary is marked found ('Y') and its totals are used (CADFM-C11-AC-10; CADFM-BR-083)
5. GIVEN Account id: 00000000022; Summary record: none (status 'GE') WHEN the Pending Authorization View processes these inputs THEN The summary is marked not found ('N') (CADFM-C11-AC-11; CADFM-BR-083)

### Requirement 11: CADFM-REQ-F-084 (formatting)

**Business need (CADFM-C11-N-06):** The system shall show the account's pending approved and declined counts and amounts and its credit and cash balances, as zero when it has no pending authorizations, and list its first page of pending authorizations when it has some.

**As built today:** When the pending-authorization summary is found, the system shall show its approved count, declined count, approved amount, declined amount, credit balance and cash balance.

#### Acceptance criteria

1. When the pending-authorization summary is found, the system shall show its approved count, declined count, approved amount, declined amount, credit balance and cash balance. (rules CADFM-BR-084)
2. GIVEN Approved count / amount: 3 / 250.00; Declined count / amount: 1 / 80.00; Credit balance / cash balance: 1200.00 / 100.00 WHEN the Pending Authorization View processes these inputs THEN The screen shows approved 003 for 250.00, declined 001 for 80.00, credit balance 1200.00 and cash balance 100.00 (CADFM-C11-AC-12; CADFM-BR-084)

### Requirement 12: CADFM-REQ-F-085 (formatting)

**Business need (CADFM-C11-N-06):** The system shall show the account's pending approved and declined counts and amounts and its credit and cash balances, as zero when it has no pending authorizations, and list its first page of pending authorizations when it has some.

**As built today:** When no pending-authorization summary exists for the account, the system shall show zero for the approved and declined counts and amounts and for the credit and cash balances.

#### Acceptance criteria

1. When no pending-authorization summary exists for the account, the system shall show zero for the approved and declined counts and amounts and for the credit and cash balances. (rules CADFM-BR-085)
2. GIVEN Account id: 00000000022; Summary record: none WHEN the Pending Authorization View processes these inputs THEN All six summary fields show 0 (CADFM-C11-AC-13; CADFM-BR-085)

### Requirement 13: CADFM-REQ-F-086 (legacy interaction)

**Business need (CADFM-C11-N-07):** The system shall let the user return to the main menu from the pending authorization view, and show 'Invalid key pressed. Please see below...' for any action it does not offer.

**As built today:** When the user presses PF3 on the pending authorization list, the system shall transfer to the main menu (COMEN01C), recording that it came from program COPAUS0C, transaction CPVS.

#### Acceptance criteria

1. When the user presses PF3 on the pending authorization list, the system shall transfer to the main menu (COMEN01C), recording that it came from program COPAUS0C, transaction CPVS. (rules CADFM-BR-086)

### Requirement 14: CADFM-REQ-F-087 (legacy interaction)

**Business need (CADFM-C11-N-07):** The system shall let the user return to the main menu from the pending authorization view, and show 'Invalid key pressed. Please see below...' for any action it does not offer.

**As built today:** If the user presses a key other than Enter, PF3, PF7 or PF8, then the system shall show 'Invalid key pressed. Please see below...' with the cursor on the account number and redisplay the screen.

#### Acceptance criteria

1. If the user presses a key other than Enter, PF3, PF7 or PF8, then the system shall show 'Invalid key pressed. Please see below...' with the cursor on the account number and redisplay the screen. (rules CADFM-BR-087)

## Screens and components

### Pending authorizations (S-AUTH-LIST)

Look up an account and see its customer details, limits, pending-authorization totals and a paged table of its pending authorizations; open any authorization from its row.

Prototype: `ui-reference/index.html#/S-AUTH-LIST`. Replaces the legacy screens COPAU0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Find account | form | Account ID search submitted with Enter; prefilled with the account passed from the calling screen when numeric |  |  | CADFM-REQ-F-074, CADFM-REQ-F-077 |
| Account ID | search | Account ID (up to 11 digits); kept as the current account for the session | Required: 'Please enter Acct Id...'. Digits only: 'Acct Id must be Numeric ...'. Must exist: 'Account:<account> not found in XREF file.', 'Account:<account> not found in ACCT file.' or 'Customer:<customer> not found in CUST file.' Errors appear under the field, focus returns to it and the previous account's details are cleared. |  | CADFM-REQ-F-075, CADFM-REQ-F-076, CADFM-REQ-F-078, CADFM-REQ-F-080, CADFM-REQ-F-081 |
| Find | button | Loads the account's details, totals and first page of authorizations |  |  | CADFM-REQ-F-077, CADFM-REQ-F-078 |
| Status message | message | Live region for errors and notices: lookup errors, system read errors, and the unsupported-key notice | Unsupported key (anything other than Enter, Main menu, Previous page or Next page): 'Invalid key pressed. Please see below...' with focus returned to Account ID and the screen redisplayed. System errors: 'Account:<key> System error while reading XREF file.' (or ACCT / CUST file) with the response and reason codes. |  | CADFM-REQ-F-082, CADFM-REQ-F-087 |
| Customer ID | display | Customer id |  |  | CADFM-REQ-F-079 |
| Customer name | display | Customer name |  |  | CADFM-REQ-F-079 |
| Address | display | Address lines 1 and 2 |  |  | CADFM-REQ-F-079 |
| Phone | display | Phone number |  |  | CADFM-REQ-F-079 |
| Credit limit | display | Credit limit, formatted currency |  |  | CADFM-REQ-F-079 |
| Cash limit | display | Cash limit, formatted currency |  |  | CADFM-REQ-F-079 |
| Credit balance | display | Pending-authorization credit balance; 0 when no summary exists |  |  | CADFM-REQ-F-083, CADFM-REQ-F-084, CADFM-REQ-F-085 |
| Cash balance | display | Pending-authorization cash balance; 0 when no summary exists |  |  | CADFM-REQ-F-083, CADFM-REQ-F-084, CADFM-REQ-F-085 |
| Approved | display | Approved count and approved amount; 0 when no summary exists |  |  | CADFM-REQ-F-084, CADFM-REQ-F-085 |
| Declined | display | Declined count and declined amount; 0 when no summary exists |  |  | CADFM-REQ-F-084, CADFM-REQ-F-085 |
| View details | link | Row action on each authorization opening its details; replaces typing 'S' in a selection column | Only a row that holds an authorization can be opened; the legacy 'Invalid selection. Valid value is S' cannot occur because there is no selection code to type. | S-AUTH-DETAIL |  |

Also in its journeys, with nothing of this capability: Authorization details (S-AUTH-DETAIL).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CADFM-BR-072 Prefill account from calling function: session plumbing.
- CADFM-BR-086 Screen navigation keys: an exit key.
- CADFM-BR-087 Reject unsupported key: an unsupported key, a paging key.

## Data models

#### CVACT01Y

File record of COPAUS0C. Source: `app/cpy/CVACT01Y.cpy`.

Record `ACCOUNT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| ACCT-ACTIVE-STATUS |  | X(01) | text, 1 character |  |  |  |
| ACCT-CURR-BAL |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CASH-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-OPEN-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-EXPIRAION-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-REISSUE-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-CURR-CYC-CREDIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CURR-CYC-DEBIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-ADDR-ZIP |  | X(10) | text, 10 characters |  |  |  |
| ACCT-GROUP-ID |  | X(10) | text, 10 characters |  |  |  |
| FILLER |  | X(178) | text, 178 characters |  |  |  |

#### CVACT03Y

File record of COPAUS0C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| FILLER |  | X(14) | text, 14 characters |  |  |  |

#### CVCUS01Y

File record of COPAUS0C. Source: `app/cpy/CVCUS01Y.cpy`.

Record `CUSTOMER-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| CUST-FIRST-NAME |  | X(25) | text, 25 characters |  |  |  |
| CUST-MIDDLE-NAME |  | X(25) | text, 25 characters |  |  |  |
| CUST-LAST-NAME |  | X(25) | text, 25 characters |  |  |  |
| CUST-ADDR-LINE-1 |  | X(50) | text, 50 characters |  |  |  |
| CUST-ADDR-LINE-2 |  | X(50) | text, 50 characters |  |  |  |
| CUST-ADDR-LINE-3 |  | X(50) | text, 50 characters |  |  |  |
| CUST-ADDR-STATE-CD |  | X(02) | text, 2 characters |  |  |  |
| CUST-ADDR-COUNTRY-CD |  | X(03) | text, 3 characters |  |  |  |
| CUST-ADDR-ZIP |  | X(10) | text, 10 characters |  |  |  |
| CUST-PHONE-NUM-1 |  | X(15) | text, 15 characters |  |  |  |
| CUST-PHONE-NUM-2 |  | X(15) | text, 15 characters |  |  |  |
| CUST-SSN |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| CUST-GOVT-ISSUED-ID |  | X(20) | text, 20 characters |  |  |  |
| CUST-DOB-YYYY-MM-DD |  | X(10) | text, 10 characters |  |  |  |
| CUST-EFT-ACCOUNT-ID |  | X(10) | text, 10 characters |  |  |  |
| CUST-PRI-CARD-HOLDER-IND |  | X(01) | text, 1 character |  |  |  |
| CUST-FICO-CREDIT-SCORE |  | 9(03) | unsigned integer, 3 digits (zoned decimal) |  |  |  |
| FILLER |  | X(168) | text, 168 characters |  |  |  |

- CIPAUDTY (working storage of COPAUS0C): see data-contracts.md.
- CIPAUSMY (working storage of COPAUS0C): see data-contracts.md.
- COCOM01Y (working storage of COPAUS0C): see data-contracts.md.
- COTTL01Y (working storage of COPAUS0C): see data-contracts.md.
- CSDAT01Y (working storage of COPAUS0C): see data-contracts.md.
- CSMSG01Y (working storage of COPAUS0C): see data-contracts.md.
- CSMSG02Y (working storage of COPAUS0C): see data-contracts.md.
- CVACT02Y (working storage of COPAUS0C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CADFM-BR-072 | Prefill account from calling function | legacy interaction | WHEN the list is opened from another screen for the first time (not a re-entry), THE Pending Authorization List Screen SHALL use the account number passed by the caller when it is numeric (otherwise leave the account blank), gather the account and authorization details, and display the screen cleared. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:199-219, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:342-358 |
| CADFM-BR-073 | Require account number entry | business rule | WHEN the user presses Enter on the Pending Authorization summary screen with the Account ID blank, THE Pending Authorization summary screen SHALL show 'Please enter Acct Id...', flag an error, clear the account being viewed and place the cursor on the Account ID field. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:221-234, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:261-337, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:342-358, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:254-257 |
| CADFM-BR-074 | Require numeric account number | business rule | WHEN the user presses Enter with an Account ID that is not all digits, THE Pending Authorization summary screen SHALL show 'Acct Id must be Numeric ...', flag an error, clear the account being viewed and place the cursor on the Account ID field. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:221-234, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:261-337, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:342-358, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:254-257 |
| CADFM-BR-075 | Process entered account on Enter | business rule | WHEN the user presses Enter with a numeric Account ID, THE Pending Authorization summary screen SHALL keep it as the current account for the session (CDEMO-ACCT-ID), load that account's details and its first page of pending authorizations, and redisplay the screen showing the account number. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:221-234, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:261-337, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:342-358, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:254-257 |
| CADFM-BR-076 | Capture selected authorization row | business rule | WHEN the user presses Enter with a numeric account number, THE Pending Authorization List SHALL keep that account number and take the selection code and authorization key of the first of rows 1-5 whose selection field is not blank, ignoring any later marked rows, or clear both when no row is marked. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:282-337, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:33-36 |
| CADFM-BR-077 | Look up card cross-reference by account | business rule | WHEN a valid account is entered, THE Pending Authorization summary screen SHALL find the account's card cross-reference by account number (alternate index CXACAIX), then read the account master (ACCTDAT) by the cross-reference account and the customer master (CUSTDAT) by the cross-reference customer, to show the account and customer details. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:750-755, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:812-963, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:36-41, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:415-418 |
| CADFM-BR-078 | Gather account and first authorization page | design note | WHEN an account number is present for the inquiry, THE Pending Authorization Inquiry SHALL look up the account's card cross-reference, account and customer, show their details, clear the five list rows, restart at page 0, and, when a pending-authorization summary exists for the account, load the first page of authorizations. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:342-358, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:415-454, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:750-808, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:966-984 |
| CADFM-BR-079 | Show customer and account limits | formatting | WHEN account details are gathered for an entered account, THE Pending Authorization View SHALL look up the card cross-reference, the account and the customer, and show the customer id, customer name, two address lines, phone number, credit limit and cash limit. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:750-807, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:966-984, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:342-357 |
| CADFM-BR-080 | Look up card cross-reference by account | business rule | WHEN no card cross-reference exists for the entered account, THE Pending Authorization summary screen SHALL show 'Account:<account> not found in XREF file. Resp:<code> Reas:<code>' with the cursor on the Account ID field. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:750-755, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:812-963, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:36-41, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:415-418 |
| CADFM-BR-081 | Look up account master record | business rule | WHEN the account master or customer master record is not found, THE Pending Authorization summary screen SHALL show 'Account:<account> not found in ACCT file. Resp:<code> Reas:<code>' or 'Customer:<customer> not found in CUST file. Resp:<code> Reas:<code>' respectively. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:750-755, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:812-963, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:36-41, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:415-418 |
| CADFM-BR-082 | Look up card cross-reference by account | error handling | WHEN reading the cross-reference, account master or customer master fails for any reason other than not found, THE Pending Authorization summary screen SHALL flag an error, show 'Account:<key> System error while reading XREF file.', '... ACCT file.' or 'Customer:<key> System error while reading CUST file.' with the response and reason codes, and not list pending authorizations. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:750-755, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:812-963, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:36-41, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:415-418 |
| CADFM-BR-083 | Retrieve pending authorization summary | design note | WHEN account details are gathered, THE Pending Authorization View SHALL read the account's pending-authorization summary by account id, treating it as found when the read succeeds and as not found when no summary exists (IMS status 'GE'). | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:750-807, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:966-984, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:342-357 |
| CADFM-BR-084 | Show authorization summary totals | formatting | WHEN the pending-authorization summary is found, THE Pending Authorization View SHALL show its approved count, declined count, approved amount, declined amount, credit balance and cash balance. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:750-807, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:966-984, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:342-357 |
| CADFM-BR-085 | Zero summary totals when absent | formatting | WHEN no pending-authorization summary exists for the account, THE Pending Authorization View SHALL show zero for the approved and declined counts and amounts and for the credit and cash balances. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:750-807, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:966-984, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:342-357 |
| CADFM-BR-086 | Screen navigation keys | legacy interaction | WHEN the user presses PF3 on the pending authorization list, THE Pending Authorization List Screen SHALL transfer to the main menu (COMEN01C), recording that it came from program COPAUS0C, transaction CPVS. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:224-250, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:665-677, app/cpy/CSMSG01Y.cpy:20-21 |
| CADFM-BR-087 | Reject unsupported key | legacy interaction | WHEN the user presses a key other than Enter, PF3, PF7 or PF8, THE Pending Authorization List Screen SHALL show 'Invalid key pressed. Please see below...' with the cursor on the account number and redisplay the screen. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:224-250, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:665-677, app/cpy/CSMSG01Y.cpy:20-21 |

### Worked examples

- CADFM-BR-072: Caller = Main menu option 11 'Pending Authorization View'; Account passed = 00000000011 → The screen opens showing account 00000000011 with its details and first page
- CADFM-BR-072: Account passed = not numeric → The screen opens with a blank account number and no details
- CADFM-BR-073: Key pressed = Enter; Account ID = (blank) → Message 'Please enter Acct Id...' is shown, the Account ID field is shown blank and no account or authorization details are loaded
- CADFM-BR-074: Key pressed = Enter; Account ID = 12A45678901 → Message 'Acct Id must be Numeric ...' is shown and the Account ID field is redisplayed blank
- CADFM-BR-075: Key pressed = Enter; Account ID = 00000000011 → Account 00000000011 is kept for the session, its details and first five pending authorizations are shown, and the Account ID field shows 00000000011
- CADFM-BR-076: Account number = 00000000011; Row 3 selection = S; Row 4 selection = S → Row 3's selection code and authorization key are kept; row 4 is ignored
- CADFM-BR-076: Account number = 00000000011; Row selections = all blank → No selection is kept; the list for the account is shown
- CADFM-BR-077: Account ID = 00000000011; Cross-reference = exists with customer 000000011 → Account limits and customer name and address for customer 000000011 are shown
- CADFM-BR-078: Account number = 00000000011; Pending summary = exists, 12 authorizations → Account and customer details are shown and page 1 of the authorizations is listed
- CADFM-BR-078: Account number = 00000000022; Pending summary = none → Account details are shown with zero counts and an empty list
- CADFM-BR-079: Account id = 00000000011; Account credit limit = 5000.00; Account cash limit = 1500.00 → The screen shows the customer id, name, address lines and phone, credit limit 5000.00 and cash limit 1500.00
- CADFM-BR-083: Account id = 00000000011; Summary record = exists → The summary is marked found ('Y') and its totals are used
- CADFM-BR-083: Account id = 00000000022; Summary record = none (status 'GE') → The summary is marked not found ('N')
- CADFM-BR-084: Approved count / amount = 3 / 250.00; Declined count / amount = 1 / 80.00; Credit balance / cash balance = 1200.00 / 100.00 → The screen shows approved 003 for 250.00, declined 001 for 80.00, credit balance 1200.00 and cash balance 100.00
- CADFM-BR-085: Account id = 00000000022; Summary record = none → All six summary fields show 0
- CADFM-BR-086: Key = PF3 → The main menu COMEN01C is shown
- CADFM-BR-087: Key = PF5 → Message 'Invalid key pressed. Please see below...' and the screen is redisplayed

## Decision tables

#### Enter on the pending authorization list

| Account ID | Selection on first marked row | Screen result | Rule |
|---|---|---|---|
| Blank | - | Show 'Please enter Acct Id...', flag error, cursor on Account ID | CADFM-BR-073 |
| Not all digits | - | Show 'Acct Id must be Numeric ...', flag error, cursor on Account ID | CADFM-BR-074 |
| Numeric | None marked | Keep account, load details and first page, redisplay | CADFM-BR-075 |
| Numeric | 'S' or 's' with authorization key | Open authorization detail screen (COPAUS1C) |  |
| Numeric | Other value | Show 'Invalid selection. Valid value is S', reload details and first page |  |
| Numeric | 'S' or 's' on a row with no authorization key | **Gap:** No rule says what happens when 'S' is typed on an empty row. | |


## Design notes

- CADFM-BR-078: A single account-view query: look up the card link by account number, then the account and customer by their keys, and return the details with the first page of pending authorizations (empty when there are none), with paging reset to the start.
- CADFM-BR-083: A keyed lookup of the pending totals by account id; absence is a normal result (zero totals, no list), not an error.

## Open questions

- SME-134: When the user leaves the pending authorization list with the exit key, where should they be taken and what information goes with them? (Business analyst) On CADFM-BR-072, CADFM-BR-079, CADFM-BR-083, CADFM-BR-084, CADFM-BR-085, CADFM-BR-073, CADFM-BR-074, CADFM-BR-075, CADFM-BR-082, CADFM-BR-078, CADFM-BR-076, CADFM-BR-087.
- SME-135: When the user selects an authorization with 'S' on the list, which screen should open (presumably the authorization detail view), and what information does it need besides the selected authorization's key? (Business analyst) On CADFM-BR-072, CADFM-BR-079, CADFM-BR-083, CADFM-BR-084, CADFM-BR-085, CADFM-BR-073, CADFM-BR-074, CADFM-BR-075, CADFM-BR-082, CADFM-BR-078, CADFM-BR-076, CADFM-BR-087.
- SME-136: On the pending authorization list, how is it decided that a next page exists, and how is each page's starting point remembered so the user can page back? Does reading one record ahead determine whether a next page is available? (Development lead) On CADFM-BR-072, CADFM-BR-079, CADFM-BR-083, CADFM-BR-084, CADFM-BR-085, CADFM-BR-073, CADFM-BR-074, CADFM-BR-075, CADFM-BR-082, CADFM-BR-078, CADFM-BR-076, CADFM-BR-087.
- SME-137: The legacy database's found / not found / end-of-data status codes (blank, 'FW', 'GE') drive the authorization list. What are the equivalent conditions in the new authorization summary store, and does any other outcome need handling? (Data architect) On CADFM-BR-072, CADFM-BR-079, CADFM-BR-083, CADFM-BR-084, CADFM-BR-085, CADFM-BR-073, CADFM-BR-074, CADFM-BR-075, CADFM-BR-082, CADFM-BR-078, CADFM-BR-076, CADFM-BR-087.
- SME-138: When an account's card cross-reference, account record or customer record cannot be found, should its pending authorizations still be listed, or should the lookup stop with a not-found message? If several messages arise in one interaction, which one should the user see? (Card operations product owner) On CADFM-BR-072, CADFM-BR-079, CADFM-BR-083, CADFM-BR-084, CADFM-BR-085, CADFM-BR-073, CADFM-BR-074, CADFM-BR-075, CADFM-BR-082, CADFM-BR-078, CADFM-BR-076, CADFM-BR-087.
- DEF-011: Is this intended? When the account is not in the cross-reference, account or customer file, the error flag is not set, so the program continues to the next reads and the summary with stale keys and sends the screen more than once. (Subject-matter expert) On CADFM-BR-079, CADFM-BR-083, CADFM-BR-084, CADFM-BR-085.
- DEF-028: Is this intended? A not-found on the cross-reference, account or customer read does not set the error flag or stop: the screen is sent at once and processing continues with the next read using stale or empty keys, so the screen can be sent several times, a later not-found message overwrites the first, and pending authorizations for the entered account are still listed. (Subject-matter expert) On CADFM-BR-082.
- DEF-066: Is this intended? Page start keys are kept for only 20 pages and the page number is never checked against that limit, so paging forward past page 20 writes outside the table. (Subject-matter expert) On CADFM-BR-078.
- DEF-087: Is this intended? The authorization key comes from the keys remembered for the list last displayed, not the account just typed: if the user changes the account number and marks a row in the same Enter, the detail screen opens with the new account but the old account's authorization key. (Subject-matter expert) On CADFM-BR-076.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (18 in all).
