# Seed the sequential and relative user security files (USPM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

User Security Profile Management · User Security Profile Management · runs as scheduled job · risk high

## Introduction

Operations load the same ten seed users (five administrators, five regular users, all with password 'PASSWORD') into the additional sequential and relative-record user stores. Both stores must end up holding exactly the seed users with the right user types.

**User story:** As an operations administrator, I want to load seed users into the entry-sequenced and relative-record user security files, so that those files hold the initial set of users.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C11-N-01**: The system shall provide ten seed users, each with password 'PASSWORD', and keep them only when the seed load completes. (restates USPM-REQ-F-075)
- **USPM-C11-N-02**: The system shall give user type 'A' (administrator) to ADMIN001 MARGARET GOLD, ADMIN002 RUSSELL RUSSELL, ADMIN003 RAYMOND WHITMORE, ADMIN004 EMMANUEL CASGRAIN and ADMIN005 GRANVILLE LACHAPELLE. (restates USPM-REQ-F-076)
- **USPM-C11-N-03**: The system shall give user type 'U' (regular user) to USER0001 LAWRENCE THOMAS, USER0002 AJITH KUMAR, USER0003 LAURITZ ALME, USER0004 AVERARDO MAZZI and USER0005 LEE TING. (restates USPM-REQ-F-077)
- **USPM-C11-N-04**: The system shall replace the contents of the sequential and relative-record user stores with exactly the seed users. (restates USPM-REQ-N-002, USPM-REQ-N-003)

## Requirements

### Requirement 1: USPM-REQ-F-075 (business rule)

**Business need (USPM-C11-N-01):** The system shall provide ten seed users, each with password 'PASSWORD', and keep them only when the seed load completes.

**As built today:** The system shall, in the User Security Seed Load, create a new user security staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) of 80-byte records holding ten seed users, each with password 'PASSWORD', kept when the step ends normally and deleted if it fails.

#### Acceptance criteria

1. The system shall, in the User Security Seed Load, create a new user security staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) of 80-byte records holding ten seed users, each with password 'PASSWORD', kept when the step ends normally and deleted if it fails. (rules USPM-BR-080)
2. GIVEN seed line: USER0003LAURITZ ALME PASSWORDU WHEN the User Security Seed Load processes these inputs THEN User 'USER0003', LAURITZ ALME, password 'PASSWORD', type 'U' is written to the staging file. (USPM-C11-AC-01; USPM-BR-080)

### Requirement 2: USPM-REQ-F-076 (business rule)

**Business need (USPM-C11-N-02):** The system shall give user type 'A' (administrator) to ADMIN001 MARGARET GOLD, ADMIN002 RUSSELL RUSSELL, ADMIN003 RAYMOND WHITMORE, ADMIN004 EMMANUEL CASGRAIN and ADMIN005 GRANVILLE LACHAPELLE.

**As built today:** The system shall, in the User Security Seed Load, give user type 'A' (administrator) to ADMIN001 MARGARET GOLD, ADMIN002 RUSSELL RUSSELL, ADMIN003 RAYMOND WHITMORE, ADMIN004 EMMANUEL CASGRAIN and ADMIN005 GRANVILLE LACHAPELLE.

#### Acceptance criteria

1. The system shall, in the User Security Seed Load, give user type 'A' (administrator) to ADMIN001 MARGARET GOLD, ADMIN002 RUSSELL RUSSELL, ADMIN003 RAYMOND WHITMORE, ADMIN004 EMMANUEL CASGRAIN and ADMIN005 GRANVILLE LACHAPELLE. (rules USPM-BR-081)
2. GIVEN user ID: ADMIN001 WHEN the User Security Seed Load processes these inputs THEN MARGARET GOLD is stored with password 'PASSWORD' and user type 'A'. (USPM-C11-AC-02; USPM-BR-081)

### Requirement 3: USPM-REQ-F-077 (business rule)

**Business need (USPM-C11-N-03):** The system shall give user type 'U' (regular user) to USER0001 LAWRENCE THOMAS, USER0002 AJITH KUMAR, USER0003 LAURITZ ALME, USER0004 AVERARDO MAZZI and USER0005 LEE TING.

