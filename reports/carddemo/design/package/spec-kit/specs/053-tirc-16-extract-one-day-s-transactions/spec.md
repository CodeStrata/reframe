# Feature specification: Extract one day's transactions

**Feature:** TIRC-C16 · Transaction Inquiry Reporting and Consolidation · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TIRC-C16)

As an operations user, I want the transactions for one processing day extracted from the latest backup and ordered by card, so that a daily transaction file is available for downstream processing.

For downstream processing, a scheduled job takes from the latest transaction backup the transactions processed on one day (the job fixes that day as 2022-06-02) and orders them by card number. It must select exactly that day's transactions, and it must never hand on a partly written daily file.

**Acceptance scenarios:**

1. **Given** Processing timestamp: 2022-06-02-10.15.00.000000; Card number: 4111111111111111, **when** the extract job processes these inputs, **then** The transaction is included in the daily file, placed in card number order. (TIRC-C16-AC-01)
2. **Given** Processing timestamp: 2022-06-03-09.00.00.000000, **when** the extract job processes these inputs, **then** The transaction is left out of the daily file. (TIRC-C16-AC-02)
3. **Given** Sort step outcome: completes normally, **when** the extract job processes these inputs, **then** A new generation of AWS.M2.CARDDEMO.TRANSACT.DALY is catalogued. (TIRC-C16-AC-03)
4. **Given** Sort step outcome: abends, **when** the extract job processes these inputs, **then** The new daily file generation is deleted. (TIRC-C16-AC-04)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TIRC-C16-N-01**: The system shall produce a daily transaction file that holds only the transactions from the latest backup whose processing date is the extract day ('2022-06-02'), ordered by card number ascending, in the same transaction record format as the backup. (restates TIRC-REQ-F-154, TIRC-REQ-F-155)
- **TIRC-C16-N-02**: The system shall make a new daily transaction file available only when the extract completes normally, and shall discard it when the extract fails. (restates TIRC-REQ-F-155, TIRC-REQ-F-156)

## Requirements

### Functional requirements

- **TIRC-REQ-F-154** (business rule): The system shall produce a daily transaction file that holds only the transactions from the latest backup whose processing date is the extract day ('2022-06-02'), ordered by card number ascending, in the same transaction record format as the backup. *As built today:* When the daily transaction extract runs, the system shall take from the latest transaction backup generation only the transactions whose processing date (first 10 characters of the processing timestamp) equals the fixed date '2022-06-02', sorted by card number ascending. Rules: TIRC-BR-151.
- **TIRC-REQ-F-155** (design note): The system shall produce a daily transaction file that holds only the transactions from the latest backup whose processing date is the extract day ('2022-06-02'), ordered by card number ascending, in the same transaction record format as the backup. The system shall make a new daily transaction file available only when the extract completes normally, and shall discard it when the extract fails. *As built today:* The system shall write the selected transactions to a new generation of the daily transaction file with the same record format as the backup. Rules: TIRC-BR-152.
- **TIRC-REQ-F-156** (design note): The system shall make a new daily transaction file available only when the extract completes normally, and shall discard it when the extract fails. *As built today:* When the extract step ends normally, the system shall catalogue the new daily transaction generation, and if the step fails, the system shall delete it. Rules: TIRC-BR-152.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TIRC-BR-151 | Extract one day's transactions sorted by card | business rule | WHEN the daily transaction extract runs, THE extract job SHALL take from the latest transaction backup generation (AWS.M2.CARDDEMO.TRANSACT.BKUP) only the transactions whose processing date (first 10 characters of the processing timestamp) equals the fixed date '2022-06-02', and write them sorted by card number ascending. | medium | samples/jcl/SORTTEST.jcl:19-35, app/cpy/CVTRA05Y.cpy:5-17 |
| TIRC-BR-152 | Extract one day's transactions sorted by card | design note | THE extract job SHALL write the selected transactions to a new generation of the daily transaction file (AWS.M2.CARDDEMO.TRANSACT.DALY) with the same record format as the backup, cataloguing it when the step ends normally and deleting it if the step fails. | medium | samples/jcl/SORTTEST.jcl:19-35, app/cpy/CVTRA05Y.cpy:5-17 |

### Key entities

None found in the source.

### Needs clarification

- SME-276: The daily transaction extract uses a run date fixed at 2022-06-02. Should the new extract take the run date as a runtime parameter, or from the business calendar? (Batch operations team) On TIRC-BR-152.
- SME-277: In the daily transaction extract, which is sorted by card number, must transactions with the same card number stay in their original input order? (Business analyst, transaction reporting) On TIRC-BR-152.
- DEF-134: Confirm this is deliberate: The selection date is hard-coded as '2022-06-02' (named PARM-DATE but not a parameter), so the job always extracts the same day regardless of when it runs. (Subject-matter expert) On TIRC-BR-152.

### Decision table gaps

None.
