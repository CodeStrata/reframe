# Implementation plan: Convert dates between YYYYMMDD and YYYY-MM-DD (UP-C08)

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

None found in the source.

## Design notes

- UP-BR-043: The account extract formats the reissue date as YYYYMMDD when writing each record. In the new application this is a shared date-formatting function the extract calls, not a separate program call.

## Decision tables

#### Date conversion request validation

| Input type | Output type | 5th position of input date | Conversion result | Rule |
|---|---|---|---|---|
| '1' | not '2' | not '-' | Return YYYY-MM-DD in first 10 positions | UP-BR-038 |
| '1' | '2' | any | No conversion; 'INVALID INPUT'; return code 0 | UP-BR-040 |
| '1' | any | '-' | No conversion; 'INVALID INPUT'; return code 0 | UP-BR-040 |
| '2' | not '1' | any | Return YYYYMMDD in first 8 positions | UP-BR-039 |
| '2' | '1' | any | No conversion; 'INVALID INPUT'; return code 0 | UP-BR-041 |
| other | any | any | Reject with 'INVALID INPUT'; return code 0 | UP-BR-037 |
| '2' | not '1' | not '-' | **Gap:** A dashed request whose date has no dashes is still converted because the dash check is commented out; an expert should confirm whether this must be rejected. | |

