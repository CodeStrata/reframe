# Requirements: Transaction report for a period (TIRC-C17)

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
