# Design: Produce the daily transaction report (TIRC-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

A scheduled job produces the Daily Transaction Report for operations staff. It lists every transaction processed in the requested date range with its account, type and category, and gives account, page and grand totals. It must never total amounts wrongly, and it must never print a line whose account, type or category cannot be found. In that case the run stops.

Runs as scheduled job. Journeys: J06.

## Screens and components

No screens: it runs as scheduled job. Also in its journeys, with nothing of this capability: Transaction reports (S-REPORT-REQUEST).

## Data models

#### CVACT03Y

File record of CBTRN03C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| FILLER |  | X(14) | text, 14 characters |  |  |  |

#### CVTRA03Y

File record of CBTRN03C. Source: `app/cpy/CVTRA03Y.cpy`.

Record `TRAN-TYPE-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-TYPE |  | X(02) | text, 2 characters |  |  |  |
| TRAN-TYPE-DESC |  | X(50) | text, 50 characters |  |  |  |
| FILLER |  | X(08) | text, 8 characters |  |  |  |

#### CVTRA04Y

File record of CBTRN03C. Source: `app/cpy/CVTRA04Y.cpy`.

Record `TRAN-CAT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-CAT-KEY |  |  | group |  |  |  |
| TRAN-TYPE-CD | TRAN-CAT-KEY | X(02) | text, 2 characters |  |  |  |
| TRAN-CAT-CD | TRAN-CAT-KEY | 9(04) | unsigned integer, 4 digits (zoned decimal) |  |  |  |
| TRAN-CAT-TYPE-DESC |  | X(50) | text, 50 characters |  |  |  |
| FILLER |  | X(04) | text, 4 characters |  |  |  |

#### CVTRA05Y

File record of CBTRN03C. Source: `app/cpy/CVTRA05Y.cpy`.

