# List card transactions and statement total (ASG-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds ASG-C01 Prepare card transactions for statements**, which only move or prepare data for this capability: their business needs are built here.

Account Statement Generation · Account Statement Generation · runs as scheduled job · risk high

## Introduction

Each statement lists every transaction on the card, with its ID, description and amount, and ends with the card's total and an end-of-statement marker, in both plain-text and HTML. This lets cardholders check what was charged to their card. It must never leave out a card's transaction, show another card's transaction, or get the total wrong, and a card with no transactions still gets a statement with a zero total.

**User story:** As a cardholder, I want my statement to list each of my card's transactions and their total, so that I can check what was charged to my card.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ASG-C04-N-01**: The system shall list every transaction of the card on its statement, with the transaction ID, description and amount, and total their amounts, with refunds reducing the total. (restates ASG-REQ-F-020)
- **ASG-C04-N-02**: The system shall show each transaction in the plain-text statement as one line with the transaction ID, the first 49 characters of its description, and the amount after a '$' sign with a trailing minus for negative amounts. (restates ASG-REQ-F-021)
- **ASG-C04-N-03**: The system shall show each transaction in the HTML statement as one table row with three cells: transaction ID, the first 49 characters of its description, and the signed amount. (restates ASG-REQ-F-022)
- **ASG-C04-N-04**: The system shall still produce a statement for a card with no transactions, with no transaction rows and a total of zero. (restates ASG-REQ-F-023)
- **ASG-C04-N-05**: The system shall end each card's transaction list with a separator, a 'Total EXP:' line showing the card's total and an 'END OF STATEMENT' banner in the plain-text statement, and close the HTML statement with 'End of Statement'. (restates ASG-REQ-F-024)

## Requirements

### Requirement 1: ASG-REQ-F-020 (business rule)

**Business need (ASG-C04-N-01):** The system shall list every transaction of the card on its statement, with the transaction ID, description and amount, and total their amounts, with refunds reducing the total.

**As built today:** When a statement is produced for a card, the system shall list every loaded transaction for that card number, showing transaction ID, description and amount, and add each amount to the card's total.

#### Acceptance criteria

1. When a statement is produced for a card, the system shall list every loaded transaction for that card number, showing transaction ID, description and amount, and add each amount to the card's total. (rules ASG-BR-020, ASG-BR-021)
2. GIVEN XREF-CARD-NUM: 4222222222222222; Stored transactions for that card: none WHEN the Statement Transaction Summary processes these inputs THEN No detail lines are written; the dashed line, 'Total EXP:' with $0.00 and the 'END OF STATEMENT' banner are still written (ASG-C04-AC-01; ASG-BR-021)
3. GIVEN Stored transactions for the card: a $100.00 purchase and a -$30.00 refund WHEN the Statement Transaction Summary processes these inputs THEN Both are listed and 'Total EXP:' shows $70.00 (ASG-C04-AC-02; ASG-BR-021)

### Requirement 2: ASG-REQ-F-021 (formatting)

**Business need (ASG-C04-N-02):** The system shall show each transaction in the plain-text statement as one line with the transaction ID, the first 49 characters of its description, and the amount after a '$' sign with a trailing minus for negative amounts.

**As built today:** When a stored transaction belongs to the card of the statement being produced, the system shall show in the plain-text statement one line with the transaction ID, the first 49 characters of its description, and the amount after a '$' sign, with a trailing minus for negative amounts.

#### Acceptance criteria

1. When a stored transaction belongs to the card of the statement being produced, the system shall show in the plain-text statement one line with the transaction ID, the first 49 characters of its description, and the amount after a '$' sign, with a trailing minus for negative amounts. (rules ASG-BR-022)
2. GIVEN The card on the statement has a transaction with a 60-character description and an amount of 100.00 WHEN The plain-text statement is produced THEN One line shows the transaction ID, the first 49 characters of the description, and the amount 100.00 after a '$' sign, with no trailing minus (ASG-C04-AC-04; ASG-BR-022)
3. GIVEN The card on the statement has a refund transaction with an amount of -30.00 WHEN The plain-text statement is produced THEN The line shows the amount 30.00 after a '$' sign followed by a trailing minus sign (ASG-C04-AC-05; ASG-BR-022)

### Requirement 3: ASG-REQ-F-022 (formatting)

