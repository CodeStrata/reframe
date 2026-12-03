# Show holder and account details on the statement (ASG-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Statement Generation · runs as scheduled job · risk high

## Introduction

Each statement opens with a header that identifies the bank, the cardholder's name and address, and the account's ID, current balance and FICO score, in both the plain-text and HTML versions. This tells the cardholder whose account the statement covers and where it stands. It must never show another customer's name or address, or a wrongly signed or formatted balance.

**User story:** As a cardholder, I want my statement to show the bank, my name and address, my account ID, current balance and FICO score, so that I know whose account the statement covers and its current position.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ASG-C03-N-01**: The system shall open every statement with a 'START OF STATEMENT' banner framed by asterisks in the plain-text version and a header in the HTML version, followed by the holder's name, three address lines, the Basic Details section and the transaction headings 'Tran ID', 'Tran Details' and 'Tran Amount' (text) or 'Tran ID', 'Tran Details' and 'Amount' (HTML). (restates ASG-REQ-F-013, ASG-REQ-F-019)
- **ASG-C03-N-02**: The system shall always show the bank as 'Bank of XYZ', '410 Terry Ave N', 'Seattle WA 99999' in the HTML statement header, whatever the account or customer. (restates ASG-REQ-F-014)
- **ASG-C03-N-03**: The system shall show the cardholder's name as first, middle and last name, and the address as lines 1 and 2 followed by a line with address line 3, state, country and ZIP code, each value separated by a single space. (restates ASG-REQ-F-015, ASG-REQ-F-016)
- **ASG-C03-N-04**: The system shall show a 'Basic Details' section with the account ID, the current balance and the customer's FICO score, with the balance as nine whole digits with leading zeros, two decimals and a trailing minus sign when negative. (restates ASG-REQ-F-017, ASG-REQ-F-018)

## Requirements

### Requirement 1: ASG-REQ-F-013 (formatting)

**Business need (ASG-C03-N-01):** The system shall open every statement with a 'START OF STATEMENT' banner framed by asterisks in the plain-text version and a header in the HTML version, followed by the holder's name, three address lines, the Basic Details section and the transaction headings 'Tran ID', 'Tran Details' and 'Tran Amount' (text) or 'Tran ID', 'Tran Details' and 'Amount' (HTML).

**As built today:** When the customer and account for a card cross-reference have been read, the system shall write a 'START OF STATEMENT' banner line, framed by asterisks, to the plain-text statement and the HTML header to the HTML statement.

#### Acceptance criteria

1. When the customer and account for a card cross-reference have been read, the system shall write a 'START OF STATEMENT' banner line, framed by asterisks, to the plain-text statement and the HTML header to the HTML statement. (rules ASG-BR-013)
2. GIVEN card cross-reference: card 4111111111111111 for customer 000000001, account 00000000001 WHEN the statement generator processes these inputs THEN The text statement opens with 31 asterisks, 'START OF STATEMENT' and 31 asterisks, and the HTML statement opens with its header lines, including the 'Bank of XYZ' address block (ASG-C03-AC-01; ASG-BR-013)

### Requirement 2: ASG-REQ-F-014 (formatting)

**Business need (ASG-C03-N-02):** The system shall always show the bank as 'Bank of XYZ', '410 Terry Ave N', 'Seattle WA 99999' in the HTML statement header, whatever the account or customer.

**As built today:** The system shall always show the fixed bank identity 'Bank of XYZ', '410 Terry Ave N', 'Seattle WA 99999' in the HTML statement header, whatever the account or customer.

#### Acceptance criteria

1. The system shall always show the fixed bank identity 'Bank of XYZ', '410 Terry Ave N', 'Seattle WA 99999' in the HTML statement header, whatever the account or customer. (rules ASG-BR-014)
2. GIVEN account: 00000000001 WHEN the HTML statement processes these inputs THEN The HTML header shows 'Bank of XYZ', '410 Terry Ave N' and 'Seattle WA 99999' (ASG-C03-AC-02; ASG-BR-014)

