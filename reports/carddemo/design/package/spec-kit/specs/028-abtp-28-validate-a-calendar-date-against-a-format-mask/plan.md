# Implementation plan: Validate a calendar date against a format mask (ABTP-C28)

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

- ABTP-BR-269: Provide a date-parsing service that takes a date of up to 10 characters and a format mask of up to 10 characters. It converts the date to a day number, starting from 0, and returns a severity and a message number for any problem. Use the platform's date library in place of the IBM date service, and keep the same message numbers.
- ABTP-BR-270: Build a fresh 80-character result on every call to the date check and return it to the caller. Nothing may carry over from the previous call.
- ABTP-BR-271: Return a structured result with severity, message number, verdict, tested date and mask. Also provide a formatted text form using the labels 'Mesg Code:', 'TstDate:' and 'Mask used:', for logs and diagnostics.
- ABTP-BR-273: Give the severity from the date service back to the caller as the call's status code, so that callers can branch on it without parsing the message.

## Decision tables

#### Date validation verdict by date service feedback

| Date service feedback | Severity, message number and verdict returned | Rule |
|---|---|---|
| all zero | Severity '0000', 'Date is valid' | ABTP-BR-274 |
| bad date value (2508) | Service's non-zero severity, 'Datevalue error' | ABTP-BR-275 |
| invalid month (2517) | Service's severity, 'Invalid month ' | ABTP-BR-276 |
| insufficient data (2507) | Severity 0003, 'Insufficient' | ABTP-BR-282 |
| invalid era (2509) | Severity 0003, 'Invalid Era ' | ABTP-BR-281 |
| unsupported range (2513) | Severity 0003, 'Unsupp. Range ' | ABTP-BR-280 |
| bad format mask (2518) | Severity 0003, 'Bad Pic String ' | ABTP-BR-283 |
| non-numeric data (2520) | Severity 0003, 'Nonnumeric data' | ABTP-BR-279 |
| year in era is zero (2521) | Severity 0003, 'YearInEra is 0 ' | ABTP-BR-278 |
| any other feedback | 'Date is invalid' | ABTP-BR-284 |
| unsupported range (2513) | **Gap:** The routine returns severity 0003, but under R40 the calling screens do not treat message 2513 as invalid; an expert should confirm that dates outside the supported range are meant to be accepted. | |
| any other feedback | **Gap:** R34 gives no severity or message number for unrecognised feedback, so it is not stated whether the screens treat such a date as invalid. | |

