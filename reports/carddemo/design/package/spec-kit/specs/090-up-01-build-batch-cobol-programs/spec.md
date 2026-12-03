# Feature specification: Build batch COBOL programs

**Feature:** UP-C01 · Unassigned-Programs · Programs not in a business function

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (UP-C01)

As a system build operator, I want a selected COBOL source member compiled and linked into the load library, so that the batch program can be run.

Builds a batch program from its source so that operations can run it. Build operators use it whenever a batch program changes. It must never publish a program that failed to build: a build that ends with errors leaves the previously released program in place.

**Acceptance scenarios:**

1. **Given** MEMNAME: BATCHPGM; HLQ: AWS.M2, **when** the batch program build processes these inputs, **then** AWS.M2.CARDDEMO.CBL(BATCHPGM) is compiled; its listing goes to AWS.M2.CARDDEMO.LST(BATCHPGM) and its object to &&LOADSET. (UP-C01-AC-01)
2. **Given** compile return code: 4; MEM: BATCHPGM, **when** the batch program build processes these inputs, **then** The program is linked into AWS.M2.CARDDEMO.LOADLIB(BATCHPGM). (UP-C01-AC-02)
3. **Given** compile return code: 12, **when** the batch program build processes these inputs, **then** The link step is skipped and the load library is unchanged. (UP-C01-AC-03)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C01-N-01**: The system shall build a named batch program from its current source and shared definitions, and keep a build listing for each build. (restates UP-REQ-F-001)
- **UP-C01-N-02**: The system shall release a newly built batch program for running only when its build succeeded or ended with warnings, and shall leave the previously released program unchanged when the build ended with errors. (restates UP-REQ-F-002, UP-REQ-F-003)

## Requirements

### Functional requirements

- **UP-REQ-F-001** (design note): The system shall build a named batch program from its current source and shared definitions, and keep a build listing for each build. *As built today:* The system shall compile the source member &MEM from the COBOL source library (default AWS.M2.CARDDEMO.CBL) with the COBOL compiler (IGYCRCTL, options APOST,LIST,MAP,NUMBER,NOSEQ), taking copybooks from AWS.M2.CARDDEMO.CPY and CEE.SCEESAMP, writing the listing to &LISTING(&MEM) and the object to a temporary data set passed to the link step. Rules: UP-BR-001.
- **UP-REQ-F-002** (design note): The system shall release a newly built batch program for running only when its build succeeded or ended with warnings, and shall leave the previously released program unchanged when the build ended with errors. *As built today:* When the compile step ended with a return code of 8 or lower, the system shall link the compiled object (temporary &&LOADSET) with the system and Language Environment libraries into member &MEM of the load library and then delete the temporary object. Rules: UP-BR-002.
- **UP-REQ-F-003** (design note): The system shall release a newly built batch program for running only when its build succeeded or ended with warnings, and shall leave the previously released program unchanged when the build ended with errors. *As built today:* If the compile returned a code above 8, then the system shall skip the link step. Rules: UP-BR-002.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-001 | Translate the selected source member to object code | design note | THE batch program build SHALL compile the source member &MEM from the COBOL source library (default AWS.M2.CARDDEMO.CBL) with the COBOL compiler (IGYCRCTL, options APOST,LIST,MAP,NUMBER,NOSEQ), taking copybooks from AWS.M2.CARDDEMO.CPY and CEE.SCEESAMP, writing the listing to &LISTING(&MEM) and the object to a temporary data set passed to the link step. | medium | samples/jcl/BATCMP.jcl:33-42, samples/proc/BUILDBAT.prc:24-43 |
| UP-BR-002 | Link object code into the load library | design note | WHEN the compile step ended with a return code of 8 or lower, THE batch program build SHALL link the compiled object (temporary &&LOADSET) with the system and Language Environment libraries into member &MEM of the load library, then delete the temporary object; WHEN the compile returned above 8, THE build SHALL skip the link. | medium | samples/proc/BUILDBAT.prc:24-30, samples/proc/BUILDBAT.prc:70-83 |

### Key entities

None found in the source.

### Needs clarification

None.

### Decision table gaps

None.
