# Implementation plan: Confirm and submit the report job (TIRC-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Transaction reports (S-REPORT-REQUEST)

Submit a monthly, yearly or custom date-range transaction report for printing, confirmed in a dialog.

Prototype: `ui-reference/index.html#/S-REPORT-REQUEST`. Replaces the legacy screens CORPT0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Result | message | Success (green, icon and text): '<period> report submitted for printing ...'. Failure: 'Unable to Write TDQ (JOBS)...'. Other keys do nothing (no 'Invalid key pressed' message) |  |  | TIRC-REQ-F-042, TIRC-REQ-F-043 |
| Submit the <period> report for printing? | dialog | Report period and dates. 'Submit' (Enter) or 'Cancel' (Esc: clears and submits nothing). Replaces typing Y/N, so the message that a typed value is not a valid value to confirm cannot occur |  |  | TIRC-REQ-F-036, TIRC-REQ-F-037, TIRC-REQ-F-038 |
| Submit | button | Submits the transaction report job with the period start and end dates |  |  | TIRC-REQ-F-040, TIRC-REQ-F-041 |


## Data model

- COCOM01Y (working storage of CORPT00C): see data-contracts.md.
- COTTL01Y (working storage of CORPT00C): see data-contracts.md.
- CSDAT01Y (working storage of CORPT00C): see data-contracts.md.
- CSMSG01Y (working storage of CORPT00C): see data-contracts.md.
- CVTRA05Y (working storage of CORPT00C): see data-contracts.md.

## Design notes

- TIRC-BR-038: Submit the report as a parameterised job run of the transaction report (filter by date range, then the daily transaction report), passing the start and end dates as job parameters.
- TIRC-BR-039: Hand the job request to the batch scheduler or job queue as one message, and report failure to the user if it cannot be enqueued. No line-by-line job text is needed.

## Decision tables

#### Confirmation value handling

| Confirmation value | Submission result | Rule |
|---|---|---|
| Blank | Show 'Please confirm to print the <report name> report...', cursor on confirmation, submit nothing | TIRC-BR-034 |
| 'Y' or 'y' | Submit the report job | TIRC-BR-035 |
| 'N' or 'n' | Clear every field, show screen with no message, submit nothing | TIRC-BR-036 |
| Any other value | Show '"<value>" is not a valid value to confirm...', cursor on confirmation, submit nothing | TIRC-BR-037 |

