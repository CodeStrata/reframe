# Transaction report for a period (TIRC-C17)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Transaction Inquiry Reporting and Consolidation · runs as scheduled job · risk high

## Introduction

Business users get a formatted report of the transactions processed between a start date and an end date, ordered by card. They request it from the Transaction reports screen, or it runs on its own over a standing period. It must include exactly the transactions processed on or between the two dates, taken from a fresh copy of all transactions. A failed stage must never leave partial output for later stages or users.

**User story:** As a business user, I want a formatted report of the transactions processed between a start and end date, ordered by card, so that I can review transaction activity for the period.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TIRC-C17-N-01**: The system shall build each transaction report from a fresh, complete copy of all transactions taken at the start of the run. (restates TIRC-REQ-F-157)
- **TIRC-C17-N-02**: The system shall report only the transactions whose processing date is on or after the start date and on or before the end date, ordered by card number ascending, and shall show each with its card's cross-reference, transaction type and transaction category details for the report period. (restates TIRC-REQ-F-158, TIRC-REQ-F-161)
- **TIRC-C17-N-03**: When a user requests the report from the Transaction reports screen, the system shall use the start and end dates the user entered both to select the transactions and on the report itself. (restates TIRC-REQ-F-160)
- **TIRC-C17-N-04**: When the report runs without a user request, the system shall select transactions from 2022-01-01 to 2022-07-06 and print the report with the stored report dates. (restates TIRC-REQ-F-159)
- **TIRC-C17-N-05**: The system shall make each stage's output of the report run (backup copy, period selection, report) available only when that stage completes normally, so later stages work only from complete output, and shall discard a stage's output when that stage fails. (restates TIRC-REQ-F-162, TIRC-REQ-F-163)

## Requirements

### Requirement 1: TIRC-REQ-F-157 (design note)

**Business need (TIRC-C17-N-01):** The system shall build each transaction report from a fresh, complete copy of all transactions taken at the start of the run.

**As built today:** The system shall first copy every record of the transaction master into a new generation of the transaction backup of fixed-length 350-byte records, using the copy instruction REPROCT from the control library.

#### Acceptance criteria

1. The system shall first copy every record of the transaction master into a new generation of the transaction backup of fixed-length 350-byte records, using the copy instruction REPROCT from the control library. (rules TIRC-BR-153)
2. GIVEN transaction master records: 1,200 WHEN the transaction report job processes these inputs THEN A new backup generation AWS.M2.CARDDEMO.TRANSACT.BKUP(+1) holds the same 1,200 records, each 350 bytes long. (TIRC-C17-AC-01; TIRC-BR-153)

### Requirement 2: TIRC-REQ-F-158 (business rule)

**Business need (TIRC-C17-N-02):** The system shall report only the transactions whose processing date is on or after the start date and on or before the end date, ordered by card number ascending, and shall show each with its card's cross-reference, transaction type and transaction category details for the report period.

**As built today:** When the new transaction backup has been produced, the system shall keep only transactions whose processing date (first 10 characters of the processing timestamp) is on or after the start date and on or before the end date, sort them by card number ascending, and write them to a new generation of the daily transactions with the same record layout as the backup.

#### Acceptance criteria

1. When the new transaction backup has been produced, the system shall keep only transactions whose processing date (first 10 characters of the processing timestamp) is on or after the start date and on or before the end date, sort them by card number ascending, and write them to a new generation of the daily transactions with the same record layout as the backup. (rules TIRC-BR-154, TIRC-BR-155)
2. GIVEN start date: '2022-01-01'; end date: '2022-07-06'; processing timestamp: 2022-07-06-14.20.00.000000 WHEN the transaction report job processes these inputs THEN The transaction is kept, because its processing date 2022-07-06 equals the end date. (TIRC-C17-AC-02; TIRC-BR-154)
3. GIVEN start date: '2022-01-01'; processing timestamp: 2021-12-31-23.59.00.000000 WHEN the transaction report job processes these inputs THEN The transaction is left out of the daily transactions. (TIRC-C17-AC-03; TIRC-BR-154)

### Requirement 3: TIRC-REQ-F-159 (business rule)

**Business need (TIRC-C17-N-04):** When the report runs without a user request, the system shall select transactions from 2022-01-01 to 2022-07-06 and print the report with the stored report dates.

**As built today:** When the report job is run on its own, the system shall filter with the start date '2022-01-01' and end date '2022-07-06' and print the report using the dates held in the date-parameter file.

#### Acceptance criteria

