# Requirements: Mark or unmark an authorization as fraud (CADFM-C16)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Card Authorization Decision and Fraud Management · runs as online · risk medium

## Introduction

Saves a fraud mark or unmark, made from the authorization detail view, on the pending authorization together with the date it was reported, after the fraud service has recorded it. The change must be all or nothing: if the fraud service fails, or the authorization cannot be saved afterwards, everything is rolled back, including the fraud service's record.

**User story:** As a card operations staff member, I want to mark a selected authorization as fraud or remove its fraud mark, so that fraudulent authorizations are flagged and the decision is saved on the pending authorization.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C16-N-01**: The system shall, on PF5 from the authorization detail view, switch the authorization's fraud status (fraud confirmed becomes removed 'R', anything else becomes fraud confirmed 'F') and send the updated authorization with the account and customer number to the fraud service. (restates CADFM-REQ-F-124)
- **CADFM-C16-N-02**: The system shall, once the fraud service reports success ('S'), save the updated authorization with today's date (month/day/year) as its fraud report date. It then shows 'AUTH FRAUD REMOVED...' when fraud was removed and 'AUTH MARKED FRAUD...' otherwise. (restates CADFM-REQ-F-125)
- **CADFM-C16-N-03**: The system shall keep the fraud service's record and the saved authorization consistent and roll back all work whenever either step fails. It shows the fraud service's message when the service reports failure ('F'), no message when the service could not be called, and ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the status code when saving the authorization fails. (restates CADFM-REQ-F-126, CADFM-REQ-F-127, CADFM-REQ-F-128)

## Requirements

### Requirement 1: CADFM-REQ-F-124 (business rule)

**Business need (CADFM-C16-N-01):** The system shall, on PF5 from the authorization detail view, switch the authorization's fraud status (fraud confirmed becomes removed 'R', anything else becomes fraud confirmed 'F') and send the updated authorization with the account and customer number to the fraud service.

**As built today:** When a user presses PF5 on the authorization detail screen, the system shall flip the selected authorization's fraud status (fraud-confirmed becomes fraud-removed 'R', otherwise it becomes fraud-confirmed 'F') and send the updated authorization with the account and customer number to the fraud service.

#### Acceptance criteria

1. When a user presses PF5 on the authorization detail screen, the system shall flip the selected authorization's fraud status (fraud-confirmed becomes fraud-removed 'R', otherwise it becomes fraud-confirmed 'F') and send the updated authorization with the account and customer number to the fraud service. (rules CADFM-BR-124)
2. GIVEN Key pressed: PF5; Current fraud status: not fraud WHEN the Authorization Fraud Marking processes these inputs THEN The authorization is sent to the fraud service with action 'F' (report fraud) (CADFM-C16-AC-01; CADFM-BR-124) *Legacy interaction: PF5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Key pressed: PF5; Current fraud status: fraud confirmed WHEN the Authorization Fraud Marking processes these inputs THEN The authorization is sent to the fraud service with action 'R' (remove fraud) (CADFM-C16-AC-02; CADFM-BR-124) *Legacy interaction: PF5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: CADFM-REQ-F-125 (business rule)

**Business need (CADFM-C16-N-02):** The system shall, once the fraud service reports success ('S'), save the updated authorization with today's date (month/day/year) as its fraud report date. It then shows 'AUTH FRAUD REMOVED...' when fraud was removed and 'AUTH MARKED FRAUD...' otherwise.

**As built today:** When the fraud service reports success ('S'), the system shall replace the stored pending authorization detail with the updated authorization, including the fraud report date stamped with today's date in month/day/year form, commit the work, and show 'AUTH FRAUD REMOVED...' if fraud was removed or 'AUTH MARKED FRAUD...' otherwise.

#### Acceptance criteria

1. When the fraud service reports success ('S'), the system shall replace the stored pending authorization detail with the updated authorization, including the fraud report date stamped with today's date in month/day/year form, commit the work, and show 'AUTH FRAUD REMOVED...' if fraud was removed or 'AUTH MARKED FRAUD...' otherwise. (rules CADFM-BR-125, CADFM-BR-126)
2. GIVEN Fraud action: F; Fraud service status: S; Database update: succeeds WHEN the Authorization Fraud Marking processes these inputs THEN Change is committed and 'AUTH MARKED FRAUD...' is shown (CADFM-C16-AC-03; CADFM-BR-125)
3. GIVEN Fraud action: R; Fraud service status: S; Database update: succeeds WHEN the Authorization Fraud Marking processes these inputs THEN Change is committed and 'AUTH FRAUD REMOVED...' is shown (CADFM-C16-AC-04; CADFM-BR-125)

