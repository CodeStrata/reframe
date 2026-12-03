# Requirements: Set up the keyed user security file for sign-on (USPM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

User Security Profile Management · User Security Profile Management · runs as service · risk high

## Introduction

Operations set up the initial users that sign-on checks: five administrators and five regular users, all with the starting password 'PASSWORD'. After set-up, sign-on must find every one of these users by user ID with the right password and user type.

**User story:** As an operations administrator, I want to load the initial user security records into the keyed user security file, so that sign-on can check user IDs and passwords.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C10-N-01**: The system shall provide an initial set of users: administrators (type 'A') ADMIN001-ADMIN005 for MARGARET GOLD, RUSSELL RUSSELL, RAYMOND WHITMORE, EMMANUEL CASGRAIN and GRANVILLE LACHAPELLE, and regular users (type 'U') USER0001-USER0005 for LAWRENCE THOMAS, AJITH KUMAR, LAURITZ ALME, AVERARDO MAZZI and LEE TING, all with password 'PASSWORD'. (restates USPM-REQ-F-073, USPM-REQ-N-001)
- **USPM-C10-N-02**: The system shall make every initial user available to sign-on, found by user ID to check the password, replacing any earlier set. (restates USPM-REQ-F-074, USPM-REQ-N-001)

## Requirements

### Requirement 1: USPM-REQ-N-001 (design note)

**Business need (USPM-C10-N-01, USPM-C10-N-02):** The system shall provide an initial set of users: administrators (type 'A') ADMIN001-ADMIN005 for MARGARET GOLD, RUSSELL RUSSELL, RAYMOND WHITMORE, EMMANUEL CASGRAIN and GRANVILLE LACHAPELLE, and regular users (type 'U') USER0001-USER0005 for LAWRENCE THOMAS, AJITH KUMAR, LAURITZ ALME, AVERARDO MAZZI and LEE TING, all with password 'PASSWORD'. The system shall make every initial user available to sign-on, found by user ID to check the password, replacing any earlier set.

**As built today:** The system shall, in the user security set-up job (DUSRSECJ), delete any existing staging file 'AWS.M2.CARDDEMO.USRSEC.PS' and create a new one with fixed 80-byte records, cataloging it when the step ends normally and deleting it if the step fails.

#### Acceptance criteria

1. The system shall, in the user security set-up job (DUSRSECJ), delete any existing staging file 'AWS.M2.CARDDEMO.USRSEC.PS' and create a new one with fixed 80-byte records, cataloging it when the step ends normally and deleting it if the step fails. (rules USPM-BR-077)
2. GIVEN existing staging file: present from an earlier run WHEN the user security set-up job (DUSRSECJ) processes these inputs THEN It is deleted and replaced by a freshly built file of 80-byte records. (USPM-C10-AC-01; USPM-BR-077)

### Requirement 2: USPM-REQ-F-073 (business rule)

**Business need (USPM-C10-N-01):** The system shall provide an initial set of users: administrators (type 'A') ADMIN001-ADMIN005 for MARGARET GOLD, RUSSELL RUSSELL, RAYMOND WHITMORE, EMMANUEL CASGRAIN and GRANVILLE LACHAPELLE, and regular users (type 'U') USER0001-USER0005 for LAWRENCE THOMAS, AJITH KUMAR, LAURITZ ALME, AVERARDO MAZZI and LEE TING, all with password 'PASSWORD'.

**As built today:** The system shall, in the user security set-up job, load five administrators (type 'A': ADMIN001-ADMIN005 for MARGARET GOLD, RUSSELL RUSSELL, RAYMOND WHITMORE, EMMANUEL CASGRAIN, GRANVILLE LACHAPELLE) and five regular users (type 'U': USER0001-USER0005 for LAWRENCE THOMAS, AJITH KUMAR, LAURITZ ALME, AVERARDO MAZZI, LEE TING), all with the plain-text password 'PASSWORD'.

#### Acceptance criteria

1. The system shall, in the user security set-up job, load five administrators (type 'A': ADMIN001-ADMIN005 for MARGARET GOLD, RUSSELL RUSSELL, RAYMOND WHITMORE, EMMANUEL CASGRAIN, GRANVILLE LACHAPELLE) and five regular users (type 'U': USER0001-USER0005 for LAWRENCE THOMAS, AJITH KUMAR, LAURITZ ALME, AVERARDO MAZZI, LEE TING), all with the plain-text password 'PASSWORD'. (rules USPM-BR-078)
2. GIVEN user ID: ADMIN001 WHEN the user security set-up job processes these inputs THEN Staged as MARGARET GOLD, password 'PASSWORD', user type 'A' (administrator). (USPM-C10-AC-02; USPM-BR-078)
3. GIVEN user ID: USER0005 WHEN the user security set-up job processes these inputs THEN Staged as LEE TING, password 'PASSWORD', user type 'U' (regular user). (USPM-C10-AC-03; USPM-BR-078)

### Requirement 3: USPM-REQ-F-074 (business rule)

**Business need (USPM-C10-N-02):** The system shall make every initial user available to sign-on, found by user ID to check the password, replacing any earlier set.

**As built today:** When the keyed user security file has been deleted and redefined, the system shall copy every user record from the staging file 'AWS.M2.CARDDEMO.USRSEC.PS' into the keyed user security file 'AWS.M2.CARDDEMO.USRSEC.VSAM.KSDS', which sign-on reads to check user IDs and passwords.

#### Acceptance criteria

1. When the keyed user security file has been deleted and redefined, the system shall copy every user record from the staging file 'AWS.M2.CARDDEMO.USRSEC.PS' into the keyed user security file 'AWS.M2.CARDDEMO.USRSEC.VSAM.KSDS', which sign-on reads to check user IDs and passwords. (rules USPM-BR-079)
2. GIVEN staging file: 10 user records ADMIN001-ADMIN005, USER0001-USER0005 WHEN the user security set-up job (DUSRSECJ, STEP03) processes these inputs THEN The keyed user security file holds those 10 users, keyed by the 8-character user ID. (USPM-C10-AC-04; USPM-BR-079)
