# Requirements: Build screen maps (UP-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Programs not in a business function · Unassigned-Programs · runs as scheduled job · risk low

## Introduction

Builds each screen layout of the online application from its definition. One build produces two things: the runnable screen the online programs show, and the field definitions those programs use to read and fill it. Both must always come from the same screen definition, named after that screen, so programs and screens never fall out of step.

**User story:** As a system build operator, I want screen map source assembled into a physical map in the load library and a symbolic map copybook, so that online programs can use the screen.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C02-N-01**: The system shall turn each screen definition into a runnable screen layout, stored under the screen's name, for the online programs to show. (restates UP-REQ-F-004, UP-REQ-F-005)
- **UP-C02-N-02**: The system shall produce from the same screen definition the screen's field definitions, stored under the screen's name, for the online programs to use, and keep a build listing for it. (restates UP-REQ-F-006)

## Requirements

### Requirement 1: UP-REQ-F-004 (design note)

**Business need (UP-C02-N-01):** The system shall turn each screen definition into a runnable screen layout, stored under the screen's name, for the online programs to show.

**As built today:** When the map source has been copied into the work file, the system shall assemble it as a physical map (ASMA90, 'SYSPARM(MAP),DECK,NOLOAD') with the CICS macro library, SYS1.MACLIB and CEE.SCEEMAC, writing the object as 80-byte fixed records to a new temporary file passed to the link-edit step.

#### Acceptance criteria

1. When the map source has been copied into the work file, the system shall assemble it as a physical map (ASMA90, 'SYSPARM(MAP),DECK,NOLOAD') with the CICS macro library, SYS1.MACLIB and CEE.SCEEMAC, writing the object as 80-byte fixed records to a new temporary file passed to the link-edit step. (rules UP-BR-003)
2. GIVEN map name: CICSMAP WHEN the screen map build processes these inputs THEN The source staged in &&TEMPM is assembled, and the object records go to the temporary file &&MAP for the link-edit. (UP-C02-AC-01; UP-BR-003)

### Requirement 2: UP-REQ-F-005 (design note)

**Business need (UP-C02-N-01):** The system shall turn each screen definition into a runnable screen layout, stored under the screen's name, for the online programs to show.

**As built today:** When the assembled map object is in the temporary file, the system shall link-edit it (HEWL, 'LIST,LET,XREF') into the load library as a member named after the map and then delete the temporary object file.

#### Acceptance criteria

1. When the assembled map object is in the temporary file, the system shall link-edit it (HEWL, 'LIST,LET,XREF') into the load library as a member named after the map and then delete the temporary object file. (rules UP-BR-004)
2. GIVEN map name: CICSMAP; high-level qualifier: AWS.M2 WHEN the screen map build processes these inputs THEN The map is stored as AWS.M2.CARDDEMO.LOADLIB(CICSMAP) and the temporary &&MAP file is deleted. (UP-C02-AC-02; UP-BR-004)

### Requirement 3: UP-REQ-F-006 (design note)

**Business need (UP-C02-N-02):** The system shall produce from the same screen definition the screen's field definitions, stored under the screen's name, for the online programs to use, and keep a build listing for it.

**As built today:** The system shall assemble the staged map source in DSECT mode (ASMA90, 'SYSPARM(DSECT),DECK,NOLOAD') with the CICS macro library, SYS1.MACLIB and CEE.SCEEMAC, writing the generated copybook as 80-byte fixed records to the copybook library member named after the map and the listing to the listing library member, keeping no object module.

#### Acceptance criteria

1. The system shall assemble the staged map source in DSECT mode (ASMA90, 'SYSPARM(DSECT),DECK,NOLOAD') with the CICS macro library, SYS1.MACLIB and CEE.SCEEMAC, writing the generated copybook as 80-byte fixed records to the copybook library member named after the map and the listing to the listing library member, keeping no object module. (rules UP-BR-005)
2. GIVEN map name: CICSMAP; high-level qualifier: AWS.M2 WHEN the screen map build processes these inputs THEN The copybook is written to AWS.M2.CARDDEMO.CPY(CICSMAP) and the listing to AWS.M2.CARDDEMO.LST(CICSMAP). (UP-C02-AC-03; UP-BR-005)