### Requirement 3: ASG-REQ-F-015 (formatting)

**Business need (ASG-C03-N-03):** The system shall show the cardholder's name as first, middle and last name, and the address as lines 1 and 2 followed by a line with address line 3, state, country and ZIP code, each value separated by a single space.

**As built today:** The system shall build the holder name line from the customer's first, middle and last names, separated by single spaces, using each name only up to its first space.

#### Acceptance criteria

1. The system shall build the holder name line from the customer's first, middle and last names, separated by single spaces, using each name only up to its first space. (rules ASG-BR-015)
2. GIVEN A customer with first name 'JOHN', middle name 'Q' and last name 'SMITH', each padded with trailing spaces WHEN The statement for that customer's card is produced THEN The holder name line reads 'JOHN Q SMITH', with a single space between names (ASG-C03-AC-04; ASG-BR-015)
3. GIVEN A customer with first name 'MARY ANN', middle name 'K' and last name 'LEE' WHEN The statement for that customer's card is produced THEN The holder name line reads 'MARY K LEE', because each name is used only up to its first space (ASG-C03-AC-05; ASG-BR-015)

### Requirement 4: ASG-REQ-F-016 (formatting)

**Business need (ASG-C03-N-03):** The system shall show the cardholder's name as first, middle and last name, and the address as lines 1 and 2 followed by a line with address line 3, state, country and ZIP code, each value separated by a single space.

**As built today:** The system shall print customer address lines 1 and 2 as stored, and build the third address line from address line 3, state code, country code and ZIP code, separated by single spaces, using each value only up to its first space.

#### Acceptance criteria

1. The system shall print customer address lines 1 and 2 as stored, and build the third address line from address line 3, state code, country code and ZIP code, separated by single spaces, using each value only up to its first space. (rules ASG-BR-016)
2. GIVEN A customer with address line 1 '12 MAIN STREET', address line 2 'APT 4', address line 3 'SEATTLE', state 'WA', country 'USA' and ZIP '98101' WHEN The statement for that customer's card is produced THEN Address lines 1 and 2 are printed as stored ('12 MAIN STREET', 'APT 4'), and the third address line reads 'SEATTLE WA USA 98101' (ASG-C03-AC-06; ASG-BR-016)
3. GIVEN A customer whose address line 3 is 'NEW YORK', with state 'NY', country 'USA' and ZIP '10001' WHEN The statement for that customer's card is produced THEN The third address line reads 'NEW NY USA 10001', because each value is used only up to its first space (ASG-C03-AC-07; ASG-BR-016)

### Requirement 5: ASG-REQ-F-017 (formatting)

**Business need (ASG-C03-N-04):** The system shall show a 'Basic Details' section with the account ID, the current balance and the customer's FICO score, with the balance as nine whole digits with leading zeros, two decimals and a trailing minus sign when negative.

**As built today:** The system shall show a 'Basic Details' section with the account ID, the current balance and the customer's FICO score, labelled 'Account ID :', 'Current Balance :' and 'FICO Score :'.

#### Acceptance criteria

1. The system shall show a 'Basic Details' section with the account ID, the current balance and the customer's FICO score, labelled 'Account ID :', 'Current Balance :' and 'FICO Score :'. (rules ASG-BR-017)
2. GIVEN An account with ID 00000000001 and a customer with FICO score 750 WHEN The statement for the card is produced THEN A 'Basic Details' section shows 'Account ID :' followed by 00000000001, 'Current Balance :' followed by the balance, and 'FICO Score :' followed by 750 (ASG-C03-AC-08; ASG-BR-017)

### Requirement 6: ASG-REQ-F-018 (formatting)

**Business need (ASG-C03-N-04):** The system shall show a 'Basic Details' section with the account ID, the current balance and the customer's FICO score, with the balance as nine whole digits with leading zeros, two decimals and a trailing minus sign when negative.

**As built today:** The system shall print the current balance as nine whole digits with leading zeros, two decimal places and a trailing minus sign when the balance is negative (mask 9(9).99-).