Record `TRAN-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-ID |  | X(16) | text, 16 characters |  |  |  |
| TRAN-TYPE-CD |  | X(02) | text, 2 characters |  |  |  |
| TRAN-CAT-CD |  | 9(04) | unsigned integer, 4 digits (zoned decimal) |  |  |  |
| TRAN-SOURCE |  | X(10) | text, 10 characters |  |  |  |
| TRAN-DESC |  | X(100) | text, 100 characters |  |  |  |
| TRAN-AMT |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) |  |  |  |
| TRAN-MERCHANT-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| TRAN-MERCHANT-NAME |  | X(50) | text, 50 characters |  |  |  |
| TRAN-MERCHANT-CITY |  | X(50) | text, 50 characters |  |  |  |
| TRAN-MERCHANT-ZIP |  | X(10) | text, 10 characters |  |  |  |
| TRAN-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| TRAN-ORIG-TS |  | X(26) | text, 26 characters |  |  |  |
| TRAN-PROC-TS |  | X(26) | text, 26 characters |  |  |  |
| FILLER |  | X(20) | text, 20 characters |  |  |  |

- CVTRA07Y (working storage of CBTRN03C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TIRC-BR-001 | Drive daily transaction report run | design note | THE daily transaction report SHALL open the transaction, report, card cross-reference, transaction type, transaction category and date parameter files, read the reporting date range, and then read and report transactions one at a time until the end of the transaction file. | medium | app/cbl/CBTRN03C.cbl:159-172, app/cbl/CBTRN03C.cbl:196, app/cbl/CBTRN03C.cbl:205-217, app/cbl/CBTRN03C.cbl:220-243 |
| TIRC-BR-002 | Drive daily transaction report run | error handling | WHEN the date parameter file is empty, THE daily transaction report SHALL read no transactions and write no report lines. | medium | app/cbl/CBTRN03C.cbl:159-172, app/cbl/CBTRN03C.cbl:196, app/cbl/CBTRN03C.cbl:205-217, app/cbl/CBTRN03C.cbl:220-243 |
| TIRC-BR-003 | Filter transactions by report date range | business rule | WHEN a transaction's processing date (`TRAN-PROC-TS` first 10 characters) is checked against the start date (`WS-START-DATE`) and end date (`WS-END-DATE`), THE Transaction Date Range Filter SHALL continue processing the transaction when its date is on or between the start and end dates, otherwise leave the processing loop | medium | app/cbl/CBTRN03C.cbl:173-178, app/cbl/CBTRN03C.cbl:170-179 |
| TIRC-BR-004 | Look up account, type and category | error handling | WHEN a transaction is ready for reporting, THE Reference Data Lookup SHALL retrieve the card's account, the transaction type description and the category description by their keys, and abend the run if any record is not found (physical stores: `TRANCATG-FILE`, `TRANTYPE-FILE`, `XREF-FILE`) | medium | app/cbl/CBTRN03C.cbl:189-195,484-486,490-491,494-496,500-501,504-506,510-511, app/cbl/CBTRN03C.cbl:484-512 |
| TIRC-BR-005 | Write report heading on first transaction | formatting | WHEN the first transaction is reported, THE daily transaction report SHALL mark the report as started, put the start and end dates from the date parameter into the heading, and write the heading lines: report name 'DALYREPT' 'Daily Transaction Report' with 'Date Range: <start> to <end>', a blank line, the column headings and a dashed line. | medium | app/cbl/CBTRN03C.cbl:274-280, app/cbl/CBTRN03C.cbl:324-341, app/cpy/CVTRA07Y.cpy:4-13 |
| TIRC-BR-006 | Handle card change with account totals | business rule | WHEN a transaction's card number differs from the card currently being reported, THE daily transaction report SHALL make that card the current card and look up its account number in the card cross-reference, so that its detail lines show that account; for the very first transaction no account total is written. | high | app/cbl/CBTRN03C.cbl:179-188, app/cbl/CBTRN03C.cbl:274-276, app/cbl/CBTRN03C.cbl:306-316, app/cpy/CVTRA07Y.cpy:48 |
| TIRC-BR-007 | Handle card change with account totals | business rule | WHEN a transaction's card number differs from the card currently being reported and the report has already started, THE daily transaction report SHALL write an 'Account Total' line with the total for the previous card, reset that total to zero, and write a dashed separator line. | high | app/cbl/CBTRN03C.cbl:179-188, app/cbl/CBTRN03C.cbl:274-276, app/cbl/CBTRN03C.cbl:306-316, app/cpy/CVTRA07Y.cpy:48 |
| TIRC-BR-008 | Accumulate amount and write detail line | formatting | WHEN a transaction is reported, THE daily transaction report SHALL add its amount to the page and account totals and write a detail line showing the transaction ID, the account ID from the card cross-reference, the type code and description, the category code and description, the source and the amount. | medium | app/cbl/CBTRN03C.cbl:189-196, app/cbl/CBTRN03C.cbl:287-289, app/cbl/CBTRN03C.cbl:361-374, app/cpy/CVTRA07Y.cpy:15-31 |
| TIRC-BR-009 | Break page every page-size lines | formatting | WHEN the report line count is an exact multiple of the page size of 20 before a detail line is written, THE daily transaction report SHALL write the 'Page Total' line and a dashed separator line, and then write the report-name, blank and column-header lines again. | high | app/cbl/CBTRN03C.cbl:128-132, app/cbl/CBTRN03C.cbl:282-285, app/cbl/CBTRN03C.cbl:293-304, app/cbl/CBTRN03C.cbl:324-341 |
| TIRC-BR-010 | Write page total and roll into grand | business rule | WHEN a page total is written at a page break or at the end of the report, THE daily transaction report SHALL add the page total to the grand total and reset the page total to zero. | high | app/cbl/CBTRN03C.cbl:128-132, app/cbl/CBTRN03C.cbl:282-285, app/cbl/CBTRN03C.cbl:293-304, app/cbl/CBTRN03C.cbl:324-341 |
| TIRC-BR-011 | Finish report at end of input | business rule | WHEN the end of the transaction file is reached, THE daily transaction report SHALL add the amount of the last transaction read to the page and account totals again, write the 'Page Total' line, add the page total to the grand total, write a dashed separator line and then write the 'Grand Total' line. | high | app/cbl/CBTRN03C.cbl:197-203, app/cbl/CBTRN03C.cbl:248-264, app/cbl/CBTRN03C.cbl:293-304, app/cbl/CBTRN03C.cbl:318-322 |
| TIRC-BR-012 | Report job fails hard on any file I/O error | error handling | WHEN reading the next transaction returns any file status other than '00' (record read) or '10' (end of file), THE transaction report job SHALL display 'ERROR READING TRANSACTION FILE' and the file status as 'FILE STATUS IS: NNNN' followed by the four-digit status, display 'ABENDING PROGRAM', and abend with code 999. | medium | app/cbl/CBTRN03C.cbl:248-272, app/cbl/CBTRN03C.cbl:219-243, app/cbl/CBTRN03C.cbl:343-358, app/cbl/CBTRN03C.cbl:412-427 |
| TIRC-BR-013 | Report job fails hard on any file I/O error | error handling | WHEN opening, closing or writing any of the report job's files (transactions, report, card cross-reference, transaction type, transaction category, date parameters) or reading the date parameter file fails with a status other than '00' (or '10' on the date parameter read), THE transaction report job SHALL display a message naming the file and operation, the file status, and abend with code 999. | medium | app/cbl/CBTRN03C.cbl:248-272, app/cbl/CBTRN03C.cbl:219-243, app/cbl/CBTRN03C.cbl:343-358, app/cbl/CBTRN03C.cbl:412-427 |

### Worked examples

- TIRC-BR-002: date parameter file = empty → The end-of-input flag is set at once; the files are closed and the report is empty
- TIRC-BR-003: WS-START-DATE = 2022-01-01; WS-END-DATE = 2022-07-06; TRAN-PROC-TS = 2022-03-15-10.20.30.000000 → The transaction is on the report
- TIRC-BR-003: WS-START-DATE = 2022-01-01; WS-END-DATE = 2022-07-06; TRAN-PROC-TS = 2022-07-06-23.59.59.000000 → The transaction is on the report (end date is included)
- TIRC-BR-003: WS-START-DATE = 2022-01-01; WS-END-DATE = 2022-07-06; TRAN-PROC-TS = 2022-08-01-09.00.00.000000 → The processing loop is left and no further transactions are reported
- TIRC-BR-004: TRAN-CARD-NUM = 4111111111111111 (in XREF-FILE); TRAN-TYPE-CD = 01 (in TRANTYPE-FILE); TRAN-CAT-CD = 0001 (in TRANCATG-FILE) → The account, type description and category description are found and the transaction line is written to the report
- TIRC-BR-006: first transaction card = 4111000000000001 → No 'Account Total' line is written; the card's account number is looked up and the transaction is reported
- TIRC-BR-006: current card = 4111000000000001; next transaction card = 4111000000000001 → No account total and no new look-up; the transaction is added to the same card's total
- TIRC-BR-007: previous card transactions = 4111000000000001: 100.00 and -25.50; next transaction card = 4111000000000002 → An 'Account Total' line of +75.50 is written, followed by a line of dashes; the account total starts again at 0 for card ...0002
- TIRC-BR-009: lines written so far = 20 → 'Page Total' line, dashes, then 'DALYREPT ... Daily Transaction Report', a blank line, the column headings and dashes, then the detail line
- TIRC-BR-009: lines written so far = 21 → No page break; the detail line is written directly
- TIRC-BR-010: page detail amounts sum = 1,234.56; grand total so far = 0.00 → 'Page Total' shows +1,234.56, the grand total becomes 1,234.56 and the page total restarts at 0
- TIRC-BR-012: transaction file status on read = 10 → No error; the end of the transaction file is reached and the report finishes normally.

## Decision tables

#### Card change handling per reported transaction

| Report already started | Card number differs from current card | Lines written before the detail line | Rule |
|---|---|---|---|
| No | Yes | Write report heading lines; make the card current and look up its account; no account total written | TIRC-BR-005 |
| No | Yes | Make the card current and look up its account; no account total for the very first transaction | TIRC-BR-006 |
| Yes | Yes | Write 'Account Total' line for the previous card, reset that total to zero, write dashed separator line | TIRC-BR-007 |
| Yes | Yes | Make the card current and look up its account number for its detail lines | TIRC-BR-006 |
| Yes | No | Add amount to page and account totals and write the detail line only | TIRC-BR-008 |
| No | No | **Gap:** No rule says what happens if the first transaction's card number equals the initial current card value; the heading is only described as written for the first transaction reported. | |


## Design notes

- TIRC-BR-001: Run as a scheduled batch job that takes the reporting date range as a parameter, streams the transactions in order, resolves account, type and category by keyed lookups against the reference data, and writes the report as an output document.

## Open questions

- SME-047: The transaction report's preparation step selects a fixed period (2022-01-01 to 2022-07-06), but the report step takes its dates from the date parameter file. Should the period come from one place, and if so, which one? (Business reporting owner) On TIRC-BR-004, TIRC-BR-003, TIRC-BR-008, TIRC-BR-005, TIRC-BR-002, TIRC-BR-007, TIRC-BR-011, TIRC-BR-009, TIRC-BR-010.
- SME-048: When the transaction report meets a transaction outside the report period, should it skip that transaction and carry on? Today it stops reading altogether, even though the input is sorted by card, not by date. Is the input guaranteed to be sorted or filtered by date? (Finance reporting SME) On TIRC-BR-004, TIRC-BR-003, TIRC-BR-008, TIRC-BR-005, TIRC-BR-002, TIRC-BR-007, TIRC-BR-011, TIRC-BR-009, TIRC-BR-010.
- SME-049: At the end of the transaction report, should an 'Account Total' line be printed for the last card? (Business reporting owner) On TIRC-BR-004, TIRC-BR-003, TIRC-BR-008, TIRC-BR-005, TIRC-BR-002, TIRC-BR-007, TIRC-BR-011, TIRC-BR-009, TIRC-BR-010.
- SME-050: At the end of the transaction report, the last transaction's amount is added to the page and account totals a second time. Is it counted twice, and what should the totals include? (Business reporting owner) On TIRC-BR-004, TIRC-BR-003, TIRC-BR-008, TIRC-BR-005, TIRC-BR-002, TIRC-BR-007, TIRC-BR-011, TIRC-BR-009, TIRC-BR-010.
- SME-051: Reviewers disagreed on priority. Is the rule for the transaction report's final page and grand totals critical to the system's core purpose, or costly if it is wrong? (Finance reporting SME) On TIRC-BR-011.
- DEF-016: Is this intended? The account total for the last card in the file is never written: at end of file the program writes only the page and grand totals, so the final account's 'Account Total' line is missing. (Subject-matter expert) On TIRC-BR-007.
- DEF-017: Is this intended? The last transaction's amount is counted twice in the final page total and the grand total, because the end-of-file branch adds the amount of the record that was already reported. (Subject-matter expert) On TIRC-BR-011.
- DEF-018: Is this intended? Pages do not reliably break every 20 lines: the line count also goes up by 2 for account-total lines, so it can step over a multiple of 20 (for example from 19 to 21), and that page then runs on to the next multiple. (Subject-matter expert) On TIRC-BR-009, TIRC-BR-010.
- DEF-126: Is this intended? The program's own date-range check does not skip out-of-range transactions: its NEXT SENTENCE ends the whole reading loop, so one out-of-range record would end the report without totals. In practice the JCL sort step has already filtered by date. (Subject-matter expert) On TIRC-BR-008.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (18 in all).