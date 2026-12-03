# Design: Convert dates between YYYYMMDD and YYYY-MM-DD (UP-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Converts a date between the compact form YYYYMMDD and the dashed form YYYY-MM-DD for other batch processes, such as the account file extract writing the reissue date. It must never return a converted date for a request it rejects. Callers must check the 'INVALID INPUT' message, because a rejected request still reports normal completion.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-037 | Route request by input date format | business rule | WHEN a date conversion request arrives, THE date conversion routine SHALL treat input type '1' as an undashed date (YYYYMMDD), input type '2' as a dashed date (YYYY-MM-DD), and reject any other input type with the message 'INVALID INPUT'. | high | app/asm/COBDATFT.asm:30-54, app/maclib/COCDATFT.mac:17-23, app/cbl/CBACT01C.cbl:223-233 |
| UP-BR-038 | Build dashed output date | business rule | WHEN an undashed date (input type '1') passes validation, THE date conversion routine SHALL return the date as year, '-', month, '-', day (YYYY-MM-DD) in the first 10 positions of the output date. | high | app/asm/COBDATFT.asm:30-54, app/maclib/COCDATFT.mac:17-23, app/cbl/CBACT01C.cbl:223-233 |
| UP-BR-039 | Build undashed output date | business rule | WHEN a dashed date (input type '2') passes validation, THE date conversion routine SHALL return the year (positions 1-4), month (positions 6-7) and day (positions 9-10) joined without separators (YYYYMMDD) in the first 8 positions of the output date. | high | app/asm/COBDATFT.asm:30-54, app/maclib/COCDATFT.mac:17-23, app/cbl/CBACT01C.cbl:223-233 |
| UP-BR-040 | Validate undashed input request | business rule | WHEN the input type is '1' (undashed) and the 5th position of the input date is '-', or the output type is '2', THE date conversion routine SHALL do no conversion and set the error message to 'INVALID INPUT'. | high | app/asm/COBDATFT.asm:30-39, app/asm/COBDATFT.asm:46-50, app/asm/COBDATFT.asm:55-62 |
| UP-BR-041 | Validate dashed input request | business rule | WHEN the input type is '2' (dashed) and the output type is '1', THE date conversion routine SHALL do no conversion and set the error message to 'INVALID INPUT'; it does not check that the input date actually has dashes in positions 5 and 8 (that check is commented out). | high | app/asm/COBDATFT.asm:30-39, app/asm/COBDATFT.asm:46-50, app/asm/COBDATFT.asm:55-62 |
| UP-BR-042 | Report invalid conversion input | legacy interaction | WHEN a date conversion request fails any check, THE date conversion routine SHALL set the error message (COERMSG) to 'INVALID INPUT' and still return to the caller with return code 0, so the caller can detect the failure only from the error message. | high | app/asm/COBDATFT.asm:30-39, app/asm/COBDATFT.asm:46-50, app/asm/COBDATFT.asm:55-62 |
| UP-BR-043 | Date format conversion between YYYYMMDD and YYYY-MM-DD | design note | WHEN the account file extract (CBACT01C) writes an account record, THE account file extract SHALL convert the account reissue date from YYYY-MM-DD to YYYYMMDD by calling the date conversion routine with input type '2' and output type '2', and write the result as the output reissue date. | high | app/asm/COBDATFT.asm:30-54, app/maclib/COCDATFT.mac:17-23, app/cbl/CBACT01C.cbl:223-233 |

### Worked examples

None.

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


## Design notes

- UP-BR-043: The account extract formats the reissue date as YYYYMMDD when writing each record. In the new application this is a shared date-formatting function the extract calls, not a separate program call.

## Open questions

- SME-080: Should the date conversion service check that a date entered with dashes (YYYY-MM-DD) has its dashes in the right places? The check exists in the old system but is switched off. (Application owner) On UP-BR-037, UP-BR-038, UP-BR-039, UP-BR-040, UP-BR-041, UP-BR-042.
- SME-081: In a date conversion request, does 'output type' mean the format to convert into, or a value that must match the input type? Today the service rejects the combinations that look like valid conversions. (Application architect / SME) On UP-BR-042.
- DEF-014: Confirm this is deliberate: The only caller in the source (CBACT01C) always passes input type '2' and output type '2', so the undashed-to-dashed path is never exercised in this system; and the routine fills only the first 8 (or 10) positions of the 20-position output date, leaving the rest as they were. (Subject-matter expert) On UP-BR-037, UP-BR-038, UP-BR-039, UP-BR-043.
- DEF-039: Is this intended? Failures return code 0 and the error message is never cleared on success, and the only caller (CBACT01C) never checks the error message, so a bad reissue date would be written unconverted without notice; also the dashed-input layout check is commented out, so a dashed request with an undashed date is converted wrongly instead of rejected. (Subject-matter expert) On UP-BR-040, UP-BR-041, UP-BR-042.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (7 in all).