**As built today:** The system shall, in the User Security Seed Load, give user type 'U' (regular user) to USER0001 LAWRENCE THOMAS, USER0002 AJITH KUMAR, USER0003 LAURITZ ALME, USER0004 AVERARDO MAZZI and USER0005 LEE TING.

#### Acceptance criteria

1. The system shall, in the User Security Seed Load, give user type 'U' (regular user) to USER0001 LAWRENCE THOMAS, USER0002 AJITH KUMAR, USER0003 LAURITZ ALME, USER0004 AVERARDO MAZZI and USER0005 LEE TING. (rules USPM-BR-082)
2. GIVEN user ID: USER0005 WHEN the User Security Seed Load processes these inputs THEN LEE TING is stored with password 'PASSWORD' and user type 'U'. (USPM-C11-AC-03; USPM-BR-082)

### Requirement 4: USPM-REQ-N-002 (design note)

**Business need (USPM-C11-N-04):** The system shall replace the contents of the sequential and relative-record user stores with exactly the seed users.

**As built today:** The system shall, in the User Security Seed Load, delete and redefine the relative-record user security file (AWS.M2.CARDDEMO.USRSEC.VSAM.RRDS) and then copy every record of the staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) into it, whatever the return codes of earlier steps.

#### Acceptance criteria

1. The system shall, in the User Security Seed Load, delete and redefine the relative-record user security file (AWS.M2.CARDDEMO.USRSEC.VSAM.RRDS) and then copy every record of the staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) into it, whatever the return codes of earlier steps. (rules USPM-BR-083)
2. GIVEN records in the staging file: 10 seed users WHEN the User Security Seed Load processes these inputs THEN AWS.M2.CARDDEMO.USRSEC.VSAM.RRDS holds the 10 seed users. (USPM-C11-AC-04; USPM-BR-083)
3. GIVEN return code of the ESDS load step (STEP03): 12 WHEN the User Security Seed Load processes these inputs THEN The RRDS is still redefined and loaded. (USPM-C11-AC-05; USPM-BR-083)

### Requirement 5: USPM-REQ-N-003 (design note)

**Business need (USPM-C11-N-04):** The system shall replace the contents of the sequential and relative-record user stores with exactly the seed users.

**As built today:** The system shall, in the User Security Seed Load, delete and redefine the entry-sequenced user security file (AWS.M2.CARDDEMO.USRSEC.VSAM.ESDS) and then copy every record of the staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) into it, whatever the return codes of earlier steps.

#### Acceptance criteria

1. The system shall, in the User Security Seed Load, delete and redefine the entry-sequenced user security file (AWS.M2.CARDDEMO.USRSEC.VSAM.ESDS) and then copy every record of the staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) into it, whatever the return codes of earlier steps. (rules USPM-BR-084)
2. GIVEN records in the staging file: 10 seed users WHEN the User Security Seed Load processes these inputs THEN AWS.M2.CARDDEMO.USRSEC.VSAM.ESDS holds the 10 seed users in the order they were staged. (USPM-C11-AC-06; USPM-BR-084)

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-080 | Create user security staging file from seed data | business rule | THE User Security Seed Load SHALL create a new user security staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) of 80-byte records holding ten seed users, each with password 'PASSWORD', kept when the step ends normally and deleted if it fails. | medium | app/jcl/ESDSRRDS.jcl:24-27, app/jcl/ESDSRRDS.jcl:33-53, app/cpy/CSUSR01Y.cpy:17-23 |
| USPM-BR-081 | Create user security staging file from seed data | business rule | THE User Security Seed Load SHALL give user type 'A' (administrator) to ADMIN001 MARGARET GOLD, ADMIN002 RUSSELL RUSSELL, ADMIN003 RAYMOND WHITMORE, ADMIN004 EMMANUEL CASGRAIN and ADMIN005 GRANVILLE LACHAPELLE. | medium | app/jcl/ESDSRRDS.jcl:24-27, app/jcl/ESDSRRDS.jcl:33-53, app/cpy/CSUSR01Y.cpy:17-23 |
| USPM-BR-082 | Create user security staging file from seed data | business rule | THE User Security Seed Load SHALL give user type 'U' (regular user) to USER0001 LAWRENCE THOMAS, USER0002 AJITH KUMAR, USER0003 LAURITZ ALME, USER0004 AVERARDO MAZZI and USER0005 LEE TING. | medium | app/jcl/ESDSRRDS.jcl:24-27, app/jcl/ESDSRRDS.jcl:33-53, app/cpy/CSUSR01Y.cpy:17-23 |
| USPM-BR-083 | Load user security file from staging | design note | THE User Security Seed Load SHALL delete and redefine the relative-record user security file (AWS.M2.CARDDEMO.USRSEC.VSAM.RRDS) and then copy every record of the user security staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) into it, whatever the return codes of earlier steps. | medium | app/jcl/ESDSRRDS.jcl:93-121 |
| USPM-BR-084 | Load staged users into user security file | design note | THE User Security Seed Load SHALL delete and redefine the entry-sequenced user security file (AWS.M2.CARDDEMO.USRSEC.VSAM.ESDS) and then copy every record of the user security staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) into it, whatever the return codes of earlier steps. | medium | app/jcl/ESDSRRDS.jcl:59-87 |

