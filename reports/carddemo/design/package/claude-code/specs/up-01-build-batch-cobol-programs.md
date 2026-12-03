# Build batch COBOL programs (UP-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Programs not in a business function · Unassigned-Programs · runs as scheduled job · risk low

## Introduction

Builds a batch program from its source so that operations can run it. Build operators use it whenever a batch program changes. It must never publish a program that failed to build: a build that ends with errors leaves the previously released program in place.

**User story:** As a system build operator, I want a selected COBOL source member compiled and linked into the load library, so that the batch program can be run.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C01-N-01**: The system shall build a named batch program from its current source and shared definitions, and keep a build listing for each build. (restates UP-REQ-F-001)
- **UP-C01-N-02**: The system shall release a newly built batch program for running only when its build succeeded or ended with warnings, and shall leave the previously released program unchanged when the build ended with errors. (restates UP-REQ-F-002, UP-REQ-F-003)

## Requirements

### Requirement 1: UP-REQ-F-001 (design note)

**Business need (UP-C01-N-01):** The system shall build a named batch program from its current source and shared definitions, and keep a build listing for each build.

**As built today:** The system shall compile the source member &MEM from the COBOL source library (default AWS.M2.CARDDEMO.CBL) with the COBOL compiler (IGYCRCTL, options APOST,LIST,MAP,NUMBER,NOSEQ), taking copybooks from AWS.M2.CARDDEMO.CPY and CEE.SCEESAMP, writing the listing to &LISTING(&MEM) and the object to a temporary data set passed to the link step.

#### Acceptance criteria

1. The system shall compile the source member &MEM from the COBOL source library (default AWS.M2.CARDDEMO.CBL) with the COBOL compiler (IGYCRCTL, options APOST,LIST,MAP,NUMBER,NOSEQ), taking copybooks from AWS.M2.CARDDEMO.CPY and CEE.SCEESAMP, writing the listing to &LISTING(&MEM) and the object to a temporary data set passed to the link step. (rules UP-BR-001)
2. GIVEN MEMNAME: BATCHPGM; HLQ: AWS.M2 WHEN the batch program build processes these inputs THEN AWS.M2.CARDDEMO.CBL(BATCHPGM) is compiled; its listing goes to AWS.M2.CARDDEMO.LST(BATCHPGM) and its object to &&LOADSET. (UP-C01-AC-01; UP-BR-001)

### Requirement 2: UP-REQ-F-002 (design note)

**Business need (UP-C01-N-02):** The system shall release a newly built batch program for running only when its build succeeded or ended with warnings, and shall leave the previously released program unchanged when the build ended with errors.

**As built today:** When the compile step ended with a return code of 8 or lower, the system shall link the compiled object (temporary &&LOADSET) with the system and Language Environment libraries into member &MEM of the load library and then delete the temporary object.

#### Acceptance criteria

1. When the compile step ended with a return code of 8 or lower, the system shall link the compiled object (temporary &&LOADSET) with the system and Language Environment libraries into member &MEM of the load library and then delete the temporary object. (rules UP-BR-002)
2. GIVEN compile return code: 4; MEM: BATCHPGM WHEN the batch program build processes these inputs THEN The program is linked into AWS.M2.CARDDEMO.LOADLIB(BATCHPGM). (UP-C01-AC-02; UP-BR-002)

### Requirement 3: UP-REQ-F-003 (design note)

**Business need (UP-C01-N-02):** The system shall release a newly built batch program for running only when its build succeeded or ended with warnings, and shall leave the previously released program unchanged when the build ended with errors.

**As built today:** If the compile returned a code above 8, then the system shall skip the link step.

#### Acceptance criteria

1. If the compile returned a code above 8, then the system shall skip the link step. (rules UP-BR-002)
2. GIVEN compile return code: 12 WHEN the batch program build processes these inputs THEN The link step is skipped and the load library is unchanged. (UP-C01-AC-03; UP-BR-002)

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-001 | Translate the selected source member to object code | design note | THE batch program build SHALL compile the source member &MEM from the COBOL source library (default AWS.M2.CARDDEMO.CBL) with the COBOL compiler (IGYCRCTL, options APOST,LIST,MAP,NUMBER,NOSEQ), taking copybooks from AWS.M2.CARDDEMO.CPY and CEE.SCEESAMP, writing the listing to &LISTING(&MEM) and the object to a temporary data set passed to the link step. | medium | samples/jcl/BATCMP.jcl:33-42, samples/proc/BUILDBAT.prc:24-43 |
| UP-BR-002 | Link object code into the load library | design note | WHEN the compile step ended with a return code of 8 or lower, THE batch program build SHALL link the compiled object (temporary &&LOADSET) with the system and Language Environment libraries into member &MEM of the load library, then delete the temporary object; WHEN the compile returned above 8, THE build SHALL skip the link. | medium | samples/proc/BUILDBAT.prc:24-30, samples/proc/BUILDBAT.prc:70-83 |

### Worked examples

- UP-BR-001: MEMNAME = BATCHPGM; HLQ = AWS.M2 → AWS.M2.CARDDEMO.CBL(BATCHPGM) is compiled; its listing goes to AWS.M2.CARDDEMO.LST(BATCHPGM) and its object to &&LOADSET.
- UP-BR-002: compile return code = 4; MEM = BATCHPGM → The program is linked into AWS.M2.CARDDEMO.LOADLIB(BATCHPGM).
- UP-BR-002: compile return code = 12 → The link step is skipped and the load library is unchanged.

## Decision tables

None.

## Design notes

- UP-BR-001: A build pipeline step compiles the named program from version-controlled source together with its shared definitions, keeps the compiler listing as a build artifact named after the program, and hands the intermediate output only to the packaging step.
- UP-BR-002: The packaging and publishing step runs only when the compile step reports success or warnings only (legacy threshold: return code 8 or lower). It publishes the artifact under the program's name to the runnable artifact store and cleans up intermediate output. On a compile error it publishes nothing and the store stays as it was.

## Open questions

None.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (3 in all).