**Business need (ASG-C04-N-03):** The system shall show each transaction in the HTML statement as one table row with three cells: transaction ID, the first 49 characters of its description, and the signed amount.

**As built today:** When a stored transaction belongs to the card of the statement being produced, the system shall add to the HTML statement one table row with three cells: the transaction ID, the description (first 49 characters) and the signed amount.

#### Acceptance criteria

1. When a stored transaction belongs to the card of the statement being produced, the system shall add to the HTML statement one table row with three cells: the transaction ID, the description (first 49 characters) and the signed amount. (rules ASG-BR-023)
2. GIVEN The card on the statement has two transactions, one with a 60-character description WHEN The HTML statement is produced THEN Two table rows are added, each with exactly three cells: the transaction ID, the description cut to its first 49 characters, and the signed amount (ASG-C04-AC-06; ASG-BR-023)

### Requirement 4: ASG-REQ-F-023 (design note)

**Business need (ASG-C04-N-04):** The system shall still produce a statement for a card with no transactions, with no transaction rows and a total of zero.

**As built today:** The system shall search the loaded cards in ascending order and stop searching as soon as it reaches a card number greater than the statement's card number, so that a card with no loaded transactions gets a statement with no transaction rows and a total of zero.

#### Acceptance criteria

1. The system shall search the loaded cards in ascending order and stop searching as soon as it reaches a card number greater than the statement's card number, so that a card with no loaded transactions gets a statement with no transaction rows and a total of zero. (rules ASG-BR-024)
2. GIVEN Transactions are loaded for cards 4111111111111111 and 4333333333333333 only, and a statement is produced for card 4222222222222222 WHEN The transactions for card 4222222222222222 are listed THEN The search stops on reaching card 4333333333333333, no transaction rows are listed and the card's total is zero (ASG-C04-AC-07; ASG-BR-024)

### Requirement 5: ASG-REQ-F-024 (formatting)

**Business need (ASG-C04-N-05):** The system shall end each card's transaction list with a separator, a 'Total EXP:' line showing the card's total and an 'END OF STATEMENT' banner in the plain-text statement, and close the HTML statement with 'End of Statement'.

**As built today:** When a card's transactions have been listed, the system shall write a separator, the 'Total EXP:' line with the card's total and the '*' 'END OF STATEMENT' banner in the plain-text statement, and close the HTML page with 'End of Statement'.

#### Acceptance criteria

1. When a card's transactions have been listed, the system shall write a separator, the 'Total EXP:' line with the card's total and the '*' 'END OF STATEMENT' banner in the plain-text statement, and close the HTML page with 'End of Statement'. (rules ASG-BR-025, ASG-BR-021)
2. GIVEN XREF-CARD-NUM: 4222222222222222; Stored transactions for that card: none WHEN the Statement Transaction Summary processes these inputs THEN No detail lines are written; the dashed line, 'Total EXP:' with $0.00 and the 'END OF STATEMENT' banner are still written (ASG-C04-AC-01; ASG-BR-021)
3. GIVEN Stored transactions for the card: a $100.00 purchase and a -$30.00 refund WHEN the Statement Transaction Summary processes these inputs THEN Both are listed and 'Total EXP:' shows $70.00 (ASG-C04-AC-02; ASG-BR-021)
4. GIVEN Card total: 35.50 WHEN the Statement Batch processes these inputs THEN 'Total EXP:' with $35.50, then the 'END OF STATEMENT' banner; the HTML page ends with 'End of Statement' (ASG-C04-AC-03; ASG-BR-025)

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
| ASG-BR-020 | List card transactions on statement | business rule | WHEN a statement is produced for a card, THE Statement Batch SHALL list every loaded transaction for that card number, showing transaction ID, description and amount, and add each amount to the card's total. | high | app/cbl/CBSTM03A.CBL:818-853, app/cbl/CBSTM03A.CBL:416-456, app/cbl/CBSTM03A.CBL:675-723, app/cbl/CBSTM03A.CBL:225-233 |
| ASG-BR-021 | List card transactions and write total | formatting | WHEN the statement header for a card has been written, THE Statement Transaction Summary SHALL write a detail line for each stored transaction of the matching card, sum their amounts into the statement total, then write a separator, the 'Total EXP:' line and the end-of-statement banner (physical store: `STMT-FILE`) | medium | app/cbl/CBSTM03A.CBL:416-420,422-437, app/cbl/CBSTM03A.CBL:416-437 |
| ASG-BR-022 | Write one transaction detail line | formatting | WHEN a stored transaction belongs to the card of the statement being produced, THE plain-text statement SHALL show one line with the transaction ID, the first 49 characters of its description, and the amount after a '$' sign, with a trailing minus for negative amounts. | medium | app/cbl/CBSTM03A.CBL:675-679, app/cbl/CBSTM03A.CBL:132-137, app/cbl/CBSTM03A.CBL:416-430 |
| ASG-BR-023 | Write one transaction row | formatting | WHEN a stored transaction belongs to the card of the statement being produced, THE HTML statement SHALL add one table row with three cells: the transaction ID, the description (first 49 characters) and the signed amount. | medium | app/cbl/CBSTM03A.CBL:681-721, app/cbl/CBSTM03A.CBL:132-137 |
| ASG-BR-024 | List card transactions on statement | design note | THE Statement Batch SHALL search the loaded cards in ascending order and stop searching as soon as it reaches a card number greater than the statement's card number, so a card with no loaded transactions gets a statement with no transaction rows and a total of zero. | high | app/cbl/CBSTM03A.CBL:818-853, app/cbl/CBSTM03A.CBL:416-456, app/cbl/CBSTM03A.CBL:675-723, app/cbl/CBSTM03A.CBL:225-233 |
| ASG-BR-025 | List card transactions on statement | formatting | WHEN a card's transactions have been listed, THE Statement Batch SHALL write the 'Total EXP:' line with the card's total and the '*' 'END OF STATEMENT' banner in the text file, and close the HTML page with 'End of Statement'. | high | app/cbl/CBSTM03A.CBL:818-853, app/cbl/CBSTM03A.CBL:416-456, app/cbl/CBSTM03A.CBL:675-723, app/cbl/CBSTM03A.CBL:225-233 |

