# View account and customer details (ABTP-C24)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk high

## Introduction

The Account View screen prompts a customer service user for an account number and shows the account's status, balances, limits and dates with its customer's profile, then returns the user to where they came from. It serves customer service users answering account enquiries. It must never show stale data from an earlier session, and it shows the customer's full, unmasked SSN, which the business must deliberately allow.

**User story:** As a customer service user, I want the account view screen to prompt me, show the account's balances, limits and dates with its customer's profile, and return me to where I came from, so that I can answer account enquiries.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C24-N-01**: The system shall open Account View with a clean session and an empty account field, prompting 'Enter or update id of account to display'. (restates ABTP-REQ-F-199, ABTP-REQ-F-200, ABTP-REQ-F-205)
- **ABTP-C24-N-02**: The system shall validate each submitted account number and show either the error or the account and customer details, treating any key other than Enter or PF3 as Enter. (restates ABTP-REQ-F-201, ABTP-REQ-F-202)
- **ABTP-C24-N-03**: The system shall return the user to the screen they came from, or to the main menu, when they press PF3. (restates ABTP-REQ-F-203)
- **ABTP-C24-N-04**: The system shall keep showing the account number the user entered and show the current error message (for example 'No input received' or 'Account Filter must be a non-zero 11 digit number') in the message line, blank when there is no error. (restates ABTP-REQ-F-204, ABTP-REQ-F-206)
- **ABTP-C24-N-05**: The system shall show the account's status, current balance, credit limit, cash credit limit, current-cycle credit and debit, open, expiration and reissue dates and group id. (restates ABTP-REQ-F-207)
- **ABTP-C24-N-06**: The system shall show the customer's id, FICO score, date of birth, names, address, state, ZIP, country, both phone numbers, government id, EFT account and primary-cardholder flag. (restates ABTP-REQ-F-208)
- **ABTP-C24-N-07**: The system shall show the customer's full Social Security number, unmasked, formatted as NNN-NN-NNNN. (restates ABTP-REQ-N-001)

## Requirements

### Requirement 1: ABTP-REQ-F-199 (design note)

**Business need (ABTP-C24-N-01):** The system shall open Account View with a clean session and an empty account field, prompting 'Enter or update id of account to display'.

**As built today:** When the Account View starts with no shared data, or arrives from the main menu (COMEN01C) other than as a re-entry, the system shall clear the shared data passed between screens and its own working data before going on.

#### Acceptance criteria

1. When the Account View starts with no shared data, or arrives from the main menu (COMEN01C) other than as a re-entry, the system shall clear the shared data passed between screens and its own working data before going on. (rules ABTP-BR-228)
2. GIVEN Arriving from: COMEN01C; Context: ENTER WHEN the Account View processes these inputs THEN Shared data is cleared and the empty account view screen follows (ABTP-C24-AC-01; ABTP-BR-228) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: ABTP-REQ-F-200 (legacy interaction)

**Business need (ABTP-C24-N-01):** The system shall open Account View with a clean session and an empty account field, prompting 'Enter or update id of account to display'.

**As built today:** When the Account View is entered fresh (context ENTER) and PF3 was not pressed, the system shall show the empty account view screen with 'Enter or update id of account to display', mark the conversation as a re-entry, and wait for input under transaction CAVW.

#### Acceptance criteria

1. When the Account View is entered fresh (context ENTER) and PF3 was not pressed, the system shall show the empty account view screen with 'Enter or update id of account to display', mark the conversation as a re-entry, and wait for input under transaction CAVW. (rules ABTP-BR-229, ABTP-BR-230)

### Requirement 3: ABTP-REQ-F-201 (legacy interaction)

**Business need (ABTP-C24-N-02):** The system shall validate each submitted account number and show either the error or the account and customer details, treating any key other than Enter or PF3 as Enter.

**As built today:** When the user submits the screen on a re-entry and PF3 was not pressed, the system shall validate the account number, redisplay the screen with the error if it is invalid, and otherwise look up the account and customer and redisplay the screen with their details.

#### Acceptance criteria