### Worked examples

- USPM-BR-080: seed line = USER0003LAURITZ ALME PASSWORDU → User 'USER0003', LAURITZ ALME, password 'PASSWORD', type 'U' is written to the staging file.
- USPM-BR-081: user ID = ADMIN001 → MARGARET GOLD is stored with password 'PASSWORD' and user type 'A'.
- USPM-BR-082: user ID = USER0005 → LEE TING is stored with password 'PASSWORD' and user type 'U'.
- USPM-BR-083: records in the staging file = 10 seed users → AWS.M2.CARDDEMO.USRSEC.VSAM.RRDS holds the 10 seed users.
- USPM-BR-083: return code of the ESDS load step (STEP03) = 12 → The RRDS is still redefined and loaded.
- USPM-BR-084: records in the staging file = 10 seed users → AWS.M2.CARDDEMO.USRSEC.VSAM.ESDS holds the 10 seed users in the order they were staged.

## Decision tables

None.

## Design notes

- USPM-BR-083: A seed step that empties the relative-record user store and loads every seed user into it, run regardless of earlier steps' outcome; if the modern design needs no separate store, it becomes a no-op on the single user store.
- USPM-BR-084: A seed step that empties the entry-sequenced user store and loads every seed user into it in seed order, run regardless of earlier steps' outcome; if the modern design needs no separate store, it becomes a no-op on the single user store.

## Open questions

- SME-243: When initial users are loaded into a user security file that already holds data, or when the load is run again, what should happen to a user ID that is already there: replace it, keep the existing record, or stop with an error? (Security team) On USPM-BR-082, USPM-BR-083, USPM-BR-084.
- SME-245: The initial user load supplies fixed passwords (PASSWORDA and PASSWORDU). Should the new system keep these initial passwords? If so, in what protected form should they be stored? (Security team) On USPM-BR-082, USPM-BR-083, USPM-BR-084.
- SME-246: The rules name different user security stores as the load target: a relative-record file, an entry-sequenced file and a keyed file. Which one is the official store that sign-on uses in the new system? (Security team / Data architecture) On USPM-BR-082, USPM-BR-083, USPM-BR-084.
- DEF-167: Is this intended? The staging file is allocated on UNIT=SYSAD, which looks like a misspelling of the usual SYSDA unit name; unless the installation defines SYSAD, the step fails allocation and no staging file is created. (Subject-matter expert) On USPM-BR-082.
- DEF-168: Is this intended? No step after the staging step carries a COND, so the loads are attempted even when an earlier step failed, and no program in the source reads the RRDS or ESDS user security copies. (Subject-matter expert) On USPM-BR-083.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (6 in all).
