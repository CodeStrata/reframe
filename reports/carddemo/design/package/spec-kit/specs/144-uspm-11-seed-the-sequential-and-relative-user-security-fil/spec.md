# Feature specification: Seed the sequential and relative user security files

**Feature:** USPM-C11 · User Security Profile Management · User Security Profile Management

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (USPM-C11)

As an operations administrator, I want to load seed users into the entry-sequenced and relative-record user security files, so that those files hold the initial set of users.

Operations load the same ten seed users (five administrators, five regular users, all with password 'PASSWORD') into the additional sequential and relative-record user stores. Both stores must end up holding exactly the seed users with the right user types.

**Acceptance scenarios:**

1. **Given** seed line: USER0003LAURITZ ALME PASSWORDU, **when** the User Security Seed Load processes these inputs, **then** User 'USER0003', LAURITZ ALME, password 'PASSWORD', type 'U' is written to the staging file. (USPM-C11-AC-01)
2. **Given** user ID: ADMIN001, **when** the User Security Seed Load processes these inputs, **then** MARGARET GOLD is stored with password 'PASSWORD' and user type 'A'. (USPM-C11-AC-02)
3. **Given** user ID: USER0005, **when** the User Security Seed Load processes these inputs, **then** LEE TING is stored with password 'PASSWORD' and user type 'U'. (USPM-C11-AC-03)
4. **Given** records in the staging file: 10 seed users, **when** the User Security Seed Load processes these inputs, **then** AWS.M2.CARDDEMO.USRSEC.VSAM.RRDS holds the 10 seed users. (USPM-C11-AC-04)
5. **Given** return code of the ESDS load step (STEP03): 12, **when** the User Security Seed Load processes these inputs, **then** The RRDS is still redefined and loaded. (USPM-C11-AC-05)
6. **Given** records in the staging file: 10 seed users, **when** the User Security Seed Load processes these inputs, **then** AWS.M2.CARDDEMO.USRSEC.VSAM.ESDS holds the 10 seed users in the order they were staged. (USPM-C11-AC-06)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C11-N-01**: The system shall provide ten seed users, each with password 'PASSWORD', and keep them only when the seed load completes. (restates USPM-REQ-F-075)
- **USPM-C11-N-02**: The system shall give user type 'A' (administrator) to ADMIN001 MARGARET GOLD, ADMIN002 RUSSELL RUSSELL, ADMIN003 RAYMOND WHITMORE, ADMIN004 EMMANUEL CASGRAIN and ADMIN005 GRANVILLE LACHAPELLE. (restates USPM-REQ-F-076)
- **USPM-C11-N-03**: The system shall give user type 'U' (regular user) to USER0001 LAWRENCE THOMAS, USER0002 AJITH KUMAR, USER0003 LAURITZ ALME, USER0004 AVERARDO MAZZI and USER0005 LEE TING. (restates USPM-REQ-F-077)
- **USPM-C11-N-04**: The system shall replace the contents of the sequential and relative-record user stores with exactly the seed users. (restates USPM-REQ-N-002, USPM-REQ-N-003)

## Requirements

### Functional requirements

