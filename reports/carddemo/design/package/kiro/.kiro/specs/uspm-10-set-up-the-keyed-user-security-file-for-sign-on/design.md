# Design: Set up the keyed user security file for sign-on (USPM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Operations set up the initial users that sign-on checks: five administrators and five regular users, all with the starting password 'PASSWORD'. After set-up, sign-on must find every one of these users by user ID with the right password and user type.

Runs as service.

## Screens and components

No screens: it runs as service.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-077 | Stage the initial user security records | design note | THE user security set-up job (DUSRSECJ) SHALL delete any existing staging file 'AWS.M2.CARDDEMO.USRSEC.PS' and create a new one with fixed 80-byte records, cataloging it when the step ends normally and deleting it if the step fails. | medium | app/jcl/DUSRSECJ.jcl:23-26, app/jcl/DUSRSECJ.jcl:32-52, app/cpy/CSUSR01Y.cpy:17-23, app/cbl/COSGN00C.cbl:223-227 |
| USPM-BR-078 | Stage the initial user security records | business rule | THE user security set-up job SHALL load five administrators (type 'A': ADMIN001-ADMIN005 for MARGARET GOLD, RUSSELL RUSSELL, RAYMOND WHITMORE, EMMANUEL CASGRAIN, GRANVILLE LACHAPELLE) and five regular users (type 'U': USER0001-USER0005 for LAWRENCE THOMAS, AJITH KUMAR, LAURITZ ALME, AVERARDO MAZZI, LEE TING), all with the plain-text password 'PASSWORD'. | medium | app/jcl/DUSRSECJ.jcl:23-26, app/jcl/DUSRSECJ.jcl:32-52, app/cpy/CSUSR01Y.cpy:17-23, app/cbl/COSGN00C.cbl:223-227 |
| USPM-BR-079 | Load user security into the keyed file | business rule | AFTER the keyed user security file has been deleted and redefined, THE user security set-up job (DUSRSECJ, STEP03) SHALL copy every user record from the staging file ('AWS.M2.CARDDEMO.USRSEC.PS') into the keyed user security file ('AWS.M2.CARDDEMO.USRSEC.VSAM.KSDS'), which sign-on reads to check user IDs and passwords. | medium | app/jcl/DUSRSECJ.jcl:58-73, app/jcl/DUSRSECJ.jcl:76-88, app/cbl/COSGN00C.cbl:223-227 |

### Worked examples

- USPM-BR-077: existing staging file = present from an earlier run → It is deleted and replaced by a freshly built file of 80-byte records.
- USPM-BR-078: user ID = ADMIN001 → Staged as MARGARET GOLD, password 'PASSWORD', user type 'A' (administrator).
- USPM-BR-078: user ID = USER0005 → Staged as LEE TING, password 'PASSWORD', user type 'U' (regular user).
- USPM-BR-079: staging file = 10 user records ADMIN001-ADMIN005, USER0001-USER0005 → The keyed user security file holds those 10 users, keyed by the 8-character user ID.

## Decision tables

None.

## Design notes

- USPM-BR-077: Seed the user store from a versioned seed data set (migration or fixture) that is rebuilt from scratch on each run and applied all-or-nothing, so a failed load leaves no partial set.

## Open questions

- SME-242: Should loading user security records go ahead only if preparing the user security source file succeeded? (Batch operations team) On USPM-BR-079, USPM-BR-078.
- SME-243: When initial users are loaded into a user security file that already holds data, or when the load is run again, what should happen to a user ID that is already there: replace it, keep the existing record, or stop with an error? (Security team) On USPM-BR-079, USPM-BR-078.
- SME-244: The user security store is said to hold each user's credentials and role, but the records being loaded carry only user ID, first name, last name and password. How is an administrator told apart from a regular user? (Security team) On USPM-BR-079, USPM-BR-078.
- SME-245: The initial user load supplies fixed passwords (PASSWORDA and PASSWORDU). Should the new system keep these initial passwords? If so, in what protected form should they be stored? (Security team) On USPM-BR-079, USPM-BR-078.
- DEF-170: Confirm this is deliberate: All ten initial users, including the administrators, get the same password 'PASSWORD', stored unencrypted in the job's in-stream data and in the security file. (Subject-matter expert) On USPM-BR-078.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (4 in all).