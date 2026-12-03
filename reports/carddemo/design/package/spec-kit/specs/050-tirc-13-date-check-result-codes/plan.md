# Implementation plan: Date check result codes (TIRC-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

No screens: it runs as online. Also in its journeys, with nothing of this capability: Add transaction (S-TRANSACTION-ADD), Transaction reports (S-REPORT-REQUEST).

## Data model

None found in the source.

## Design notes

None.

## Decision tables

#### Date service outcome to date check result

| Date service outcome | Result text, severity and message number returned | Rule |
|---|---|---|
| Year within era is zero | 'YearInEra is 0 ', severity 0003, message 2521 | TIRC-BR-139 |
| Non-numeric data | 'Nonnumeric data', severity 0003, message 2520 | TIRC-BR-140 |
| Unsupported range | 'Unsupp. Range ', severity 0003, message 2513 | TIRC-BR-141 |
| Invalid era | 'Invalid Era ', severity 0003, message 2509 | TIRC-BR-142 |
| Insufficient data | 'Insufficient', severity 0003, message 2507 | TIRC-BR-143 |
| Invalid date format mask | Result text 'Bad Pic String ' | TIRC-BR-144 |
| None of the recognised outcomes | Result text 'Date is invalid' | TIRC-BR-145 |
| Bad date value | **Gap:** Recognised outcome, but no rule gives its result text, severity or message number. | |
| Invalid month | **Gap:** Recognised outcome, but no rule gives its result text, severity or message number. | |
| Valid | **Gap:** No rule gives the result text for a valid date; only severity '0000' is implied by the Transaction Add checks. | |
| Invalid date format mask | **Gap:** No rule gives the severity or message number for this outcome. | |