### Requirement 3: CADFM-REQ-F-126 (error handling)

**Business need (CADFM-C16-N-03):** The system shall keep the fraud service's record and the saved authorization consistent and roll back all work whenever either step fails. It shows the fraud service's message when the service reports failure ('F'), no message when the service could not be called, and ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the status code when saving the authorization fails.

**As built today:** If the fraud service reports failure ('F'), then the system shall roll back all work and show the message the fraud service returned (for example ' SYSTEM ERROR DB2: CODE:...' or ' UPDT ERROR DB2: CODE:...').

#### Acceptance criteria

1. If the fraud service reports failure ('F'), then the system shall roll back all work and show the message the fraud service returned (for example ' SYSTEM ERROR DB2: CODE:...' or ' UPDT ERROR DB2: CODE:...'). (rules CADFM-BR-127, CADFM-BR-128, CADFM-BR-129)
2. GIVEN The selected authorization has fraud status blank, and adding its fraud row fails for a reason other than a duplicate, so the fraud service reports failure ('F') with ' SYSTEM ERROR DB2: CODE:' followed by the SQLCODE, ', STATE: ' and the SQLSTATE WHEN The user presses PF5 on the authorization detail screen THEN All work is rolled back, the stored authorization still has fraud status blank, and the fraud service's ' SYSTEM ERROR DB2: CODE:..., STATE: ...' message is shown (CADFM-C16-AC-06; CADFM-BR-127, CADFM-BR-128)
3. GIVEN The selected authorization has fraud status 'F', and updating its existing fraud row fails, so the fraud service reports failure ('F') with ' UPDT ERROR DB2: CODE:' followed by the SQLCODE, ', STATE: ' and the SQLSTATE WHEN The user presses PF5 on the authorization detail screen THEN All work is rolled back, the stored authorization still has fraud status 'F', and the fraud service's ' UPDT ERROR DB2: CODE:..., STATE: ...' message is shown (CADFM-C16-AC-07; CADFM-BR-127, CADFM-BR-129)

### Requirement 4: CADFM-REQ-F-127 (error handling)

**Business need (CADFM-C16-N-03):** The system shall keep the fraud service's record and the saved authorization consistent and roll back all work whenever either step fails. It shows the fraud service's message when the service reports failure ('F'), no message when the service could not be called, and ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the status code when saving the authorization fails.

**As built today:** If the call to the fraud service itself fails, then the system shall roll back all work without showing any error message.

#### Acceptance criteria

1. If the call to the fraud service itself fails, then the system shall roll back all work without showing any error message. (rules CADFM-BR-130)
2. GIVEN Fraud service call: fails (program unavailable) WHEN the Authorization Fraud Marking processes these inputs THEN Work is rolled back and the detail screen is redisplayed with no message (CADFM-C16-AC-05; CADFM-BR-130)

### Requirement 5: CADFM-REQ-F-128 (error handling)

**Business need (CADFM-C16-N-03):** The system shall keep the fraud service's record and the saved authorization consistent and roll back all work whenever either step fails. It shows the fraud service's message when the service reports failure ('F'), no message when the service could not be called, and ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the status code when saving the authorization fails.

**As built today:** If the fraud service succeeds but saving the updated authorization detail fails, then the system shall roll back all work, including the fraud service's update, set the error flag and show ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the database status code.

#### Acceptance criteria

1. If the fraud service succeeds but saving the updated authorization detail fails, then the system shall roll back all work, including the fraud service's update, set the error flag and show ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the database status code. (rules CADFM-BR-131, CADFM-BR-132)
2. GIVEN The selected authorization has fraud status blank, the fraud service reports success ('S'), but replacing the stored authorization detail fails with a database status code WHEN The user presses PF5 on the authorization detail screen THEN All work is rolled back, including the fraud service's update, the error flag is set, the stored authorization still has fraud status blank, and ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the database status code is shown (CADFM-C16-AC-08; CADFM-BR-131, CADFM-BR-132)