1. When the report job is run on its own, the system shall filter with the start date '2022-01-01' and end date '2022-07-06' and print the report using the dates held in the date-parameter file. (rules TIRC-BR-156, TIRC-BR-157)
2. GIVEN submitted from: TRANREPT job run directly WHEN the filter processes these inputs THEN Only transactions processed from 2022-01-01 to 2022-07-06 are selected. (TIRC-C17-AC-05; TIRC-BR-156)
3. GIVEN submitted from: TRANREPT job run directly WHEN the submitted job processes these inputs THEN The report program reads its dates from AWS.M2.CARDDEMO.DATEPARM. (TIRC-C17-AC-07; TIRC-BR-157)

### Requirement 4: TIRC-REQ-F-160 (business rule)

**Business need (TIRC-C17-N-03):** When a user requests the report from the Transaction reports screen, the system shall use the start and end dates the user entered both to select the transactions and on the report itself.

**As built today:** When the report is requested from the transaction reports screen, the system shall replace the date-parameter file with the start and end dates the user entered and use those dates for the filter.

#### Acceptance criteria

1. When the report is requested from the transaction reports screen, the system shall replace the date-parameter file with the start and end dates the user entered and use those dates for the filter. (rules TIRC-BR-157, TIRC-BR-156)
2. GIVEN submitted from: reports screen; start date: 2022-05-01; end date: 2022-05-31 WHEN the filter processes these inputs THEN Only transactions processed in May 2022 are selected. (TIRC-C17-AC-06; TIRC-BR-156)

### Requirement 5: TIRC-REQ-F-161 (design note)

**Business need (TIRC-C17-N-02):** The system shall report only the transactions whose processing date is on or after the start date and on or before the end date, ordered by card number ascending, and shall show each with its card's cross-reference, transaction type and transaction category details for the report period.

**As built today:** When the filtered, card-ordered daily transactions have been produced, the system shall run the transaction report on the daily transactions with the card cross-reference, transaction type, transaction category and date-parameter files, writing a new generation of the transaction report of 133-byte lines.

#### Acceptance criteria

1. When the filtered, card-ordered daily transactions have been produced, the system shall run the transaction report on the daily transactions with the card cross-reference, transaction type, transaction category and date-parameter files, writing a new generation of the transaction report of 133-byte lines. (rules TIRC-BR-158)
2. GIVEN daily transactions: 350 records for 2022-01-01 to 2022-07-06 WHEN the transaction report job processes these inputs THEN CBTRN03C writes a new generation AWS.M2.CARDDEMO.TRANREPT(+1) of 133-byte report lines. (TIRC-C17-AC-08; TIRC-BR-158)

### Requirement 6: TIRC-REQ-F-162 (error handling)

**Business need (TIRC-C17-N-05):** The system shall make each stage's output of the report run (backup copy, period selection, report) available only when that stage completes normally, so later stages work only from complete output, and shall discard a stage's output when that stage fails.

**As built today:** When a step of the transaction report job (backup copy, filter-and-sort, or report) ends normally, the system shall catalog that step's new generation so later steps can read it.

#### Acceptance criteria

1. When a step of the transaction report job (backup copy, filter-and-sort, or report) ends normally, the system shall catalog that step's new generation so later steps can read it. (rules TIRC-BR-159, TIRC-BR-155, TIRC-BR-160)
2. GIVEN copy step result: ends normally WHEN the transaction report job processes these inputs THEN The new backup generation is cataloged and used as input to the filter-and-sort step. (TIRC-C17-AC-10; TIRC-BR-159)

### Requirement 7: TIRC-REQ-F-163 (error handling)

**Business need (TIRC-C17-N-05):** The system shall make each stage's output of the report run (backup copy, period selection, report) available only when that stage completes normally, so later stages work only from complete output, and shall discard a stage's output when that stage fails.

**As built today:** If a step of the transaction report job (backup copy, filter-and-sort, or report) fails, then the system shall delete that step's new generation.

#### Acceptance criteria

1. If a step of the transaction report job (backup copy, filter-and-sort, or report) fails, then the system shall delete that step's new generation. (rules TIRC-BR-159, TIRC-BR-155, TIRC-BR-160)
2. GIVEN sort step result: abends WHEN the transaction report job processes these inputs THEN AWS.M2.CARDDEMO.TRANSACT.DALY(+1) is deleted. (TIRC-C17-AC-04; TIRC-BR-155)
3. GIVEN copy step result: abends WHEN the transaction report job processes these inputs THEN The new generation of AWS.M2.CARDDEMO.TRANSACT.BKUP is deleted and not cataloged. (TIRC-C17-AC-09; TIRC-BR-159)
4. GIVEN report step result: abends WHEN the transaction report job processes these inputs THEN AWS.M2.CARDDEMO.TRANREPT(+1) is deleted. (TIRC-C17-AC-11; TIRC-BR-160)

