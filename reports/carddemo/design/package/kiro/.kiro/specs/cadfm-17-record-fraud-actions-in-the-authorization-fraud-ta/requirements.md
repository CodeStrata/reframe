# Requirements: Record fraud actions in the authorization fraud table (CADFM-C17)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Card Authorization Decision and Fraud Management · runs as online · risk high

## Introduction

Keeps a dated fraud record for each authorization that is marked as fraud or has its fraud mark removed, holding the authorization's details, the account and customer, the latest action and the date it was reported. Each authorization, identified by card number and authorization date and time, has at most one fraud record, which is updated on later actions. Every outcome returns a clear success or failure status and message to the screen that asked for it.

**User story:** As a fraud analyst, I want every fraud marking or removal recorded against the authorization in the fraud table, so that there is a dated record of each authorization's fraud status.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C17-N-01**: The system shall record every fraud marking ('F') or removal ('R') against the authorization, with the authorization's details, the action as the fraud flag, the account and customer IDs, and today's date (month/day/year) as the fraud report date. The authorization is identified by its card number and its authorization date and time. (restates CADFM-REQ-F-129, CADFM-REQ-F-130)
- **CADFM-C17-N-02**: The system shall keep one fraud record per authorization. The first action adds it and confirms with status 'S' and 'ADD SUCCESS'. A later action updates that record's fraud flag and fraud report date to today and confirms with status 'S' and 'UPDT SUCCESS'. (restates CADFM-REQ-F-131, CADFM-REQ-F-132, CADFM-REQ-F-133)
- **CADFM-C17-N-03**: The system shall return status 'F' when the fraud record cannot be saved: ' SYSTEM ERROR DB2: CODE:' when adding fails, or ' UPDT ERROR DB2: CODE:' when updating fails, each followed by the database error code, ', STATE: ' and the database state. (restates CADFM-REQ-F-134, CADFM-REQ-F-135)

## Requirements

### Requirement 1: CADFM-REQ-F-129 (business rule)

**Business need (CADFM-C17-N-01):** The system shall record every fraud marking ('F') or removal ('R') against the authorization, with the authorization's details, the action as the fraud flag, the account and customer IDs, and today's date (month/day/year) as the fraud report date. The authorization is identified by its card number and its authorization date and time.

**As built today:** When an authorization is marked as fraud ('F') or its fraud mark is removed ('R'), the system shall add a row to the authorization fraud table holding the authorization's details, the fraud action as the fraud flag, the account and customer IDs, and today's date in month/day/year form as the fraud report date.

#### Acceptance criteria

1. When an authorization is marked as fraud ('F') or its fraud mark is removed ('R'), the system shall add a row to the authorization fraud table holding the authorization's details, the fraud action as the fraud flag, the account and customer IDs, and today's date in month/day/year form as the fraud report date. (rules CADFM-BR-133, CADFM-BR-126)
2. GIVEN Card number: 4111111111111111; Fraud action: F; Account ID: 00000000011; Customer ID: 000000001 WHEN the fraud recording program processes these inputs THEN A fraud row is added for the card and authorization with fraud flag 'F', account 00000000011, customer 000000001 and today's report date. (CADFM-C17-AC-01; CADFM-BR-133)

### Requirement 2: CADFM-REQ-F-130 (design note)

**Business need (CADFM-C17-N-01):** The system shall record every fraud marking ('F') or removal ('R') against the authorization, with the authorization's details, the action as the fraud flag, the account and customer IDs, and today's date (month/day/year) as the fraud report date. The authorization is identified by its card number and its authorization date and time.

**As built today:** The system shall identify the authorization in the fraud table by card number and an authorization timestamp built from the authorization's original date and its time of day (999999999 minus the stored complemented time), in the form YY-MM-DD HH.MI.SS plus milliseconds.

#### Acceptance criteria

1. The system shall identify the authorization in the fraud table by card number and an authorization timestamp built from the authorization's original date and its time of day (999999999 minus the stored complemented time), in the form YY-MM-DD HH.MI.SS plus milliseconds. (rules CADFM-BR-134, CADFM-BR-135)
2. GIVEN Authorization original date: 260530; Stored authorization time: 857777876 WHEN the fraud recording program processes these inputs THEN The authorization timestamp is 26-05-30 14.22.21.123 (999999999 - 857777876 = 142222123). (CADFM-C17-AC-02; CADFM-BR-134)

### Requirement 3: CADFM-REQ-F-131 (business rule)

**Business need (CADFM-C17-N-02):** The system shall keep one fraud record per authorization. The first action adds it and confirms with status 'S' and 'ADD SUCCESS'. A later action updates that record's fraud flag and fraud report date to today and confirms with status 'S' and 'UPDT SUCCESS'.

**As built today:** When the fraud row is added successfully, the system shall return status 'S' with the message 'ADD SUCCESS'.

#### Acceptance criteria