### Worked examples

- ASG-BR-021: XREF-CARD-NUM = 4222222222222222; Stored transactions for that card = none → No detail lines are written; the dashed line, 'Total EXP:' with $0.00 and the 'END OF STATEMENT' banner are still written
- ASG-BR-021: Stored transactions for the card = a $100.00 purchase and a -$30.00 refund → Both are listed and 'Total EXP:' shows $70.00
- ASG-BR-025: Card total = 35.50 → 'Total EXP:' with $35.50, then the 'END OF STATEMENT' banner; the HTML page ends with 'End of Statement'

## Decision tables

None.

## Design notes

- ASG-BR-024: Look up each card's transactions by card number, for example with a keyed or indexed lookup, or by merging the ordered card list with the ordered transactions. A card with no transactions must give an empty list, not an error. No sequential search with an early stop is needed.

## Open questions

- SME-032: The text statement ends with a 'Total EXP:' line, a dash separator and an end-of-statement banner. Should the HTML statement have the same total and closing section? (Card statements business owner) On ASG-BR-021, ASG-BR-022, ASG-BR-023, ASG-BR-025.
- SME-033: The text statement and the HTML statement show transaction amounts in different formats: a '$' and a leading sign in the text file, and two decimals with a trailing sign in the HTML file. Should the new statements keep this difference? (Card statements business owner) On ASG-BR-021, ASG-BR-022, ASG-BR-023, ASG-BR-025.
- SME-034: How many cards, and how many transactions per card, must statement generation handle? Today the limits are 51 cards and 10 transactions per card. What should happen when the limits are exceeded? Are the transaction and cross-reference files always sorted by card number before this step? (Batch operations lead) On ASG-BR-021, ASG-BR-022, ASG-BR-023, ASG-BR-024, ASG-BR-025.
- SME-035: What should the statement show for a card in the cross-reference file that has no transactions? (Card statements business owner) On ASG-BR-021, ASG-BR-022, ASG-BR-023, ASG-BR-025.
- DEF-004: Is this intended? The transaction table has room for only 51 cards and 10 transactions per card, and neither limit is checked while loading. More cards, or more than 10 transactions for one card, write past the table and corrupt or lose statement data. (Subject-matter expert) On ASG-BR-024, ASG-BR-025.
- DEF-123: Is this intended? Each HTML cell is built with the text cut at the first '*', so a description containing an asterisk is shown truncated in the HTML statement but in full in the plain-text one. (Subject-matter expert) On ASG-BR-023.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (7 in all).
