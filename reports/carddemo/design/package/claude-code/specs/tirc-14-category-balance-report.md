# Category balance report (TIRC-C14)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Transaction Inquiry Reporting and Consolidation · runs as scheduled job · risk high

## Introduction

A scheduled job prints, for finance users, every account's balance for each transaction type and category. Lines are ordered by account, then type, then category. Each run replaces the previous report, and the report must never be left partly written: it is kept only when the run succeeds.

**User story:** As a finance user, I want a printed report of transaction category balances sorted by account, type and category, so that I can review balances per category for each account.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TIRC-C14-N-01**: The system shall produce a category balance report from a current copy of all transaction category balances, replacing any earlier report, and list the balances in ascending order of account, then transaction type code, then transaction category code. (restates TIRC-REQ-F-147, TIRC-REQ-F-148)
- **TIRC-C14-N-02**: The system shall print each balance on one line: account id, transaction type code and transaction category code separated by single spaces, then a space and the balance as nine digits, a decimal point and two decimals with no sign (TTTTTTTTT.TT), followed by nine spaces. (restates TIRC-REQ-F-149)
- **TIRC-C14-N-03**: The system shall keep the category balance report only when the report run succeeds, and shall leave no report from a failed run. (restates TIRC-REQ-F-150)

## Requirements

### Requirement 1: TIRC-REQ-F-147 (design note)

**Business need (TIRC-C14-N-01):** The system shall produce a category balance report from a current copy of all transaction category balances, replacing any earlier report, and list the balances in ascending order of account, then transaction type code, then transaction category code.

**As built today:** The system shall first delete any existing category balance report, then unload the transaction category balance file into a new generation of the 50-byte category balance backup.

#### Acceptance criteria

1. The system shall first delete any existing category balance report, then unload the transaction category balance file into a new generation of the 50-byte category balance backup. (rules TIRC-BR-146)
2. GIVEN existing TCATBALF.REPT: present from yesterday WHEN the Category Balance Report job processes these inputs THEN The old report is deleted and a new TCATBALF.BKUP(+1) generation is written from the VSAM balance file. (TIRC-C14-AC-01; TIRC-BR-146)

### Requirement 2: TIRC-REQ-F-148 (formatting)

**Business need (TIRC-C14-N-01):** The system shall produce a category balance report from a current copy of all transaction category balances, replacing any earlier report, and list the balances in ascending order of account, then transaction type code, then transaction category code.

**As built today:** The system shall sort the category balance backup records in ascending order of account id, then transaction type code, then transaction category code.

#### Acceptance criteria

1. The system shall sort the category balance backup records in ascending order of account id, then transaction type code, then transaction category code. (rules TIRC-BR-147)
2. GIVEN records: account 00000000002 type 01 cat 0001; account 00000000001 type 02 cat 0005; account 00000000001 type 01 cat 0003 WHEN the Category Balance Report job processes these inputs THEN Report order: 00000000001/01/0003, 00000000001/02/0005, 00000000002/01/0001. (TIRC-C14-AC-02; TIRC-BR-147)

### Requirement 3: TIRC-REQ-F-149 (formatting)

**Business need (TIRC-C14-N-02):** The system shall print each balance on one line: account id, transaction type code and transaction category code separated by single spaces, then a space and the balance as nine digits, a decimal point and two decimals with no sign (TTTTTTTTT.TT), followed by nine spaces.

**As built today:** The system shall print each balance as one line of account id, type code and category code separated by single spaces, a space, the balance edited as nine digits, a decimal point and two decimals (TTTTTTTTT.TT, no sign), then nine spaces.

#### Acceptance criteria

1. The system shall print each balance as one line of account id, type code and category code separated by single spaces, a space, the balance edited as nine digits, a decimal point and two decimals (TTTTTTTTT.TT, no sign), then nine spaces. (rules TIRC-BR-148)
2. GIVEN a category balance for account id 00000000001, transaction type code 01, transaction category code 0001, with balance 1234.56 WHEN the category balance report is produced THEN the report holds the line '00000000001 01 0001 000001234.56' followed by nine spaces (TIRC-C14-AC-03; TIRC-BR-148)
3. GIVEN a category balance for account id 00000000002, transaction type code 02, transaction category code 0003, with balance -25.50 WHEN the category balance report is produced THEN the balance is printed as '000000025.50' with no sign, and the line is '00000000002 02 0003 000000025.50' followed by nine spaces (TIRC-C14-AC-04; TIRC-BR-148)

