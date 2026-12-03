# Implementation plan: Page through the card list (CCRM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Credit cards (S-CARD-LIST)

Find a card: filter all cards by account number and/or card number, page through the matches in a table, and open a card to view or edit it straight from its row. Tab order: account filter, card number filter, Apply filter, Clear filters, table rows, pager.

Prototype: `ui-reference/index.html#/S-CARD-LIST`. Replaces the legacy screens CCRDLIA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Cards | table | Columns Card number, Account number, Status (Active / Inactive), in card number order; pages of 7 rows (page size selectable) with Previous / Next and the page number. Previous is disabled on page 1 and Next on the last page, replacing the paging messages. With no account filter it lists cards from the whole card file for every signed-on user, as the legacy did. |  |  | CCRM-REQ-F-023, CCRM-REQ-F-024, CCRM-REQ-F-028, CCRM-REQ-F-029, CCRM-REQ-F-030, CCRM-REQ-F-034 |
| List status | message | Empty state 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.' with a Clear filters action when nothing matches; on the last page a polite live-region note 'NO MORE RECORDS TO SHOW'. The guidance 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD' is replaced by the visible View and Edit row actions. |  |  | CCRM-REQ-F-025, CCRM-REQ-F-026, CCRM-REQ-F-027 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CCRM-BR-024 Page down to next card page: a paging key.
- CCRM-BR-029 Page up to previous card page: a paging key.
- CCRM-BR-032 Page up on first page rereads first page: a paging key.
- CCRM-BR-033 Choose list screen messages: a paging key.
- CCRM-BR-034 Choose list screen messages: a paging key.
- CCRM-BR-035 Choose list screen messages: a paging key.

## Data model

#### CVACT02Y

File record of COCRDLIC. Source: `app/cpy/CVACT02Y.cpy`.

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

- COCOM01Y (working storage of COCRDLIC): see data-contracts.md.
- COTTL01Y (working storage of COCRDLIC): see data-contracts.md.
- CSDAT01Y (working storage of COCRDLIC): see data-contracts.md.
- CSMSG01Y (working storage of COCRDLIC): see data-contracts.md.
- CSSTRPFY (working storage of COCRDLIC): see data-contracts.md.
- CSUSR01Y (working storage of COCRDLIC): see data-contracts.md.
- CVCRD01Y (working storage of COCRDLIC): see data-contracts.md.

## Design notes

- CCRM-BR-030: Page backward with a keyset query: read cards whose number is below the current page's first card, in descending card number order, applying the filters, until 7 match. Show them in ascending order. Remember the current page's first card as the start of the next page and mark that a next page exists.
- CCRM-BR-036: Keep a per-session 'last page shown' flag. Every request other than next page sets it to false, so the two-step end-of-list warning starts over.
- CCRM-BR-037: This is the same reset as the 'last page shown' flag: clear it on every list action except next page. One flag in the browse session serves both rules.

## Decision tables

#### Paging keys on the card list

| Key pressed | Current page | Next page exists | Last page already shown | Paging result | Rule |
|---|---|---|---|---|---|
| PF8 | Any | Yes ('Y') | - | Add one to page number, read forward from the saved start of the next page, display the page | CCRM-BR-024 |
| PF8 | Last page | No | No | Show 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD' and record that the last page has been shown | CCRM-BR-034 |
| PF8 | Last page | No | Yes | Show 'NO MORE PAGES TO DISPLAY' | CCRM-BR-035 |
| PF7 | Page 1 | - | - | Re-read forward from the first card shown, redisplay, show 'NO PREVIOUS PAGES TO DISPLAY' | CCRM-BR-032 |
| PF7 | Not page 1 | - | - | Reduce page number by one, read backward from the first card shown, display the page | CCRM-BR-029 |

