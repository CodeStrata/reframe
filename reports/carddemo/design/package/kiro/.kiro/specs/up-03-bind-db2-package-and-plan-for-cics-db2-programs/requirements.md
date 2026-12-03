# Requirements: Bind DB2 package and plan for CICS-DB2 programs (UP-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Programs not in a business function · Unassigned-Programs · runs as scheduled job · risk high

## Introduction

After an online program that uses the database is rebuilt, this capability gives the program its database access and refreshes the CARDDEMO application's access to all its programs, so the rebuilt program can read and update CARDDEMO data. Program access must be granted only for a fully successful build. Existing authorizations must be kept when the application's access is refreshed.

**User story:** As a system build operator, I want the program's SQL bound as a package and the CARDDEMO application plan rebound, so that the CICS-DB2 program can access the database.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C03-N-01**: The system shall grant a rebuilt database program its access to the CARDDEMO data, replacing its earlier access, only when every build step for that program succeeded. (restates UP-REQ-F-007)
- **UP-C03-N-02**: The system shall refresh the CARDDEMO application's database access over all of its CARDDEMO programs, keeping existing authorizations, whenever program access was granted with at most warnings, and also when a failed build meant program access was never attempted. (restates UP-REQ-F-008, UP-REQ-F-009)

## Requirements

### Requirement 1: UP-REQ-F-007 (design note)

**Business need (UP-C03-N-01):** The system shall grant a rebuilt database program its access to the CARDDEMO data, replacing its earlier access, only when every build step for that program succeeded.

**As built today:** When the precompile, CICS translation, COBOL compile and link-edit steps all ended with return code 0, the system shall bind the program's SQL module as a package in collection 'CARDDEMO' on the DB2 subsystem with qualifier 'CARDDEMO', action 'REPLACE', isolation 'CS', current data 'YES', explain 'NO' and encoding 'EBCDIC'.

#### Acceptance criteria

1. When the precompile, CICS translation, COBOL compile and link-edit steps all ended with return code 0, the system shall bind the program's SQL module as a package in collection 'CARDDEMO' on the DB2 subsystem with qualifier 'CARDDEMO', action 'REPLACE', isolation 'CS', current data 'YES', explain 'NO' and encoding 'EBCDIC'. (rules UP-BR-006)
2. GIVEN program (MEMNAME): CICSDB2P; DB2 subsystem (SSID): DAZ1; return code of every earlier step: 0 WHEN the CICS-DB2 program build (BINDPK step) processes these inputs THEN Package CARDDEMO.CICSDB2P is bound (replacing any existing one) with qualifier CARDDEMO, isolation CS, current data YES. (UP-C03-AC-01; UP-BR-006)
3. GIVEN return code of the COBOL compile: 8 WHEN the CICS-DB2 program build (BINDPK step) processes these inputs THEN The package bind is skipped. (UP-C03-AC-02; UP-BR-006)

### Requirement 2: UP-REQ-F-008 (design note)

**Business need (UP-C03-N-02):** The system shall refresh the CARDDEMO application's database access over all of its CARDDEMO programs, keeping existing authorizations, whenever program access was granted with at most warnings, and also when a failed build meant program access was never attempted.

**As built today:** When the package bind ended with return code 4 or less, the system shall bind the application plan (default 'CARDDEMO') on the DB2 subsystem over all packages in collection 'CARDDEMO.*' with qualifier 'CARDDEMO', action 'REPLACE' keeping existing authorizations ('RETAIN'), isolation 'CS', current data 'YES' and encoding 'EBCDIC'.

#### Acceptance criteria

1. When the package bind ended with return code 4 or less, the system shall bind the application plan (default 'CARDDEMO') on the DB2 subsystem over all packages in collection 'CARDDEMO.*' with qualifier 'CARDDEMO', action 'REPLACE' keeping existing authorizations ('RETAIN'), isolation 'CS', current data 'YES' and encoding 'EBCDIC'. (rules UP-BR-007)
2. GIVEN package bind return code: 4; plan (PLAN): CARDDEMO WHEN the CICS-DB2 program build (BINDPL step) processes these inputs THEN Plan CARDDEMO is rebound over package list CARDDEMO.* and existing grants are kept. (UP-C03-AC-03; UP-BR-007)
3. GIVEN package bind return code: 8 WHEN the CICS-DB2 program build (BINDPL step) processes these inputs THEN The plan bind is skipped. (UP-C03-AC-04; UP-BR-007)

### Requirement 3: UP-REQ-F-009 (error handling)

**Business need (UP-C03-N-02):** The system shall refresh the CARDDEMO application's database access over all of its CARDDEMO programs, keeping existing authorizations, whenever program access was granted with at most warnings, and also when a failed build meant program access was never attempted.

**As built today:** If the package bind did not run because the link-edit ended with a non-zero return code, then the system shall still bind the application plan, because the plan step's condition only tests the package bind's return code.

#### Acceptance criteria

1. If the package bind did not run because the link-edit ended with a non-zero return code, then the system shall still bind the application plan, because the plan step's condition only tests the package bind's return code. (rules UP-BR-008)
2. GIVEN link-edit return code: 8; package bind: bypassed WHEN the CICS-DB2 program build processes these inputs THEN The plan CARDDEMO is still rebound over CARDDEMO.*. (UP-C03-AC-05; UP-BR-008)
