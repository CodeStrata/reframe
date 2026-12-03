# Requirements: View card details (CCRM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Credit Card Record Management · Credit Card Record Management · runs as online · risk high

## Introduction

Card operations users look up one card by account number and card number to see its embossed name, expiry month and year, and active status. The search must reject a missing or malformed account number (11 digits) or card number (16 digits) with a clear message. The card is found by card number alone; the account number is checked for format only.

**User story:** As a card operations user, I want to look up a card by account number and card number, so that I can see its embossed name, expiry and active status.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C05-N-01**: The system shall require an account number for the card search and accept only a non-zero 11-digit number. A blank, '*' or all-zero entry shall be rejected with 'Account number not provided', and any other entry with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. The field shall be highlighted in both cases. (restates CCRM-REQ-F-044, CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047)
- **CCRM-C05-N-02**: The system shall require a card number for the card search and accept only a non-zero 16-digit number. A blank, '*' or all-zero entry shall be rejected with 'Card number not provided', and any other entry with 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'. The field shall be highlighted, and an account message takes precedence. (restates CCRM-REQ-F-044, CCRM-REQ-F-048, CCRM-REQ-F-049, CCRM-REQ-F-050)
- **CCRM-C05-N-03**: The system shall find the card by its card number alone, without checking that it belongs to the account number entered. (restates CCRM-REQ-F-051)
- **CCRM-C05-N-04**: The system shall show the card's embossed name, expiry month and 4-digit expiry year (not the day) and active status, together with the account and card numbers searched, leaving a number blank when none was given. (restates CCRM-REQ-F-052, CCRM-REQ-F-053)
- **CCRM-C05-N-05**: The system shall show any error on the error line and the information message on the information line, prompting 'Please enter Account and Card Number' when no other information message applies. (restates CCRM-REQ-F-054, CCRM-REQ-F-055)

## Requirements

### Requirement 1: CCRM-REQ-F-044 (business rule)

**Business need (CCRM-C05-N-01, CCRM-C05-N-02):** The system shall require an account number for the card search and accept only a non-zero 11-digit number. A blank, '*' or all-zero entry shall be rejected with 'Account number not provided', and any other entry with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. The field shall be highlighted in both cases. The system shall require a card number for the card search and accept only a non-zero 16-digit number. A blank, '*' or all-zero entry shall be rejected with 'Card number not provided', and any other entry with 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'. The field shall be highlighted, and an account message takes precedence.

**As built today:** When the operator submits the card detail screen with the account number or the card number entered as '*' or left blank, the system shall treat that search criterion as not supplied, and otherwise take the entered value for validation.

#### Acceptance criteria

1. When the operator submits the card detail screen with the account number or the card number entered as '*' or left blank, the system shall treat that search criterion as not supplied, and otherwise take the entered value for validation. (rules CCRM-BR-048)
2. GIVEN Account number entered: '*' WHEN the Card Detail Inquiry processes these inputs THEN The account number is treated as not supplied. (CCRM-C05-AC-01; CCRM-BR-048)
3. GIVEN Card number entered: (blank) WHEN the Card Detail Inquiry processes these inputs THEN The card number is treated as not supplied. (CCRM-C05-AC-02; CCRM-BR-048)
4. GIVEN Account number entered: 00000012345 WHEN the Card Detail Inquiry processes these inputs THEN The value is passed on to the account number checks. (CCRM-C05-AC-03; CCRM-BR-048)

### Requirement 2: CCRM-REQ-F-045 (business rule)

**Business need (CCRM-C05-N-01):** The system shall require an account number for the card search and accept only a non-zero 11-digit number. A blank, '*' or all-zero entry shall be rejected with 'Account number not provided', and any other entry with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. The field shall be highlighted in both cases.

**As built today:** If the account number on a submitted card detail screen is not supplied or is all zeros, then the system shall reject the search, show the message 'Account number not provided' if no earlier message was set, clear the remembered account number to 0, and redisplay the account field as '*' in red.

#### Acceptance criteria

1. If the account number on a submitted card detail screen is not supplied or is all zeros, then the system shall reject the search, show the message 'Account number not provided' if no earlier message was set, clear the remembered account number to 0, and redisplay the account field as '*' in red. (rules CCRM-BR-049)
2. GIVEN Account number entered: 00000000000; Card number entered: 4111111111111111 WHEN the Card Detail Inquiry processes these inputs THEN Search rejected with 'Account number not provided'; the account field shows '*' in red. (CCRM-C05-AC-04; CCRM-BR-049) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Account number entered: (blank); Card number entered: 4111111111111111 WHEN the Card Detail Inquiry processes these inputs THEN Search rejected with 'Account number not provided'; the remembered account number becomes 0. (CCRM-C05-AC-05; CCRM-BR-049) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: CCRM-REQ-F-046 (business rule)

**Business need (CCRM-C05-N-01):** The system shall require an account number for the card search and accept only a non-zero 11-digit number. A blank, '*' or all-zero entry shall be rejected with 'Account number not provided', and any other entry with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. The field shall be highlighted in both cases.