#### Acceptance criteria

1. The system shall print the current balance as nine whole digits with leading zeros, two decimal places and a trailing minus sign when the balance is negative (mask 9(9).99-). (rules ASG-BR-018)
2. GIVEN An account with a current balance of 1234.56 WHEN The statement for the card is produced THEN The current balance is printed as '000001234.56' with no minus sign (ASG-C03-AC-09; ASG-BR-018)
3. GIVEN An account with a current balance of -1234.56 WHEN The statement for the card is produced THEN The current balance is printed as '000001234.56-' with a trailing minus sign (ASG-C03-AC-10; ASG-BR-018)

### Requirement 7: ASG-REQ-F-019 (formatting)

**Business need (ASG-C03-N-01):** The system shall open every statement with a 'START OF STATEMENT' banner framed by asterisks in the plain-text version and a header in the HTML version, followed by the holder's name, three address lines, the Basic Details section and the transaction headings 'Tran ID', 'Tran Details' and 'Tran Amount' (text) or 'Tran ID', 'Tran Details' and 'Amount' (HTML).

**As built today:** When the holder details have been composed, the system shall write the name, the three address lines, the Basic Details section and the transaction summary headings to both the plain-text and HTML statements, with headings 'Tran ID', 'Tran Details' and 'Tran Amount' in text and 'Tran ID', 'Tran Details' and 'Amount' in HTML.

#### Acceptance criteria

1. When the holder details have been composed, the system shall write the name, the three address lines, the Basic Details section and the transaction summary headings to both the plain-text and HTML statements, with headings 'Tran ID', 'Tran Details' and 'Tran Amount' in text and 'Tran ID', 'Tran Details' and 'Amount' in HTML. (rules ASG-BR-019)
2. GIVEN customer: John Q Public, 1 Main St, Seattle WA USA 98101 WHEN the statement generator processes these inputs THEN The text statement shows the name, the address, 'Basic Details', 'TRANSACTION SUMMARY' and the headings 'Tran ID', 'Tran Details', 'Tran Amount'; the HTML statement shows the same block with 'Transaction Summary' and the headings 'Tran ID', 'Tran Details', 'Amount' (ASG-C03-AC-03; ASG-BR-019)

## Screens and components

No screens: it runs as scheduled job.

## Data models

