# Design: Build screen maps (UP-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Builds each screen layout of the online application from its definition. One build produces two things: the runnable screen the online programs show, and the field definitions those programs use to read and fill it. Both must always come from the same screen definition, named after that screen, so programs and screens never fall out of step.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-003 | Assemble the physical screen map | design note | WHEN the map source has been copied into the work file, THE screen map build SHALL assemble it as a physical map (ASMA90, 'SYSPARM(MAP),DECK,NOLOAD') with the CICS macro library, SYS1.MACLIB and CEE.SCEEMAC, writing the object as 80-byte fixed records to a new temporary file passed to the link-edit step. | medium | samples/proc/BUILDBMS.prc:36-43, samples/proc/BUILDBMS.prc:49-62 |
| UP-BR-004 | Store the map in the load library | design note | WHEN the assembled map object is in the temporary file, THE screen map build SHALL link-edit it (HEWL, 'LIST,LET,XREF') into the load library as a member named after the map, then delete the temporary object file. | medium | samples/proc/BUILDBMS.prc:26, samples/proc/BUILDBMS.prc:68-72, samples/jcl/BMSCMP.jcl:38 |
| UP-BR-005 | Generate the symbolic map copybook | design note | THE screen map build SHALL assemble the staged map source in DSECT mode (ASMA90, 'SYSPARM(DSECT),DECK,NOLOAD') with the CICS macro library, SYS1.MACLIB and CEE.SCEEMAC, writing the generated copybook as 80-byte fixed records to the copybook library member named after the map and the listing to the listing library member, keeping no object module. | medium | samples/proc/BUILDBMS.prc:23-29, samples/proc/BUILDBMS.prc:78-92 |

### Worked examples

- UP-BR-003: map name = CICSMAP → The source staged in &&TEMPM is assembled, and the object records go to the temporary file &&MAP for the link-edit.
- UP-BR-004: map name = CICSMAP; high-level qualifier = AWS.M2 → The map is stored as AWS.M2.CARDDEMO.LOADLIB(CICSMAP) and the temporary &&MAP file is deleted.
- UP-BR-005: map name = CICSMAP; high-level qualifier = AWS.M2 → The copybook is written to AWS.M2.CARDDEMO.CPY(CICSMAP) and the listing to AWS.M2.CARDDEMO.LST(CICSMAP).

## Decision tables

None.

## Design notes

- UP-BR-003: A build step generates the runnable screen layout from the screen definition source as an intermediate artifact passed to the publishing step. In the new application this is the generation or compilation of the screen or view template from its definition.
- UP-BR-004: A publishing step stores the generated screen layout in the runnable artifact store under the screen's name, keeps a cross-reference listing, and removes the intermediate artifact.
- UP-BR-005: A code-generation step produces the screen's field model (a typed view model or DTO) from the same definition. It is stored in the shared definitions area under the screen's name, with its listing kept. No runnable artifact is produced. The generated field model and the published layout must come from the same source version.

## Open questions

None.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (3 in all).