**As built today:** If the account number on a submitted card detail screen is supplied but is not entirely digits, then the system shall reject the search, show the message 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' if no earlier message was set, clear the remembered account number to 0, and show the account field in red.

#### Acceptance criteria

1. If the account number on a submitted card detail screen is supplied but is not entirely digits, then the system shall reject the search, show the message 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' if no earlier message was set, clear the remembered account number to 0, and show the account field in red. (rules CCRM-BR-050)
2. GIVEN Account number entered: 1234ABC WHEN the Card Detail Inquiry processes these inputs THEN Search rejected with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'; account field red. (CCRM-C05-AC-06; CCRM-BR-050) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Account number entered: 12345 WHEN the Card Detail Inquiry processes these inputs THEN Search rejected with the same message, because the unfilled positions are not digits. (CCRM-C05-AC-07; CCRM-BR-050) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: CCRM-REQ-F-047 (business rule)

**Business need (CCRM-C05-N-01):** The system shall require an account number for the card search and accept only a non-zero 11-digit number. A blank, '*' or all-zero entry shall be rejected with 'Account number not provided', and any other entry with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. The field shall be highlighted in both cases.

**As built today:** When the account number on a submitted card detail screen is an 11-digit number other than all zeros, the system shall accept it as the account to search on and remember it for the session.

#### Acceptance criteria

1. When the account number on a submitted card detail screen is an 11-digit number other than all zeros, the system shall accept it as the account to search on and remember it for the session. (rules CCRM-BR-051)
2. GIVEN Account number entered: 00000012345 WHEN the Card Detail Inquiry processes these inputs THEN The account number is accepted and used for the card lookup. (CCRM-C05-AC-08; CCRM-BR-051)

### Requirement 5: CCRM-REQ-F-048 (business rule)

**Business need (CCRM-C05-N-02):** The system shall require a card number for the card search and accept only a non-zero 16-digit number. A blank, '*' or all-zero entry shall be rejected with 'Card number not provided', and any other entry with 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'. The field shall be highlighted, and an account message takes precedence.

**As built today:** If the user submits the card detail screen and the card number is blank, '*', or all zeros, then the system shall treat the card number as not provided: reject the search, store the card number as 0, show '*' in red in the card field and give the message 'Card number not provided' unless an account message is already set.

#### Acceptance criteria

1. If the user submits the card detail screen and the card number is blank, '*', or all zeros, then the system shall treat the card number as not provided: reject the search, store the card number as 0, show '*' in red in the card field and give the message 'Card number not provided' unless an account message is already set. (rules CCRM-BR-052)
2. GIVEN Account number: 00000000001; Card number: (blank) WHEN the card detail screen processes these inputs THEN No card is looked up; the card field shows '*' in red and the message is 'Card number not provided'. (CCRM-C05-AC-09; CCRM-BR-052)
3. GIVEN Account number: 00000000001; Card number: 0000000000000000 WHEN the card detail screen processes these inputs THEN Treated as not provided: 'Card number not provided', card field '*' in red. (CCRM-C05-AC-10; CCRM-BR-052)
4. GIVEN Account number: (blank); Card number: (blank) WHEN the card detail screen processes these inputs THEN The card message is not set because the account message 'Account number not provided' was set first (it is then replaced by 'No input received'). (CCRM-C05-AC-11; CCRM-BR-052)

### Requirement 6: CCRM-REQ-F-049 (business rule)

**Business need (CCRM-C05-N-02):** The system shall require a card number for the card search and accept only a non-zero 16-digit number. A blank, '*' or all-zero entry shall be rejected with 'Card number not provided', and any other entry with 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'. The field shall be highlighted, and an account message takes precedence.

**As built today:** If the user submits a card number that is not a 16-digit number, then the system shall reject the search, store the card number as 0, show the card field in red and give the message 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless an account message is already set.

#### Acceptance criteria

1. If the user submits a card number that is not a 16-digit number, then the system shall reject the search, store the card number as 0, show the card field in red and give the message 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless an account message is already set. (rules CCRM-BR-053)
2. GIVEN Account number: 00000000001; Card number: 4111-1111 WHEN the card detail screen processes these inputs THEN No card is looked up; card field in red; message 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'. (CCRM-C05-AC-12; CCRM-BR-053)
3. GIVEN Account number: ABC; Card number: 4111-1111 WHEN the card detail screen processes these inputs THEN Both fields are rejected; the account message 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' is shown, not the card message. (CCRM-C05-AC-13; CCRM-BR-053)

### Requirement 7: CCRM-REQ-F-050 (business rule)

**Business need (CCRM-C05-N-02):** The system shall require a card number for the card search and accept only a non-zero 16-digit number. A blank, '*' or all-zero entry shall be rejected with 'Card number not provided', and any other entry with 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'. The field shall be highlighted, and an account message takes precedence.

**As built today:** When the user submits a card number that is a non-zero 16-digit number, the system shall accept it as the card to look up and keep it for the session.