- **USPM-REQ-F-075** (business rule): The system shall provide ten seed users, each with password 'PASSWORD', and keep them only when the seed load completes. *As built today:* The system shall, in the User Security Seed Load, create a new user security staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) of 80-byte records holding ten seed users, each with password 'PASSWORD', kept when the step ends normally and deleted if it fails. Rules: USPM-BR-080.
- **USPM-REQ-F-076** (business rule): The system shall give user type 'A' (administrator) to ADMIN001 MARGARET GOLD, ADMIN002 RUSSELL RUSSELL, ADMIN003 RAYMOND WHITMORE, ADMIN004 EMMANUEL CASGRAIN and ADMIN005 GRANVILLE LACHAPELLE. *As built today:* The system shall, in the User Security Seed Load, give user type 'A' (administrator) to ADMIN001 MARGARET GOLD, ADMIN002 RUSSELL RUSSELL, ADMIN003 RAYMOND WHITMORE, ADMIN004 EMMANUEL CASGRAIN and ADMIN005 GRANVILLE LACHAPELLE. Rules: USPM-BR-081.
- **USPM-REQ-F-077** (business rule): The system shall give user type 'U' (regular user) to USER0001 LAWRENCE THOMAS, USER0002 AJITH KUMAR, USER0003 LAURITZ ALME, USER0004 AVERARDO MAZZI and USER0005 LEE TING. *As built today:* The system shall, in the User Security Seed Load, give user type 'U' (regular user) to USER0001 LAWRENCE THOMAS, USER0002 AJITH KUMAR, USER0003 LAURITZ ALME, USER0004 AVERARDO MAZZI and USER0005 LEE TING. Rules: USPM-BR-082.
- **USPM-REQ-N-002** (design note): The system shall replace the contents of the sequential and relative-record user stores with exactly the seed users. *As built today:* The system shall, in the User Security Seed Load, delete and redefine the relative-record user security file (AWS.M2.CARDDEMO.USRSEC.VSAM.RRDS) and then copy every record of the staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) into it, whatever the return codes of earlier steps. Rules: USPM-BR-083.
- **USPM-REQ-N-003** (design note): The system shall replace the contents of the sequential and relative-record user stores with exactly the seed users. *As built today:* The system shall, in the User Security Seed Load, delete and redefine the entry-sequenced user security file (AWS.M2.CARDDEMO.USRSEC.VSAM.ESDS) and then copy every record of the staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) into it, whatever the return codes of earlier steps. Rules: USPM-BR-084.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-080 | Create user security staging file from seed data | business rule | THE User Security Seed Load SHALL create a new user security staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) of 80-byte records holding ten seed users, each with password 'PASSWORD', kept when the step ends normally and deleted if it fails. | medium | app/jcl/ESDSRRDS.jcl:24-27, app/jcl/ESDSRRDS.jcl:33-53, app/cpy/CSUSR01Y.cpy:17-23 |
| USPM-BR-081 | Create user security staging file from seed data | business rule | THE User Security Seed Load SHALL give user type 'A' (administrator) to ADMIN001 MARGARET GOLD, ADMIN002 RUSSELL RUSSELL, ADMIN003 RAYMOND WHITMORE, ADMIN004 EMMANUEL CASGRAIN and ADMIN005 GRANVILLE LACHAPELLE. | medium | app/jcl/ESDSRRDS.jcl:24-27, app/jcl/ESDSRRDS.jcl:33-53, app/cpy/CSUSR01Y.cpy:17-23 |
| USPM-BR-082 | Create user security staging file from seed data | business rule | THE User Security Seed Load SHALL give user type 'U' (regular user) to USER0001 LAWRENCE THOMAS, USER0002 AJITH KUMAR, USER0003 LAURITZ ALME, USER0004 AVERARDO MAZZI and USER0005 LEE TING. | medium | app/jcl/ESDSRRDS.jcl:24-27, app/jcl/ESDSRRDS.jcl:33-53, app/cpy/CSUSR01Y.cpy:17-23 |
| USPM-BR-083 | Load user security file from staging | design note | THE User Security Seed Load SHALL delete and redefine the relative-record user security file (AWS.M2.CARDDEMO.USRSEC.VSAM.RRDS) and then copy every record of the user security staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) into it, whatever the return codes of earlier steps. | medium | app/jcl/ESDSRRDS.jcl:93-121 |
| USPM-BR-084 | Load staged users into user security file | design note | THE User Security Seed Load SHALL delete and redefine the entry-sequenced user security file (AWS.M2.CARDDEMO.USRSEC.VSAM.ESDS) and then copy every record of the user security staging file (AWS.M2.CARDDEMO.ESDSRRDS.PS) into it, whatever the return codes of earlier steps. | medium | app/jcl/ESDSRRDS.jcl:59-87 |

### Key entities

None found in the source.

### Needs clarification

- SME-243: When initial users are loaded into a user security file that already holds data, or when the load is run again, what should happen to a user ID that is already there: replace it, keep the existing record, or stop with an error? (Security team) On USPM-BR-082, USPM-BR-083, USPM-BR-084.
- SME-245: The initial user load supplies fixed passwords (PASSWORDA and PASSWORDU). Should the new system keep these initial passwords? If so, in what protected form should they be stored? (Security team) On USPM-BR-082, USPM-BR-083, USPM-BR-084.
- SME-246: The rules name different user security stores as the load target: a relative-record file, an entry-sequenced file and a keyed file. Which one is the official store that sign-on uses in the new system? (Security team / Data architecture) On USPM-BR-082, USPM-BR-083, USPM-BR-084.
- DEF-167: Is this intended? The staging file is allocated on UNIT=SYSAD, which looks like a misspelling of the usual SYSDA unit name; unless the installation defines SYSAD, the step fails allocation and no staging file is created. (Subject-matter expert) On USPM-BR-082.
- DEF-168: Is this intended? No step after the staging step carries a COND, so the loads are attempted even when an earlier step failed, and no program in the source reads the RRDS or ESDS user security copies. (Subject-matter expert) On USPM-BR-083.

### Decision table gaps

None.
