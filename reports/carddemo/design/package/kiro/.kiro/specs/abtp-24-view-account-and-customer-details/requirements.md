# Requirements: View account and customer details (ABTP-C24)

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