## Screens and components

No screens: it runs as scheduled job. Also in its journeys, with nothing of this capability: Transaction reports (S-REPORT-REQUEST).

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TIRC-BR-153 | Back up the processed transaction master | design note | THE transaction report job SHALL first copy every record of the transaction master (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS) into a new generation of the transaction backup (AWS.M2.CARDDEMO.TRANSACT.BKUP) of fixed-length 350-byte records, using the copy instruction REPROCT from the control library AWS.M2.CARDDEMO.CNTL. | medium | app/jcl/TRANREPT.jcl:20-33, app/proc/TRANREPT.prc:18-31, app/proc/REPROC.prc:18-29, app/ctl/REPROCT.ctl:15 |
| TIRC-BR-154 | Select period transactions ordered by card | business rule | WHEN the new transaction backup has been produced, THE transaction report job SHALL keep only transactions whose processing date (first 10 characters of the processing timestamp) is on or after the start date and on or before the end date, sort them by card number ascending, and write them to a new generation of the daily transactions (AWS.M2.CARDDEMO.TRANSACT.DALY). | medium | app/jcl/TRANREPT.jcl:34-55, app/proc/TRANREPT.prc:32-53, app/cpy/CVTRA05Y.cpy:4-18, app/cbl/CORPT00C.cbl:97-114 |
| TIRC-BR-155 | Select period transactions ordered by card | error handling | WHEN the filter-and-sort step fails, THE transaction report job SHALL delete the new daily transactions generation; WHEN it ends normally, THE job SHALL catalog it, with the same record layout as the backup. | medium | app/jcl/TRANREPT.jcl:34-55, app/proc/TRANREPT.prc:32-53, app/cpy/CVTRA05Y.cpy:4-18, app/cbl/CORPT00C.cbl:97-114 |
| TIRC-BR-156 | Select period transactions ordered by card | business rule | WHEN the job is run on its own, THE filter SHALL use the start date '2022-01-01' and end date '2022-07-06'; WHEN it is submitted from the transaction reports screen, THE filter SHALL use the start and end dates the user entered. | medium | app/jcl/TRANREPT.jcl:34-55, app/proc/TRANREPT.prc:32-53, app/cpy/CVTRA05Y.cpy:4-18, app/cbl/CORPT00C.cbl:97-114 |
| TIRC-BR-157 | Produce the formatted transaction report | business rule | WHEN the report is requested from the transaction reports screen, THE submitted job SHALL replace the date-parameter file (AWS.M2.CARDDEMO.DATEPARM) with the start and end dates the user entered; WHEN the job is run on its own, THE report SHALL use the dates held in AWS.M2.CARDDEMO.DATEPARM. | medium | app/jcl/TRANREPT.jcl:56-80, app/proc/TRANREPT.prc:54-78, app/cbl/CORPT00C.cbl:116-123 |
| TIRC-BR-158 | Produce the formatted transaction report | design note | WHEN the filtered, card-ordered daily transactions have been produced, THE transaction report job SHALL run the transaction report program (CBTRN03C) on the daily transactions (AWS.M2.CARDDEMO.TRANSACT.DALY) with the card cross-reference, transaction type, transaction category and date-parameter files, writing a new generation of the transaction report (AWS.M2.CARDDEMO.TRANREPT) of 133-byte lines. | medium | app/jcl/TRANREPT.jcl:56-80, app/proc/TRANREPT.prc:54-78, app/cbl/CORPT00C.cbl:116-123 |
| TIRC-BR-159 | Back up the processed transaction master | error handling | WHEN the backup copy step fails, THE transaction report job SHALL delete the new backup generation; WHEN it ends normally, THE job SHALL catalog it so the later steps can read it. | medium | app/jcl/TRANREPT.jcl:20-33, app/proc/TRANREPT.prc:18-31, app/proc/REPROC.prc:18-29, app/ctl/REPROCT.ctl:15 |
| TIRC-BR-160 | Produce the formatted transaction report | error handling | WHEN the report step fails, THE transaction report job SHALL delete the new report generation; WHEN it ends normally, THE job SHALL catalog it. | medium | app/jcl/TRANREPT.jcl:56-80, app/proc/TRANREPT.prc:54-78, app/cbl/CORPT00C.cbl:116-123 |