- COSTM01 (working storage of CBSTM03A): see data-contracts.md.
- CUSTREC (working storage of CBSTM03A): see data-contracts.md.
- CVACT01Y (working storage of CBSTM03A): see data-contracts.md.
- CVACT03Y (working storage of CBSTM03A): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ASG-BR-013 | Write statement header and basic details | formatting | WHEN the customer and account for a card cross-reference have been read, THE statement generator SHALL write a 'START OF STATEMENT' banner line, framed by asterisks, to the plain-text statement and the HTML header to the HTML statement. | high | app/cbl/CBSTM03A.CBL:85-128, app/cbl/CBSTM03A.CBL:458-503, app/cbl/CBSTM03A.CBL:558-671, app/cbl/CBSTM03A.CBL:180-197 |
| ASG-BR-014 | Fixed bank identity printed on HTML statements | formatting | THE HTML statement SHALL always show the fixed bank identity 'Bank of XYZ', '410 Terry Ave N', 'Seattle WA 99999' in its header, whatever the account or customer. | medium | app/cbl/CBSTM03A.CBL:167-172, app/cbl/CBSTM03A.CBL:539-544, app/cbl/CBSTM03A.CBL:461 |
| ASG-BR-015 | Compose statement holder details | formatting | THE statement generator SHALL build the holder name line from the customer's first, middle and last names, separated by single spaces, using each name only up to its first space. | high | app/cbl/CBSTM03A.CBL:85-128, app/cbl/CBSTM03A.CBL:458-503, app/cbl/CBSTM03A.CBL:558-671, app/cbl/CBSTM03A.CBL:180-197 |
| ASG-BR-016 | Compose statement holder details | formatting | THE statement generator SHALL print customer address lines 1 and 2 as stored, and SHALL build the third address line from address line 3, state code, country code and ZIP code, separated by single spaces, using each value only up to its first space. | high | app/cbl/CBSTM03A.CBL:85-128, app/cbl/CBSTM03A.CBL:458-503, app/cbl/CBSTM03A.CBL:558-671, app/cbl/CBSTM03A.CBL:180-197 |
| ASG-BR-017 | Write statement header and basic details | formatting | THE statement generator SHALL show a 'Basic Details' section with the account ID, the current balance and the customer's FICO score, labelled 'Account ID :', 'Current Balance :' and 'FICO Score :'. | high | app/cbl/CBSTM03A.CBL:85-128, app/cbl/CBSTM03A.CBL:458-503, app/cbl/CBSTM03A.CBL:558-671, app/cbl/CBSTM03A.CBL:180-197 |
| ASG-BR-018 | Statement content: customer name, address, account balance and FICO score | formatting | THE statement generator SHALL print the current balance as nine whole digits with leading zeros, two decimal places and a trailing minus sign when the balance is negative (mask 9(9).99-). | high | app/cbl/CBSTM03A.CBL:85-128, app/cbl/CBSTM03A.CBL:458-503, app/cbl/CBSTM03A.CBL:558-671, app/cbl/CBSTM03A.CBL:180-197 |
| ASG-BR-019 | Write statement header and basic details | formatting | WHEN the holder details have been composed, THE statement generator SHALL write the name, the three address lines, the Basic Details section and the transaction summary headings to both the plain-text statement and the HTML statement, with headings 'Tran ID', 'Tran Details' and 'Tran Amount' in text and 'Tran ID', 'Tran Details' and 'Amount' in HTML. | high | app/cbl/CBSTM03A.CBL:85-128, app/cbl/CBSTM03A.CBL:458-503, app/cbl/CBSTM03A.CBL:558-671, app/cbl/CBSTM03A.CBL:180-197 |

### Worked examples

- ASG-BR-013: card cross-reference = card 4111111111111111 for customer 000000001, account 00000000001 → The text statement opens with 31 asterisks, 'START OF STATEMENT' and 31 asterisks, and the HTML statement opens with its header lines, including the 'Bank of XYZ' address block
- ASG-BR-014: account = 00000000001 → The HTML header shows 'Bank of XYZ', '410 Terry Ave N' and 'Seattle WA 99999'
- ASG-BR-019: customer = John Q Public, 1 Main St, Seattle WA USA 98101 → The text statement shows the name, the address, 'Basic Details', 'TRANSACTION SUMMARY' and the headings 'Tran ID', 'Tran Details', 'Tran Amount'; the HTML statement shows the same block with 'Transaction Summary' and the headings 'Tran ID', 'Tran Details', 'Amount'

## Decision tables

None.

## Design notes

None.

## Open questions

- SME-032: The text statement ends with a 'Total EXP:' line, a dash separator and an end-of-statement banner. Should the HTML statement have the same total and closing section? (Card statements business owner) On ASG-BR-019.
- SME-033: The text statement and the HTML statement show transaction amounts in different formats: a '$' and a leading sign in the text file, and two decimals with a trailing sign in the HTML file. Should the new statements keep this difference? (Card statements business owner) On ASG-BR-019.
- SME-034: How many cards, and how many transactions per card, must statement generation handle? Today the limits are 51 cards and 10 transactions per card. What should happen when the limits are exceeded? Are the transaction and cross-reference files always sorted by card number before this step? (Batch operations lead) On ASG-BR-019.
- SME-035: What should the statement show for a card in the cross-reference file that has no transactions? (Card statements business owner) On ASG-BR-019.
- DEF-093: Is this intended? Every name and address part is cut at its first embedded space, so multi-word first names, middle names, last names or cities (for example 'Mary Ann' or 'New York') are printed incompletely on the statement. (Subject-matter expert) On ASG-BR-018, ASG-BR-019.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (10 in all).
