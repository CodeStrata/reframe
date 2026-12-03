# Implementation plan: Request a transaction report for a period (TIRC-C03)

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
| Report period | radio | Monthly (current month) / Yearly (current year) / Custom date range | One must be chosen: 'Select a report type to print report...' |  | TIRC-REQ-F-020, TIRC-REQ-F-024, TIRC-REQ-F-025 |
| Start date | date | Shown and required only for Custom; YYYY-MM-DD | Required for Custom: each missing part is reported ('Start Date - Month can NOT be empty...', likewise Day and Year). Month 1-12, day 1-31, numeric year: 'Start Date - Not a valid Month...', likewise Day and Year. Real calendar date: 'Start Date - Not a valid date...' |  | TIRC-REQ-F-029, TIRC-REQ-F-030, TIRC-REQ-F-031 |
| End date | date | Shown and required only for Custom; YYYY-MM-DD | Required for Custom: each missing part is reported ('End Date - Month can NOT be empty...', likewise Day and Year). Month 1-12, day 1-31, numeric year: 'End Date - Not a valid Month...', likewise Day and Year. Real calendar date: 'End Date - Not a valid date...' |  | TIRC-REQ-F-029, TIRC-REQ-F-033 |
| Submit report | button | Checks the choice and dates, then opens the confirmation dialog |  |  | TIRC-REQ-F-021 |
| Result | message | Success (green, icon and text): '<period> report submitted for printing ...'. Failure: 'Unable to Write TDQ (JOBS)...'. Other keys do nothing (no 'Invalid key pressed' message) |  |  | TIRC-REQ-F-023 |
| Submit | button | Submits the transaction report job with the period start and end dates |  |  | TIRC-REQ-F-035 |

### Application header and navigation (S-APP-SHELL)

New shared frame shown once around every screen: the application title, today's date and time, the signed-on user and the main navigation. Replaces the transaction, program, title, date and time fields every legacy screen repeated and the F3 return to the main menu.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Signed in as | display | Signed-on user ID with a Sign out link; a screen opened without a session goes to sign-on |  |  | TIRC-REQ-F-019 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TIRC-BR-019 Report screen entry, exit and key handling: an exit key.
- TIRC-BR-020 Report screen entry, exit and key handling: an unsupported key.

## Data model

- COCOM01Y (working storage of CORPT00C): see data-contracts.md.
- COTTL01Y (working storage of CORPT00C): see data-contracts.md.
- CSDAT01Y (working storage of CORPT00C): see data-contracts.md.
- CSMSG01Y (working storage of CORPT00C): see data-contracts.md.
- CVTRA05Y (working storage of CORPT00C): see data-contracts.md.

## Design notes

- TIRC-BR-025: Pass the computed Monthly start and end dates (YYYY-MM-DD) as parameters of the report request that goes to confirmation and is then queued as the report job.
- TIRC-BR-026: Pass the computed Yearly start and end dates (YYYY-MM-DD) as parameters of the report request that goes to confirmation and is then queued as the report job.
- TIRC-BR-028: Normalise the custom date parts to numbers before validation, and show them back as two-digit month and day and four-digit year. Typed date inputs that parse to integers do this.

## Decision tables

#### Report type selection on Enter

| Monthly filled in | Yearly filled in | Custom filled in | Report prepared | Rule |
|---|---|---|---|---|
| Yes | Any | Any | Monthly report: first to last day of the current calendar month | TIRC-BR-023 |
| No | Yes | Any | Yearly report: 1 January to 31 December of the current year | TIRC-BR-024 |
| No | No | Yes | Custom date-range report | TIRC-BR-021 |
| No | No | No | Show 'Select a report type to print report...', cursor on Monthly, submit nothing | TIRC-BR-022 |

#### Custom date checks

| All six date parts filled | Parts numeric and in range (month ≤ 12, day ≤ 31) | Start date check result | End date check result | Custom request result | Rule |
|---|---|---|---|---|---|
| No | - | - | - | Empty-field message for the first missing part, cursor on that field | TIRC-BR-027 |
| Yes | No | - | - | Matching not-valid message, cursor on the offending field | TIRC-BR-029 |
| Yes | Yes | Not valid (severity not '0000', message not '2513') | - | 'Start Date - Not a valid date...', cursor on start month, submit nothing | TIRC-BR-030 |
| Yes | Yes | Valid or message '2513' | Not valid (severity not '0000', message not '2513') | 'End Date - Not a valid date...', cursor on end month, submit nothing | TIRC-BR-031 |
| Yes | Yes | Message '2513' | Message '2513' | Date accepted as valid | TIRC-BR-032 |
| Yes | Yes | Valid or message '2513' | Valid or message '2513' | Dates put into job parameters, report named 'Custom', job submitted | TIRC-BR-033 |
| Yes | Yes | Valid | Valid with end date before start date | **Gap:** No rule checks that the Custom end date is on or after the start date. | |