1. When the user submits the screen on a re-entry and PF3 was not pressed, the system shall validate the account number, redisplay the screen with the error if it is invalid, and otherwise look up the account and customer and redisplay the screen with their details. (rules ABTP-BR-231)

### Requirement 4: ABTP-REQ-F-202 (legacy interaction)

**Business need (ABTP-C24-N-02):** The system shall validate each submitted account number and show either the error or the account and customer details, treating any key other than Enter or PF3 as Enter.

**As built today:** When the user presses any key other than Enter or PF3, the system shall treat it as Enter.

#### Acceptance criteria

1. When the user presses any key other than Enter or PF3, the system shall treat it as Enter. (rules ABTP-BR-232)

### Requirement 5: ABTP-REQ-F-203 (legacy interaction)

**Business need (ABTP-C24-N-03):** The system shall return the user to the screen they came from, or to the main menu, when they press PF3.

**As built today:** When the user presses PF3, the system shall transfer control to the calling program and transaction, or to the main menu COMEN01C / CM00 when none is recorded, passing shared data marked as coming from COACTVWC / CAVW, context ENTER and user type 'U'.

#### Acceptance criteria

1. When the user presses PF3, the system shall transfer control to the calling program and transaction, or to the main menu COMEN01C / CM00 when none is recorded, passing shared data marked as coming from COACTVWC / CAVW, context ENTER and user type 'U'. (rules ABTP-BR-233)

### Requirement 6: ABTP-REQ-F-204 (formatting)

**Business need (ABTP-C24-N-04):** The system shall keep showing the account number the user entered and show the current error message (for example 'No input received' or 'Account Filter must be a non-zero 11 digit number') in the message line, blank when there is no error.

**As built today:** When the account view screen is shown with caller data, the system shall show the account number the user entered, or leave the account number field empty when none was entered.

#### Acceptance criteria

1. When the account view screen is shown with caller data, the system shall show the account number the user entered, or leave the account number field empty when none was entered. (rules ABTP-BR-234, ABTP-BR-235)
2. GIVEN Account number entered: 00000012345 WHEN the Account View screen processes these inputs THEN Account field shows 00000012345 and info line shows 'Enter or update id of account to display' (ABTP-C24-AC-02; ABTP-BR-235) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: ABTP-REQ-F-205 (formatting)

**Business need (ABTP-C24-N-01):** The system shall open Account View with a clean session and an empty account field, prompting 'Enter or update id of account to display'.

**As built today:** When the account view screen is prepared and no information message has been set, the system shall show the information message 'Enter or update id of account to display', which in practice shows every time.

#### Acceptance criteria

1. When the account view screen is prepared and no information message has been set, the system shall show the information message 'Enter or update id of account to display', which in practice shows every time. (rules ABTP-BR-236, ABTP-BR-235)
2. GIVEN Account number entered: 00000012345 WHEN the Account View screen processes these inputs THEN Account field shows 00000012345 and info line shows 'Enter or update id of account to display' (ABTP-C24-AC-02; ABTP-BR-235) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN account number entered: 00000000011; account lookup: found WHEN the Account View Screen processes these inputs THEN Information line still shows 'Enter or update id of account to display' (ABTP-C24-AC-03; ABTP-BR-236) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: ABTP-REQ-F-206 (formatting)

**Business need (ABTP-C24-N-04):** The system shall keep showing the account number the user entered and show the current error message (for example 'No input received' or 'Account Filter must be a non-zero 11 digit number') in the message line, blank when there is no error.

**As built today:** The system shall show the current error message (for example 'No input received' or 'Account Filter must be a non-zero 11 digit number') in the message line, which is blank when there is no error.

#### Acceptance criteria

1. The system shall show the current error message (for example 'No input received' or 'Account Filter must be a non-zero 11 digit number') in the message line, which is blank when there is no error. (rules ABTP-BR-237)
2. GIVEN account number entered: ABC WHEN the Account View Screen processes these inputs THEN Message line shows 'Account Filter must be a non-zero 11 digit number' (ABTP-C24-AC-04; ABTP-BR-237)
3. GIVEN account number entered: 00000000011; account lookup: found WHEN the Account View Screen processes these inputs THEN Message line is blank (ABTP-C24-AC-05; ABTP-BR-237)

