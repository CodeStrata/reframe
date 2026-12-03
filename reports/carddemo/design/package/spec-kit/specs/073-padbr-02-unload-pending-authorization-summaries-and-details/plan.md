# Implementation plan: Unload pending authorization summaries and details to GSAM files (PADBR-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as scheduled job.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

No screens: it runs as scheduled job.

## Data model

- CIPAUDTY (working storage of DBUNLDGS): see data-contracts.md.
- CIPAUSMY (working storage of DBUNLDGS): see data-contracts.md.
- IMSFUNCS (working storage of DBUNLDGS): see data-contracts.md.
- PADFLPCB (working storage of DBUNLDGS): see data-contracts.md.
- PASFLPCB (working storage of DBUNLDGS): see data-contracts.md.
- PAUTBPCB (working storage of DBUNLDGS): see data-contracts.md.

## Design notes

- PADBR-BR-003: A scheduled batch job that runs the summary-and-detail backup against the pending authorization store; no run-time parameters are needed.
- PADBR-BR-004: Read the pending authorization summaries and details with non-blocking, read-only access (for example a consistent snapshot read), so that online authorization processing and other jobs keep working during the backup.
- PADBR-BR-005: Two output targets, a summary file and a detail file, that already exist before the run, are written only by this job while it runs, and are retained (not cleaned up) whatever the outcome.
- PADBR-BR-009: For each summary that is backed up, iterate its child authorization details in stored order and write each one to the detail file right after its summary, so the details stay grouped under their parent.
- PADBR-BR-010: When a summary has no more details, end that summary's detail loop, log 'CHILD SEG FLAG GE : ' with the end-of-details flag, and move on to the next summary.

## Decision tables

#### GSAM unload of summaries and details (DBUNLDGS)

| Summary read status | Account ID (PA-ACCT-ID) is a valid number | Detail read status | Unload action | Rule |
|---|---|---|---|---|
| blank | yes | - | Write summary to PASFLPCB, then unload its details | PADBR-BR-007 |
| blank | no | - | Skip summary and its details without a message; read next summary | PADBR-BR-008 |
| blank | yes | blank | Write detail to PADFLPCB | PADBR-BR-009 |
| blank | yes | 'GE' | Stop details for this summary, display 'CHILD SEG FLAG GE : ', read next summary | PADBR-BR-010 |
| other than blank | - | - | **Gap:** No rule says what the unload does when reading the next summary returns a non-blank status (end of database or an error). | |
| blank | yes | other than blank or 'GE' | **Gap:** No rule says what the unload does when reading a detail returns a status other than blank or 'GE'. | |

