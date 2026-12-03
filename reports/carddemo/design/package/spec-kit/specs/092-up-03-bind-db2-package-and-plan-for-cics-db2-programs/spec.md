# Feature specification: Bind DB2 package and plan for CICS-DB2 programs

**Feature:** UP-C03 · Unassigned-Programs · Programs not in a business function

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (UP-C03)

As a system build operator, I want the program's SQL bound as a package and the CARDDEMO application plan rebound, so that the CICS-DB2 program can access the database.

After an online program that uses the database is rebuilt, this capability gives the program its database access and refreshes the CARDDEMO application's access to all its programs, so the rebuilt program can read and update CARDDEMO data. Program access must be granted only for a fully successful build. Existing authorizations must be kept when the application's access is refreshed.

**Acceptance scenarios:**

1. **Given** program (MEMNAME): CICSDB2P; DB2 subsystem (SSID): DAZ1; return code of every earlier step: 0, **when** the CICS-DB2 program build (BINDPK step) processes these inputs, **then** Package CARDDEMO.CICSDB2P is bound (replacing any existing one) with qualifier CARDDEMO, isolation CS, current data YES. (UP-C03-AC-01)
2. **Given** return code of the COBOL compile: 8, **when** the CICS-DB2 program build (BINDPK step) processes these inputs, **then** The package bind is skipped. (UP-C03-AC-02)
3. **Given** package bind return code: 4; plan (PLAN): CARDDEMO, **when** the CICS-DB2 program build (BINDPL step) processes these inputs, **then** Plan CARDDEMO is rebound over package list CARDDEMO.* and existing grants are kept. (UP-C03-AC-03)
4. **Given** package bind return code: 8, **when** the CICS-DB2 program build (BINDPL step) processes these inputs, **then** The plan bind is skipped. (UP-C03-AC-04)
5. **Given** link-edit return code: 8; package bind: bypassed, **when** the CICS-DB2 program build processes these inputs, **then** The plan CARDDEMO is still rebound over CARDDEMO.*. (UP-C03-AC-05)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C03-N-01**: The system shall grant a rebuilt database program its access to the CARDDEMO data, replacing its earlier access, only when every build step for that program succeeded. (restates UP-REQ-F-007)
- **UP-C03-N-02**: The system shall refresh the CARDDEMO application's database access over all of its CARDDEMO programs, keeping existing authorizations, whenever program access was granted with at most warnings, and also when a failed build meant program access was never attempted. (restates UP-REQ-F-008, UP-REQ-F-009)

## Requirements

### Functional requirements

- **UP-REQ-F-007** (design note): The system shall grant a rebuilt database program its access to the CARDDEMO data, replacing its earlier access, only when every build step for that program succeeded. *As built today:* When the precompile, CICS translation, COBOL compile and link-edit steps all ended with return code 0, the system shall bind the program's SQL module as a package in collection 'CARDDEMO' on the DB2 subsystem with qualifier 'CARDDEMO', action 'REPLACE', isolation 'CS', current data 'YES', explain 'NO' and encoding 'EBCDIC'. Rules: UP-BR-006.
- **UP-REQ-F-008** (design note): The system shall refresh the CARDDEMO application's database access over all of its CARDDEMO programs, keeping existing authorizations, whenever program access was granted with at most warnings, and also when a failed build meant program access was never attempted. *As built today:* When the package bind ended with return code 4 or less, the system shall bind the application plan (default 'CARDDEMO') on the DB2 subsystem over all packages in collection 'CARDDEMO.*' with qualifier 'CARDDEMO', action 'REPLACE' keeping existing authorizations ('RETAIN'), isolation 'CS', current data 'YES' and encoding 'EBCDIC'. Rules: UP-BR-007.
- **UP-REQ-F-009** (error handling): The system shall refresh the CARDDEMO application's database access over all of its CARDDEMO programs, keeping existing authorizations, whenever program access was granted with at most warnings, and also when a failed build meant program access was never attempted. *As built today:* If the package bind did not run because the link-edit ended with a non-zero return code, then the system shall still bind the application plan, because the plan step's condition only tests the package bind's return code. Rules: UP-BR-008.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-006 | Bind the DB2 package for the program | design note | WHEN the precompile, CICS translation, COBOL compile and link-edit steps all ended with return code 0, THE CICS-DB2 program build (BINDPK step) SHALL bind the program's SQL module as a package in collection 'CARDDEMO' on the DB2 subsystem, with qualifier 'CARDDEMO', action 'REPLACE', isolation 'CS', current data 'YES', explain 'NO' and encoding 'EBCDIC'. | medium | samples/proc/BLDCIDB2.prc:109, samples/proc/BLDCIDB2.prc:135-153, samples/jcl/CICDBCMP.jcl:33-42, samples/jcl/CICDBCMP.jcl:54 |
| UP-BR-007 | Rebind the application plan over CARDDEMO packages | design note | WHEN the package bind ended with return code 4 or less, THE CICS-DB2 program build (BINDPL step) SHALL bind the application plan (default 'CARDDEMO') on the DB2 subsystem over all packages in collection 'CARDDEMO.*', with qualifier 'CARDDEMO', action 'REPLACE' keeping existing authorizations ('RETAIN'), isolation 'CS', current data 'YES' and encoding 'EBCDIC'. | medium | samples/proc/BLDCIDB2.prc:109, samples/proc/BLDCIDB2.prc:114, samples/proc/BLDCIDB2.prc:135, samples/proc/BLDCIDB2.prc:154-177 |
| UP-BR-008 | Rebind the application plan over CARDDEMO packages | error handling | WHEN the package bind did not run because the link-edit ended with a non-zero return code, THE CICS-DB2 program build SHALL still bind the application plan, because the plan step's condition only tests the package bind's return code. | medium | samples/proc/BLDCIDB2.prc:109, samples/proc/BLDCIDB2.prc:114, samples/proc/BLDCIDB2.prc:135, samples/proc/BLDCIDB2.prc:154-177 |

### Key entities

None found in the source.

### Needs clarification

- DEF-164: Is this intended? The bind steps load DB2 libraries from hard-coded data sets (OEM.DB2.DAZ1.SDSNEXIT, OEMA.DB2.VERSIONA.SDSNLOAD) instead of the SDSNEXIT/SDSNLOAD parameters derived from &SSID, so a site using another subsystem would bind with the wrong libraries unless they edit the procedure. (Subject-matter expert) On UP-BR-006.
- DEF-165: Is this intended? If the link-edit fails, the package bind is bypassed but the plan bind still runs, rebinding the plan after a failed build. (Subject-matter expert) On UP-BR-008.

### Decision table gaps

- Package and plan bind by step outcome: No rule says what happens when the package bind returns above 4 (plan bind skipped and how the failure is reported is not stated).