### Requirement 9: ABTP-REQ-F-207 (formatting)

**Business need (ABTP-C24-N-05):** The system shall show the account's status, current balance, credit limit, cash credit limit, current-cycle credit and debit, open, expiration and reissue dates and group id.

**As built today:** When the account (or its customer) was found, the system shall show the account status, current balance, credit limit, cash credit limit, current-cycle credit and debit, open, expiration and reissue dates, and group id.

#### Acceptance criteria

1. When the account (or its customer) was found, the system shall show the account status, current balance, credit limit, cash credit limit, current-cycle credit and debit, open, expiration and reissue dates, and group id. (rules ABTP-BR-238)
2. GIVEN Account found: yes; Status: Y; Current balance: 1250.00 WHEN the Account View screen processes these inputs THEN Screen shows status Y, balance 1250.00 and the limits, cycle amounts, dates and group id (ABTP-C24-AC-06; ABTP-BR-238)

### Requirement 10: ABTP-REQ-F-208 (formatting)

**Business need (ABTP-C24-N-06):** The system shall show the customer's id, FICO score, date of birth, names, address, state, ZIP, country, both phone numbers, government id, EFT account and primary-cardholder flag.

**As built today:** When the customer was found, the system shall show the customer id, FICO score, date of birth, first, middle and last names, address lines, state, ZIP, country, both phone numbers, government id, EFT account and primary-cardholder flag.

#### Acceptance criteria

1. When the customer was found, the system shall show the customer id, FICO score, date of birth, first, middle and last names, address lines, state, ZIP, country, both phone numbers, government id, EFT account and primary-cardholder flag. (rules ABTP-BR-239)
2. GIVEN Customer found: yes; FICO: 720 WHEN the Account View screen processes these inputs THEN Screen shows FICO 720 with the name, address, phones and other customer details (ABTP-C24-AC-07; ABTP-BR-239)

### Requirement 11: ABTP-REQ-N-001 (business rule)

**Business need (ABTP-C24-N-07):** The system shall show the customer's full Social Security number, unmasked, formatted as NNN-NN-NNNN.

**As built today:** When the customer was found, the system shall show the customer's full, unmasked Social Security number formatted as NNN-NN-NNNN.

#### Acceptance criteria

1. When the customer was found, the system shall show the customer's full, unmasked Social Security number formatted as NNN-NN-NNNN. (rules ABTP-BR-240)
2. GIVEN Account 00000012345 whose customer is found with SSN 123456789 WHEN The user views account 00000012345 THEN The SSN field shows '123-45-6789' in full, with no digits masked (ABTP-C24-AC-08; ABTP-BR-240)

## Screens and components

### Account (S-ACCOUNT-VIEW)

Find an account by number and see its status, dates, limits and balances together with the linked customer's details, with direct actions to update the account or pay its bill.

Prototype: `ui-reference/index.html#/S-ACCOUNT-VIEW`. Replaces the legacy screens CACTVWA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Account number | text | 11-digit account number (prefilled when opened from another screen) | Required: 'No input received' (the field is marked in error). Must be an 11-digit number that is not all zeros: 'Account Filter must be a non-zero 11 digit number'. |  |  |
| Find account | button | Looks up the card cross-reference, account and customer and shows them below |  |  | ABTP-REQ-F-201 |
| Lookup result | message | Prompt 'Enter or update id of account to display' or the first error found: 'Account:<n> not found in Cross ref file', 'Account:<n> not found in Acct Master file', 'CustId:<id> not found in customer master', or a file read error; linked to the account number field |  |  |  |
| Status | display | Active / Inactive |  |  | ABTP-REQ-F-207 |
| Customer ID | display | Customer ID linked to the account |  |  | ABTP-REQ-F-208 |
| SSN | display | Social Security number formatted NNN-NN-NNNN |  |  | ABTP-REQ-N-001 |