### Worked examples

- TIRC-BR-153: transaction master records = 1,200 → A new backup generation AWS.M2.CARDDEMO.TRANSACT.BKUP(+1) holds the same 1,200 records, each 350 bytes long.
- TIRC-BR-154: start date = '2022-01-01'; end date = '2022-07-06'; processing timestamp = 2022-07-06-14.20.00.000000 → The transaction is kept, because its processing date 2022-07-06 equals the end date.
- TIRC-BR-154: start date = '2022-01-01'; processing timestamp = 2021-12-31-23.59.00.000000 → The transaction is left out of the daily transactions.
- TIRC-BR-155: sort step result = abends → AWS.M2.CARDDEMO.TRANSACT.DALY(+1) is deleted.
- TIRC-BR-156: submitted from = TRANREPT job run directly → Only transactions processed from 2022-01-01 to 2022-07-06 are selected.
- TIRC-BR-156: submitted from = reports screen; start date = 2022-05-01; end date = 2022-05-31 → Only transactions processed in May 2022 are selected.
- TIRC-BR-157: submitted from = TRANREPT job run directly → The report program reads its dates from AWS.M2.CARDDEMO.DATEPARM.
- TIRC-BR-158: daily transactions = 350 records for 2022-01-01 to 2022-07-06 → CBTRN03C writes a new generation AWS.M2.CARDDEMO.TRANREPT(+1) of 133-byte report lines.
- TIRC-BR-159: copy step result = abends → The new generation of AWS.M2.CARDDEMO.TRANSACT.BKUP is deleted and not cataloged.
- TIRC-BR-159: copy step result = ends normally → The new backup generation is cataloged and used as input to the filter-and-sort step.
- TIRC-BR-160: report step result = abends → AWS.M2.CARDDEMO.TRANREPT(+1) is deleted.

## Decision tables

#### Transaction report job step outcomes

| Job step | Step outcome | What happens to the step's new generation | Rule |
|---|---|---|---|
| Backup copy | Ends normally | Catalog the new backup generation | TIRC-BR-159 |
| Backup copy | Fails | Delete the new backup generation | TIRC-BR-159 |
| Filter-and-sort | Ends normally | Catalog the new daily transactions generation | TIRC-BR-155 |
| Filter-and-sort | Fails | Delete the new daily transactions generation | TIRC-BR-155 |
| Report | Ends normally | Catalog the new report generation | TIRC-BR-160 |
| Report | Fails | Delete the new report generation | TIRC-BR-160 |


## Design notes

- TIRC-BR-153: The first step of the report run takes a full point-in-time export of the transaction store into a new, versioned transaction backup in the full transaction record layout. This is the same snapshot the standalone backup job takes, and it can share that job's implementation.
- TIRC-BR-158: The report step reads the card-ordered transactions for the period. For each one it looks up the card cross-reference by card number and the transaction type and category descriptions by their codes, and it takes the report period from the stored report dates. It writes a new version of the report as printable lines 133 characters wide.

## Open questions

- SME-047: The transaction report's preparation step selects a fixed period (2022-01-01 to 2022-07-06), but the report step takes its dates from the date parameter file. Should the period come from one place, and if so, which one? (Business reporting owner) On TIRC-BR-159, TIRC-BR-160, TIRC-BR-156.
- SME-048: When the transaction report meets a transaction outside the report period, should it skip that transaction and carry on? Today it stops reading altogether, even though the input is sorted by card, not by date. Is the input guaranteed to be sorted or filtered by date? (Finance reporting SME) On TIRC-BR-159, TIRC-BR-160, TIRC-BR-156.
- SME-049: At the end of the transaction report, should an 'Account Total' line be printed for the last card? (Business reporting owner) On TIRC-BR-159, TIRC-BR-160, TIRC-BR-156.
- SME-050: At the end of the transaction report, the last transaction's amount is added to the page and account totals a second time. Is it counted twice, and what should the totals include? (Business reporting owner) On TIRC-BR-159, TIRC-BR-160, TIRC-BR-156.
- DEF-133: Confirm this is deliberate: The standalone job hard-codes the period '2022-01-01' to '2022-07-06', so running TRANREPT directly always reports that fixed 2022 period; the '//Date' markers show the dates are meant to be edited by hand or overridden by the reports screen. (Subject-matter expert) On TIRC-BR-156.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (11 in all).
