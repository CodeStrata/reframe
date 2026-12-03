# Design: List card transactions and statement total (ASG-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds ASG-C01 Prepare card transactions for statements**, which only move or prepare data for this capability: their business needs are built here.

## Overview

Each statement lists every transaction on the card, with its ID, description and amount, and ends with the card's total and an end-of-statement marker, in both plain-text and HTML. This lets cardholders check what was charged to their card. It must never leave out a card's transaction, show another card's transaction, or get the total wrong, and a card with no transactions still gets a statement with a zero total.

Runs as scheduled job.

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