# Requirements: Build batch COBOL programs (UP-C01)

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