### Application header and navigation (S-APP-SHELL)

New shared frame shown once around every screen: the application title, today's date and time, the signed-on user and the main navigation. Replaces the transaction, program, title, date and time fields every legacy screen repeated and the F3 return to the main menu.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Main navigation | nav | Links to Account view, Account update, Bill payment, Transactions, Add transaction and Transaction reports; Back returns to the screen it came from or the home menu (replaces F3) |  |  | ABTP-REQ-F-203 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- ABTP-BR-229 Show account search on first entry: session plumbing.
- ABTP-BR-230 Prompt or echo entered account number: session plumbing.
- ABTP-BR-231 Process re-entered account inquiry: session plumbing.
- ABTP-BR-232 Account view screen conversation lifecycle (enter / re-enter / exit): an unsupported key, a paging key.
- ABTP-BR-233 Exit to destination program on PF3: an exit key, session plumbing.
- ABTP-BR-234 Prompt or echo entered account number: session plumbing.

## Data models

#### CSMSG02Y

File record of COACTVWC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters |  |  |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters |  |  |  |
| ABEND-REASON |  | X(50) | text, 50 characters |  |  |  |
| ABEND-MSG |  | X(72) | text, 72 characters |  |  |  |

#### CVACT01Y

File record of COACTVWC. Source: `app/cpy/CVACT01Y.cpy`.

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

File record of COACTVWC. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| FILLER |  | X(14) | text, 14 characters |  |  |  |

#### CVCUS01Y

File record of COACTVWC. Source: `app/cpy/CVCUS01Y.cpy`.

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

