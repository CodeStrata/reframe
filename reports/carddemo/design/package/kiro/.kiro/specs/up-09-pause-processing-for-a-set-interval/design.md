# Design: Pause processing for a set interval (UP-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Lets a scheduled job or another program wait for a given time, stated in hundredths of a second, before carrying on. It must wait for the full interval requested and then report normal completion.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-044 | Batch job wait interval in centiseconds | design note | THE Wait utility (COBSWAIT) SHALL read an 8-digit wait time in hundredths of a second from its run input, pause the job for that long, and then end with return code 0. | medium | app/cbl/COBSWAIT.cbl:30-40, app/asm/MVSWAIT.asm:17-27, app/maclib/ASMWAIT.mac:17-20, app/jcl/WAITSTEP.jcl:20-26 |
| UP-BR-045 | Wait for caller-specified delay interval | design note | WHEN a calling program asks for a delay and passes a delay value in hundredths of a second, THE Interval Delay Service (MVSWAIT) SHALL suspend processing for that interval and then return to the caller with a zero return code. | medium | app/asm/MVSWAIT.asm:17-27, app/cbl/COBSWAIT.cbl:36-38, app/jcl/WAITSTEP.jcl:20-26 |

### Worked examples

- UP-BR-044: run input = '00003600' → The job waits 36 seconds, then ends with return code 0
- UP-BR-045: delay value (WAITSTEP input) = 00003600 → Processing pauses for 36 seconds, then control returns to the caller with return code 0.

## Decision tables

None.

## Design notes

- UP-BR-044: A wait step in the job scheduler (or a delay task) that reads its duration, an 8-digit value in hundredths of a second, from the job's parameters, waits that long, and completes with exit code 0.
- UP-BR-045: A shared delay function that callers invoke with a duration in hundredths of a second. It suspends the caller for that interval and returns success (code 0). A non-blocking timer or scheduler delay is acceptable when the caller is asynchronous.

## Open questions

- SME-089: Is the batch wait step still needed in the new environment, and what wait times do the production jobs use? (Batch operations) On UP-BR-044.
- SME-259: In what unit is the delay that callers pass to the wait service given (for example, hundredths of a second or seconds)? (Application owner) On UP-BR-045.
- DEF-166: Is this intended? Before it returns, the routine overwrites the first byte of the caller's save-area return slot with X'FF', and the author's own comment questions why. It has no business effect, but nothing explains it. (Subject-matter expert) On UP-BR-045.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (2 in all).