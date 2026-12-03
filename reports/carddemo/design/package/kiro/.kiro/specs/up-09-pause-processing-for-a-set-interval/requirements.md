# Requirements: Pause processing for a set interval (UP-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Programs not in a business function · Unassigned-Programs · runs as scheduled job · risk low

## Introduction

Lets a scheduled job or another program wait for a given time, stated in hundredths of a second, before carrying on. It must wait for the full interval requested and then report normal completion.

**User story:** As a batch job or calling program, I want to pause for a given number of hundredths of a second, so that processing can wait before continuing.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C09-N-01**: The system shall let a scheduled job or a calling program pause for a requested time, given in hundredths of a second, and then carry on with a successful completion. (restates UP-REQ-F-044, UP-REQ-F-045)

## Requirements

### Requirement 1: UP-REQ-F-044 (design note)

**Business need (UP-C09-N-01):** The system shall let a scheduled job or a calling program pause for a requested time, given in hundredths of a second, and then carry on with a successful completion.

**As built today:** The system shall read an 8-digit wait time in hundredths of a second from the Wait utility's run input, pause the job for that long, and then end with return code 0.

#### Acceptance criteria

1. The system shall read an 8-digit wait time in hundredths of a second from the Wait utility's run input, pause the job for that long, and then end with return code 0. (rules UP-BR-044)
2. GIVEN run input: '00003600' WHEN the Wait utility (COBSWAIT) processes these inputs THEN The job waits 36 seconds, then ends with return code 0 (UP-C09-AC-01; UP-BR-044)

### Requirement 2: UP-REQ-F-045 (design note)

**Business need (UP-C09-N-01):** The system shall let a scheduled job or a calling program pause for a requested time, given in hundredths of a second, and then carry on with a successful completion.

**As built today:** When a calling program asks for a delay and passes a delay value in hundredths of a second, the system shall suspend processing for that interval and then return to the caller with a zero return code.

#### Acceptance criteria

1. When a calling program asks for a delay and passes a delay value in hundredths of a second, the system shall suspend processing for that interval and then return to the caller with a zero return code. (rules UP-BR-045)
2. GIVEN delay value (WAITSTEP input): 00003600 WHEN the Interval Delay Service (MVSWAIT) processes these inputs THEN Processing pauses for 36 seconds, then control returns to the caller with return code 0. (UP-C09-AC-02; UP-BR-045)
