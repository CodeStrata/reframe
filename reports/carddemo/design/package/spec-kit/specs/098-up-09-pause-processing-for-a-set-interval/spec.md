# Feature specification: Pause processing for a set interval

**Feature:** UP-C09 · Unassigned-Programs · Programs not in a business function

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (UP-C09)

As a batch job or calling program, I want to pause for a given number of hundredths of a second, so that processing can wait before continuing.

Lets a scheduled job or another program wait for a given time, stated in hundredths of a second, before carrying on. It must wait for the full interval requested and then report normal completion.

**Acceptance scenarios:**

1. **Given** run input: '00003600', **when** the Wait utility (COBSWAIT) processes these inputs, **then** The job waits 36 seconds, then ends with return code 0 (UP-C09-AC-01)
2. **Given** delay value (WAITSTEP input): 00003600, **when** the Interval Delay Service (MVSWAIT) processes these inputs, **then** Processing pauses for 36 seconds, then control returns to the caller with return code 0. (UP-C09-AC-02)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C09-N-01**: The system shall let a scheduled job or a calling program pause for a requested time, given in hundredths of a second, and then carry on with a successful completion. (restates UP-REQ-F-044, UP-REQ-F-045)

## Requirements

### Functional requirements

- **UP-REQ-F-044** (design note): The system shall let a scheduled job or a calling program pause for a requested time, given in hundredths of a second, and then carry on with a successful completion. *As built today:* The system shall read an 8-digit wait time in hundredths of a second from the Wait utility's run input, pause the job for that long, and then end with return code 0. Rules: UP-BR-044.
- **UP-REQ-F-045** (design note): The system shall let a scheduled job or a calling program pause for a requested time, given in hundredths of a second, and then carry on with a successful completion. *As built today:* When a calling program asks for a delay and passes a delay value in hundredths of a second, the system shall suspend processing for that interval and then return to the caller with a zero return code. Rules: UP-BR-045.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-044 | Batch job wait interval in centiseconds | design note | THE Wait utility (COBSWAIT) SHALL read an 8-digit wait time in hundredths of a second from its run input, pause the job for that long, and then end with return code 0. | medium | app/cbl/COBSWAIT.cbl:30-40, app/asm/MVSWAIT.asm:17-27, app/maclib/ASMWAIT.mac:17-20, app/jcl/WAITSTEP.jcl:20-26 |
| UP-BR-045 | Wait for caller-specified delay interval | design note | WHEN a calling program asks for a delay and passes a delay value in hundredths of a second, THE Interval Delay Service (MVSWAIT) SHALL suspend processing for that interval and then return to the caller with a zero return code. | medium | app/asm/MVSWAIT.asm:17-27, app/cbl/COBSWAIT.cbl:36-38, app/jcl/WAITSTEP.jcl:20-26 |

### Key entities

None found in the source.

### Needs clarification

- SME-089: Is the batch wait step still needed in the new environment, and what wait times do the production jobs use? (Batch operations) On UP-BR-044.
- SME-259: In what unit is the delay that callers pass to the wait service given (for example, hundredths of a second or seconds)? (Application owner) On UP-BR-045.
- DEF-166: Is this intended? Before it returns, the routine overwrites the first byte of the caller's save-area return slot with X'FF', and the author's own comment questions why. It has no business effect, but nothing explains it. (Subject-matter expert) On UP-BR-045.

### Decision table gaps

None.
