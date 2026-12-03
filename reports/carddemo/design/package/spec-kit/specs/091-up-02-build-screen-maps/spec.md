# Feature specification: Build screen maps

**Feature:** UP-C02 · Unassigned-Programs · Programs not in a business function

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (UP-C02)

As a system build operator, I want screen map source assembled into a physical map in the load library and a symbolic map copybook, so that online programs can use the screen.

Builds each screen layout of the online application from its definition. One build produces two things: the runnable screen the online programs show, and the field definitions those programs use to read and fill it. Both must always come from the same screen definition, named after that screen, so programs and screens never fall out of step.

**Acceptance scenarios:**

1. **Given** map name: CICSMAP, **when** the screen map build processes these inputs, **then** The source staged in &&TEMPM is assembled, and the object records go to the temporary file &&MAP for the link-edit. (UP-C02-AC-01)
2. **Given** map name: CICSMAP; high-level qualifier: AWS.M2, **when** the screen map build processes these inputs, **then** The map is stored as AWS.M2.CARDDEMO.LOADLIB(CICSMAP) and the temporary &&MAP file is deleted. (UP-C02-AC-02)
3. **Given** map name: CICSMAP; high-level qualifier: AWS.M2, **when** the screen map build processes these inputs, **then** The copybook is written to AWS.M2.CARDDEMO.CPY(CICSMAP) and the listing to AWS.M2.CARDDEMO.LST(CICSMAP). (UP-C02-AC-03)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C02-N-01**: The system shall turn each screen definition into a runnable screen layout, stored under the screen's name, for the online programs to show. (restates UP-REQ-F-004, UP-REQ-F-005)
- **UP-C02-N-02**: The system shall produce from the same screen definition the screen's field definitions, stored under the screen's name, for the online programs to use, and keep a build listing for it. (restates UP-REQ-F-006)

## Requirements

### Functional requirements

- **UP-REQ-F-004** (design note): The system shall turn each screen definition into a runnable screen layout, stored under the screen's name, for the online programs to show. *As built today:* When the map source has been copied into the work file, the system shall assemble it as a physical map (ASMA90, 'SYSPARM(MAP),DECK,NOLOAD') with the CICS macro library, SYS1.MACLIB and CEE.SCEEMAC, writing the object as 80-byte fixed records to a new temporary file passed to the link-edit step. Rules: UP-BR-003.
- **UP-REQ-F-005** (design note): The system shall turn each screen definition into a runnable screen layout, stored under the screen's name, for the online programs to show. *As built today:* When the assembled map object is in the temporary file, the system shall link-edit it (HEWL, 'LIST,LET,XREF') into the load library as a member named after the map and then delete the temporary object file. Rules: UP-BR-004.
- **UP-REQ-F-006** (design note): The system shall produce from the same screen definition the screen's field definitions, stored under the screen's name, for the online programs to use, and keep a build listing for it. *As built today:* The system shall assemble the staged map source in DSECT mode (ASMA90, 'SYSPARM(DSECT),DECK,NOLOAD') with the CICS macro library, SYS1.MACLIB and CEE.SCEEMAC, writing the generated copybook as 80-byte fixed records to the copybook library member named after the map and the listing to the listing library member, keeping no object module. Rules: UP-BR-005.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-003 | Assemble the physical screen map | design note | WHEN the map source has been copied into the work file, THE screen map build SHALL assemble it as a physical map (ASMA90, 'SYSPARM(MAP),DECK,NOLOAD') with the CICS macro library, SYS1.MACLIB and CEE.SCEEMAC, writing the object as 80-byte fixed records to a new temporary file passed to the link-edit step. | medium | samples/proc/BUILDBMS.prc:36-43, samples/proc/BUILDBMS.prc:49-62 |
| UP-BR-004 | Store the map in the load library | design note | WHEN the assembled map object is in the temporary file, THE screen map build SHALL link-edit it (HEWL, 'LIST,LET,XREF') into the load library as a member named after the map, then delete the temporary object file. | medium | samples/proc/BUILDBMS.prc:26, samples/proc/BUILDBMS.prc:68-72, samples/jcl/BMSCMP.jcl:38 |
| UP-BR-005 | Generate the symbolic map copybook | design note | THE screen map build SHALL assemble the staged map source in DSECT mode (ASMA90, 'SYSPARM(DSECT),DECK,NOLOAD') with the CICS macro library, SYS1.MACLIB and CEE.SCEEMAC, writing the generated copybook as 80-byte fixed records to the copybook library member named after the map and the listing to the listing library member, keeping no object module. | medium | samples/proc/BUILDBMS.prc:23-29, samples/proc/BUILDBMS.prc:78-92 |

### Key entities

None found in the source.

### Needs clarification

None.

### Decision table gaps

None.