1. When the fraud row is added successfully, the system shall return status 'S' with the message 'ADD SUCCESS'. (rules CADFM-BR-136)
2. GIVEN Existing fraud row for card and timestamp: none; Fraud action: F WHEN the fraud recording program processes these inputs THEN Status 'S', message 'ADD SUCCESS'. (CADFM-C17-AC-03; CADFM-BR-136)

### Requirement 4: CADFM-REQ-F-132 (business rule)

**Business need (CADFM-C17-N-02):** The system shall keep one fraud record per authorization. The first action adds it and confirms with status 'S' and 'ADD SUCCESS'. A later action updates that record's fraud flag and fraud report date to today and confirms with status 'S' and 'UPDT SUCCESS'.

**As built today:** When a fraud row already exists for the same card number and authorization timestamp (duplicate, SQLCODE -803), the system shall instead update that row's fraud flag to the requested action and its fraud report date to today.

#### Acceptance criteria

1. When a fraud row already exists for the same card number and authorization timestamp (duplicate, SQLCODE -803), the system shall instead update that row's fraud flag to the requested action and its fraud report date to today. (rules CADFM-BR-137)
2. GIVEN A fraud row already exists for card number 4111111111111111 and authorization timestamp 26-11-30 14.25.07 plus milliseconds, with fraud flag 'F' and an earlier fraud report date WHEN Action 'R' is recorded for that same authorization THEN Adding the row is rejected as a duplicate (SQLCODE -803), and the existing row's fraud flag is updated to 'R' and its fraud report date to today, without adding a second row (CADFM-C17-AC-05; CADFM-BR-137)

### Requirement 5: CADFM-REQ-F-133 (business rule)

**Business need (CADFM-C17-N-02):** The system shall keep one fraud record per authorization. The first action adds it and confirms with status 'S' and 'ADD SUCCESS'. A later action updates that record's fraud flag and fraud report date to today and confirms with status 'S' and 'UPDT SUCCESS'.

**As built today:** When the existing fraud row is updated successfully, the system shall return status 'S' with the message 'UPDT SUCCESS'.

#### Acceptance criteria

1. When the existing fraud row is updated successfully, the system shall return status 'S' with the message 'UPDT SUCCESS'. (rules CADFM-BR-138)
2. GIVEN Existing fraud row: yes; Fraud action: R WHEN the fraud recording program processes these inputs THEN Status 'S', message 'UPDT SUCCESS'. (CADFM-C17-AC-04; CADFM-BR-138)

### Requirement 6: CADFM-REQ-F-134 (error handling)

**Business need (CADFM-C17-N-03):** The system shall return status 'F' when the fraud record cannot be saved: ' SYSTEM ERROR DB2: CODE:' when adding fails, or ' UPDT ERROR DB2: CODE:' when updating fails, each followed by the database error code, ', STATE: ' and the database state.

**As built today:** If adding the fraud row fails for any reason other than a duplicate, then the system shall return status 'F' with the message ' SYSTEM ERROR DB2: CODE:' followed by the SQLCODE, ', STATE: ' and the SQLSTATE.

#### Acceptance criteria

1. If adding the fraud row fails for any reason other than a duplicate, then the system shall return status 'F' with the message ' SYSTEM ERROR DB2: CODE:' followed by the SQLCODE, ', STATE: ' and the SQLSTATE. (rules CADFM-BR-128)
2. GIVEN No fraud row exists for the authorization, and adding the row fails with an SQLCODE other than -803 WHEN Action 'F' is recorded for the authorization THEN Status 'F' is returned with the message ' SYSTEM ERROR DB2: CODE:' followed by the SQLCODE, ', STATE: ' and the SQLSTATE (CADFM-C17-AC-06; CADFM-BR-128)

### Requirement 7: CADFM-REQ-F-135 (error handling)

**Business need (CADFM-C17-N-03):** The system shall return status 'F' when the fraud record cannot be saved: ' SYSTEM ERROR DB2: CODE:' when adding fails, or ' UPDT ERROR DB2: CODE:' when updating fails, each followed by the database error code, ', STATE: ' and the database state.

**As built today:** If updating the existing fraud row fails, then the system shall return status 'F' with the message ' UPDT ERROR DB2: CODE:' followed by the SQLCODE, ', STATE: ' and the SQLSTATE.

#### Acceptance criteria

1. If updating the existing fraud row fails, then the system shall return status 'F' with the message ' UPDT ERROR DB2: CODE:' followed by the SQLCODE, ', STATE: ' and the SQLSTATE. (rules CADFM-BR-129)
2. GIVEN A fraud row already exists for the authorization's card number and timestamp, and updating that row fails WHEN Action 'R' is recorded for the authorization THEN Status 'F' is returned with the message ' UPDT ERROR DB2: CODE:' followed by the SQLCODE, ', STATE: ' and the SQLSTATE (CADFM-C17-AC-07; CADFM-BR-129)