- COCOM01Y (working storage of COACTVWC): see data-contracts.md.
- COTTL01Y (working storage of COACTVWC): see data-contracts.md.
- CSDAT01Y (working storage of COACTVWC): see data-contracts.md.
- CSMSG01Y (working storage of COACTVWC): see data-contracts.md.
- CSSTRPFY (working storage of COACTVWC): see data-contracts.md.
- CSUSR01Y (working storage of COACTVWC): see data-contracts.md.
- CVACT02Y (working storage of COACTVWC): see data-contracts.md.
- CVCRD01Y (working storage of COACTVWC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-228 | Account view screen conversation lifecycle (enter / re-enter / exit) | design note | WHEN the Account View starts with no shared data, or arrives from the main menu (COMEN01C) other than as a re-entry, THE Account View SHALL clear the shared data passed between screens and its own working data before going on. | high | app/cbl/COACTVWC.cbl:282-314, app/cbl/COACTVWC.cbl:323-374, app/cbl/COACTVWC.cbl:394-406, app/cbl/COACTVWC.cbl:113-114 |
| ABTP-BR-229 | Show account search on first entry | legacy interaction | WHEN the Account View is entered fresh (context ENTER) and PF3 was not pressed, THE Account View SHALL show the empty account view screen with 'Enter or update id of account to display', mark the conversation as a re-entry, and wait for input under transaction CAVW. | high | app/cbl/COACTVWC.cbl:282-314, app/cbl/COACTVWC.cbl:323-374, app/cbl/COACTVWC.cbl:394-406, app/cbl/COACTVWC.cbl:113-114 |
| ABTP-BR-230 | Prompt or echo entered account number | legacy interaction | WHEN the account view screen is opened without any caller data, THE Account View Screen SHALL show the information message 'Enter or update id of account to display' and an empty account number field. | medium | app/cbl/COACTVWC.cbl:460-469, app/cbl/COACTVWC.cbl:528-534, app/cbl/COACTVWC.cbl:432, app/cbl/COACTVWC.cbl:561-565 |
| ABTP-BR-231 | Process re-entered account inquiry | legacy interaction | WHEN the user submits the screen on a re-entry and PF3 was not pressed, THE Account View SHALL validate the account number, redisplay the screen with the error if it is invalid, and otherwise look up the account and customer and redisplay the screen with their details. | high | app/cbl/COACTVWC.cbl:282-314, app/cbl/COACTVWC.cbl:323-374, app/cbl/COACTVWC.cbl:394-406, app/cbl/COACTVWC.cbl:113-114 |
| ABTP-BR-232 | Account view screen conversation lifecycle (enter / re-enter / exit) | legacy interaction | WHEN the user presses any key other than Enter or PF3 (for example PF7), THE Account View SHALL treat it as Enter. | high | app/cbl/COACTVWC.cbl:282-314, app/cbl/COACTVWC.cbl:323-374, app/cbl/COACTVWC.cbl:394-406, app/cbl/COACTVWC.cbl:113-114 |
| ABTP-BR-233 | Exit to destination program on PF3 | legacy interaction | WHEN the user presses PF3, THE Account View SHALL transfer control to the calling program and transaction, or to the main menu COMEN01C / CM00 when none is recorded, passing shared data marked as coming from COACTVWC / CAVW, context ENTER and user type 'U'. | high | app/cbl/COACTVWC.cbl:282-314, app/cbl/COACTVWC.cbl:323-374, app/cbl/COACTVWC.cbl:394-406, app/cbl/COACTVWC.cbl:113-114 |
| ABTP-BR-234 | Prompt or echo entered account number | legacy interaction | WHEN the account view screen is shown with caller data, THE Account View Screen SHALL show the account number the user entered, or leave the account number field empty when none was entered. | medium | app/cbl/COACTVWC.cbl:460-469, app/cbl/COACTVWC.cbl:528-534, app/cbl/COACTVWC.cbl:432, app/cbl/COACTVWC.cbl:561-565 |
| ABTP-BR-235 | Account and customer data shown on account view, including full SSN | formatting | THE Account View screen SHALL show the account number entered (blank when none was given) and, when there is no other information message, the prompt 'Enter or update id of account to display'. | high | app/cbl/COACTVWC.cbl:460-535, app/cbl/COACTVWC.cbl:110-114, app/cbl/COACTVWC.cbl:81-85, app/cpy/CVCUS01Y.cpy:17 |
| ABTP-BR-236 | Set default info and error messages | formatting | WHEN the account view screen is prepared and no information message has been set, THE Account View Screen SHALL show the information message 'Enter or update id of account to display'; because no other information message is ever set, this prompt shows every time. | medium | app/cbl/COACTVWC.cbl:110-118, app/cbl/COACTVWC.cbl:527-534, app/cbl/COACTVWC.cbl:689, app/cbl/COACTVWC.cbl:278 |
| ABTP-BR-237 | Set default info and error messages | formatting | THE Account View Screen SHALL show the current error message (for example 'No input received' or 'Account Filter must be a non-zero 11 digit number') in the message line, which is blank when there is no error. | medium | app/cbl/COACTVWC.cbl:110-118, app/cbl/COACTVWC.cbl:527-534, app/cbl/COACTVWC.cbl:689, app/cbl/COACTVWC.cbl:278 |
| ABTP-BR-238 | Display account master details | formatting | WHEN the account (or its customer) was found, THE Account View screen SHALL show the account status, current balance, credit limit, cash credit limit, current-cycle credit and debit, open, expiration and reissue dates, and group id. | high | app/cbl/COACTVWC.cbl:460-535, app/cbl/COACTVWC.cbl:110-114, app/cbl/COACTVWC.cbl:81-85, app/cpy/CVCUS01Y.cpy:17 |
| ABTP-BR-239 | Display customer details with formatted SSN | formatting | WHEN the customer was found, THE Account View screen SHALL show the customer id, FICO score, date of birth, first, middle and last names, address lines, state, ZIP, country, both phone numbers, government id, EFT account and primary-cardholder flag. | high | app/cbl/COACTVWC.cbl:460-535, app/cbl/COACTVWC.cbl:110-114, app/cbl/COACTVWC.cbl:81-85, app/cpy/CVCUS01Y.cpy:17 |
| ABTP-BR-240 | Display customer details with formatted SSN | business rule | WHEN the customer was found, THE Account View screen SHALL show the customer's full, unmasked Social Security number formatted as NNN-NN-NNNN. | high | app/cbl/COACTVWC.cbl:460-535, app/cbl/COACTVWC.cbl:110-114, app/cbl/COACTVWC.cbl:81-85, app/cpy/CVCUS01Y.cpy:17 |

### Worked examples

- ABTP-BR-228: Arriving from = COMEN01C; Context = ENTER → Shared data is cleared and the empty account view screen follows
- ABTP-BR-229: Context = ENTER; Key = Enter → Blank account view screen with 'Enter or update id of account to display'; next input returns to CAVW
- ABTP-BR-230: caller data = none (transaction started directly) → Screen shows 'Enter or update id of account to display' with the account number field empty
- ABTP-BR-231: Account number entered = 00000012345; Key = Enter → Account and customer looked up and screen redisplayed with details
- ABTP-BR-231: Account number entered = ABC; Key = Enter → Screen redisplayed with 'Account Filter must be a non-zero 11 digit number'
- ABTP-BR-232: Key = PF7 → Handled exactly as Enter
- ABTP-BR-233: Key = PF3; Calling program = (blank) → Control transfers to COMEN01C, transaction CM00
- ABTP-BR-233: Key = PF3; Calling program = COCRDLIC → Control transfers to COCRDLIC with user type 'U'
- ABTP-BR-234: account number entered = 00000000011 → Account number field shows 00000000011
- ABTP-BR-234: entry = first arrival from the main menu → Account number field is empty
- ABTP-BR-235: Account number entered = 00000012345 → Account field shows 00000012345 and info line shows 'Enter or update id of account to display'
- ABTP-BR-236: account number entered = 00000000011; account lookup = found → Information line still shows 'Enter or update id of account to display'
- ABTP-BR-237: account number entered = ABC → Message line shows 'Account Filter must be a non-zero 11 digit number'
- ABTP-BR-237: account number entered = 00000000011; account lookup = found → Message line is blank
- ABTP-BR-238: Account found = yes; Status = Y; Current balance = 1250.00 → Screen shows status Y, balance 1250.00 and the limits, cycle amounts, dates and group id
- ABTP-BR-239: Customer found = yes; FICO = 720 → Screen shows FICO 720 with the name, address, phones and other customer details

## Decision tables

None.

## Design notes

- ABTP-BR-228: On a fresh start or arrival from the main menu, reset the navigation context passed between screens and the view's own session state before handling input.

## Open questions

- SME-072: On the account view screen, if the account is missing from the account master file, should the lookup stop and show no customer details, even when the cross-reference and customer records exist? (Account servicing business owner) On ABTP-BR-234, ABTP-BR-237, ABTP-BR-229, ABTP-BR-231, ABTP-BR-233, ABTP-BR-238, ABTP-BR-240.
- SME-073: On the account view screen, should account details be shown when only the customer was found and the account was not? (Business analyst) On ABTP-BR-234, ABTP-BR-237, ABTP-BR-229, ABTP-BR-231, ABTP-BR-233, ABTP-BR-238, ABTP-BR-240.
- SME-074: When no account number is entered on the account view screen, which message should the operator see: 'No input received' or 'Account number not provided'? (Business analyst) On ABTP-BR-234, ABTP-BR-237, ABTP-BR-229, ABTP-BR-231, ABTP-BR-233, ABTP-BR-238, ABTP-BR-240.
- DEF-077: Is this intended? Arriving from the main menu clears the whole shared data area, including the signed-on user id and user type, and PF3 then hard-sets user type 'U' on the way back. (Subject-matter expert) On ABTP-BR-229, ABTP-BR-231, ABTP-BR-233.
- DEF-094: Confirm this is deliberate: The full Social Security number is shown unmasked on the screen to any user of the account view. (Subject-matter expert) On ABTP-BR-238, ABTP-BR-240.
- DEF-115: Is this intended? The success message 'Displaying details of given Account' is defined but never set; after a successful lookup the screen still shows the prompt 'Enter or update id of account to display', and the dark-colour branch for an empty info message can never run. (Subject-matter expert) On ABTP-BR-237.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (8 in all).