### Requirement 4: TIRC-REQ-F-150 (formatting)

**Business need (TIRC-C14-N-03):** The system shall keep the category balance report only when the report run succeeds, and shall leave no report from a failed run.

**As built today:** When the category balance report step ends, the system shall catalogue the report on success and delete it on failure.

#### Acceptance criteria

1. When the category balance report step ends, the system shall catalogue the report on success and delete it on failure. (rules TIRC-BR-148)
2. GIVEN the category balance report step runs WHEN the step ends successfully THEN the new category balance report is kept and available (TIRC-C14-AC-05; TIRC-BR-148)
3. GIVEN the category balance report step runs WHEN the step fails THEN the report it was writing is deleted, and no category balance report from this run remains (TIRC-C14-AC-06; TIRC-BR-148)

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TIRC-BR-146 | Produce sorted category balance report | design note | THE Category Balance Report job SHALL first delete any existing category balance report (AWS.M2.CARDDEMO.TCATBALF.REPT), then unload the transaction category balance file into a new generation of the 50-byte backup (AWS.M2.CARDDEMO.TCATBALF.BKUP). | medium | app/jcl/PRTCATBL.jcl:19-63, app/proc/REPROC.prc:21-28, app/cpy/CVTRA01Y.cpy:4-10 |
| TIRC-BR-147 | Produce sorted category balance report | formatting | THE Category Balance Report job SHALL sort the backup records in ascending order of account id, then transaction type code, then transaction category code. | medium | app/jcl/PRTCATBL.jcl:19-63, app/proc/REPROC.prc:21-28, app/cpy/CVTRA01Y.cpy:4-10 |
| TIRC-BR-148 | Produce sorted category balance report | formatting | THE Category Balance Report job SHALL print each balance as one line: account id, type code and category code separated by single spaces, a space, the balance edited as nine digits, a decimal point and two decimals (TTTTTTTTT.TT, no sign), then nine spaces; the report is catalogued on success and deleted on failure. | medium | app/jcl/PRTCATBL.jcl:19-63, app/proc/REPROC.prc:21-28, app/cpy/CVTRA01Y.cpy:4-10 |

### Worked examples

- TIRC-BR-146: existing TCATBALF.REPT = present from yesterday → The old report is deleted and a new TCATBALF.BKUP(+1) generation is written from the VSAM balance file.
- TIRC-BR-147: records = account 00000000002 type 01 cat 0001; account 00000000001 type 02 cat 0005; account 00000000001 type 01 cat 0003 → Report order: 00000000001/01/0003, 00000000001/02/0005, 00000000002/01/0001.

## Decision tables

None.

## Design notes

- TIRC-BR-146: Before reporting, the job removes the previous category balance report. It then takes a point-in-time snapshot of all category balance records and keeps it as a new version beside the earlier snapshots. The report is built from that snapshot, not from the live balances.

## Open questions

- SME-269: The category balance report is documented as filtering by a parameter date and sorting by card number. In practice it applies no filter and sorts by account, transaction type and category. Which behavior should the new report have? (Business reporting owner) On TIRC-BR-148.
- SME-270: On the category balance report, how should negative balances be shown, and should leading zeros be suppressed on small balances? (Business reporting owner) On TIRC-BR-148.
- DEF-130: Is this intended? The edit mask TTTTTTTTT.TT has no sign, so a negative category balance prints as positive. The OUTREC line also adds up to 41 bytes (11+1+2+1+4+1+12+9), but the report file is defined as 40 bytes, so depending on the sort options the last byte is cut off or the step fails. The step comment speaks of filtering by a parm date and sorting by card number, which the step does not do. (Subject-matter expert) On TIRC-BR-148.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (6 in all).