#### Acceptance criteria

1. When the user submits a card number that is a non-zero 16-digit number, the system shall accept it as the card to look up and keep it for the session. (rules CCRM-BR-054)
2. GIVEN Account number: 00000000001; Card number: 4111111111111111 WHEN the card detail screen processes these inputs THEN The card number is accepted and, with a valid account, the card is looked up. (CCRM-C05-AC-14; CCRM-BR-054)

### Requirement 8: CCRM-REQ-F-051 (business rule)

**Business need (CCRM-C05-N-03):** The system shall find the card by its card number alone, without checking that it belongs to the account number entered.

**As built today:** When a card lookup runs, the system shall read the card file by the card number alone, without checking that the card belongs to the account number entered.

#### Acceptance criteria

1. When a card lookup runs, the system shall read the card file by the card number alone, without checking that the card belongs to the account number entered. (rules CCRM-BR-055)
2. GIVEN Account number: 00000000001; Card number: 4111111111111111 (belongs to account 00000000099) WHEN the card detail screen processes these inputs THEN The card is found and its details are shown, even though it belongs to another account. (CCRM-C05-AC-15; CCRM-BR-055)

### Requirement 9: CCRM-REQ-F-052 (formatting)

**Business need (CCRM-C05-N-04):** The system shall show the card's embossed name, expiry month and 4-digit expiry year (not the day) and active status, together with the account and card numbers searched, leaving a number blank when none was given.

**As built today:** When the card was found, the system shall show the card's embossed name, the expiry month and the 4-digit expiry year taken from its expiry date, and the active status, without showing the expiry day.

#### Acceptance criteria

1. When the card was found, the system shall show the card's embossed name, the expiry month and the 4-digit expiry year taken from its expiry date, and the active status, without showing the expiry day. (rules CCRM-BR-056)
2. GIVEN Embossed name: JOHN DOE; Expiry date: 2027-09-30; Active status: Y WHEN the card detail screen processes these inputs THEN Screen shows name JOHN DOE, expiry month 09, expiry year 2027, status Y. (CCRM-C05-AC-16; CCRM-BR-056)

### Requirement 10: CCRM-REQ-F-053 (formatting)

**Business need (CCRM-C05-N-04):** The system shall show the card's embossed name, expiry month and 4-digit expiry year (not the day) and active status, together with the account and card numbers searched, leaving a number blank when none was given.

**As built today:** When the card detail screen is shown during a session, the system shall show the account and card numbers being searched, leaving a field blank when its number is 0.

#### Acceptance criteria

1. When the card detail screen is shown during a session, the system shall show the account and card numbers being searched, leaving a field blank when its number is 0. (rules CCRM-BR-057)
2. GIVEN Account number: 00000000001; Card number: 0 WHEN the card detail screen processes these inputs THEN The account field shows 00000000001 and the card field is blank. (CCRM-C05-AC-17; CCRM-BR-057)

### Requirement 11: CCRM-REQ-F-054 (formatting)

**Business need (CCRM-C05-N-05):** The system shall show any error on the error line and the information message on the information line, prompting 'Please enter Account and Card Number' when no other information message applies.

**As built today:** When the card detail screen is shown and no information message has been set, or the transaction starts without session data, the system shall show the information message 'Please enter Account and Card Number'.

#### Acceptance criteria

1. When the card detail screen is shown and no information message has been set, or the transaction starts without session data, the system shall show the information message 'Please enter Account and Card Number'. (rules CCRM-BR-058, CCRM-BR-059)
2. GIVEN Entry: first display from the menu WHEN the Card Detail Inquiry processes these inputs THEN Information line reads 'Please enter Account and Card Number'. (CCRM-C05-AC-18; CCRM-BR-058) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Card lookup: card found WHEN the Card Detail Inquiry processes these inputs THEN Information line reads ' Displaying requested details' instead. (CCRM-C05-AC-19; CCRM-BR-058) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN Session data: none (transaction CCDL started directly) WHEN the card detail screen processes these inputs THEN Screen shows 'Please enter Account and Card Number'. (CCRM-C05-AC-20; CCRM-BR-059) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
5. GIVEN Card number: 4999999999999999 (not on file) WHEN the card detail screen processes these inputs THEN The information line also shows 'Please enter Account and Card Number', beside the error message. (CCRM-C05-AC-21; CCRM-BR-059) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 12: CCRM-REQ-F-055 (formatting)

**Business need (CCRM-C05-N-05):** The system shall show any error on the error line and the information message on the information line, prompting 'Please enter Account and Card Number' when no other information message applies.

**As built today:** The system shall show the current error message, if any, in the error line of the card detail screen and the information message in the information line.

#### Acceptance criteria

1. The system shall show the current error message, if any, in the error line of the card detail screen and the information message in the information line. (rules CCRM-BR-060)
2. GIVEN Account number entered: blank WHEN the Card Detail Inquiry processes these inputs THEN Error line shows 'Account number not provided'. (CCRM-C05-AC-22; CCRM-BR-060)
