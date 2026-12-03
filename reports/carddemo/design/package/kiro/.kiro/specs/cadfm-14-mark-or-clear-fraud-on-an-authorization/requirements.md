# Requirements: Mark or clear fraud on an authorization (CADFM-C14)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Card Authorization Decision and Fraud Management · runs as online · risk medium

## Introduction

Lets a fraud analyst on the authorization detail view switch a pending authorization's fraud mark: confirmed fraud is removed, and anything else is reported as fraud. The change is sent to fraud recording with the account and customer. The authorization is saved only when fraud recording confirms the change; otherwise nothing changes.

**User story:** As a fraud analyst, I want to toggle the fraud mark on a pending authorization, so that confirmed fraud is reported and wrongly reported fraud is removed.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C14-N-01**: The system shall let a fraud analyst switch the fraud mark of the authorization shown on the detail view with PF5. Fraud confirmed ('F') becomes removed ('R') with action 'R' (remove fraud), blank or removed ('R') becomes fraud confirmed ('F') with action 'F' (report fraud), and the refreshed authorization is then shown again. (restates CADFM-REQ-F-114, CADFM-REQ-F-115, CADFM-REQ-F-116)
- **CADFM-C14-N-02**: The system shall send every fraud mark change to fraud recording with the updated authorization, the account id, the customer id and the action. (restates CADFM-REQ-F-117)
- **CADFM-C14-N-03**: The system shall save the authorization's new fraud mark only when fraud recording confirms success ('S'). It then shows 'AUTH FRAUD REMOVED...' when the mark is now 'R' and 'AUTH MARKED FRAUD...' otherwise. (restates CADFM-REQ-F-118)
- **CADFM-C14-N-04**: The system shall undo the whole change when fraud recording does not confirm it. It shows fraud recording's message when one is returned, and no message when fraud recording could not be reached at all. (restates CADFM-REQ-F-119, CADFM-REQ-F-120)

## Requirements

### Requirement 1: CADFM-REQ-F-114 (business rule)

**Business need (CADFM-C14-N-01):** The system shall let a fraud analyst switch the fraud mark of the authorization shown on the detail view with PF5. Fraud confirmed ('F') becomes removed ('R') with action 'R' (remove fraud), blank or removed ('R') becomes fraud confirmed ('F') with action 'F' (report fraud), and the refreshed authorization is then shown again.

**As built today:** When the operator presses PF5 on the authorization detail screen after it has been displayed, the system shall re-read the selected authorization, toggle its fraud mark and then redisplay the detail screen.

#### Acceptance criteria

1. When the operator presses PF5 on the authorization detail screen after it has been displayed, the system shall re-read the selected authorization, toggle its fraud mark and then redisplay the detail screen. (rules CADFM-BR-116)
2. GIVEN key pressed: PF5; selected authorization: K0000001 WHEN the Authorization Detail View processes these inputs THEN Authorization K0000001 is re-read, its fraud mark toggled and the detail screen redisplayed. (CADFM-C14-AC-01; CADFM-BR-116) *Legacy interaction: PF5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: CADFM-REQ-F-115 (business rule)

**Business need (CADFM-C14-N-01):** The system shall let a fraud analyst switch the fraud mark of the authorization shown on the detail view with PF5. Fraud confirmed ('F') becomes removed ('R') with action 'R' (remove fraud), blank or removed ('R') becomes fraud confirmed ('F') with action 'F' (report fraud), and the refreshed authorization is then shown again.

**As built today:** When the authorization's fraud status is 'F' (fraud confirmed), the system shall set it to 'R' (removed) with action 'R' (remove fraud).

#### Acceptance criteria

1. When the authorization's fraud status is 'F' (fraud confirmed), the system shall set it to 'R' (removed) with action 'R' (remove fraud). (rules CADFM-BR-117)
2. GIVEN fraud status: F WHEN the Authorization Fraud Marking processes these inputs THEN The status becomes 'R' and action 'R' is sent. (CADFM-C14-AC-02; CADFM-BR-117)

### Requirement 3: CADFM-REQ-F-116 (business rule)

**Business need (CADFM-C14-N-01):** The system shall let a fraud analyst switch the fraud mark of the authorization shown on the detail view with PF5. Fraud confirmed ('F') becomes removed ('R') with action 'R' (remove fraud), blank or removed ('R') becomes fraud confirmed ('F') with action 'F' (report fraud), and the refreshed authorization is then shown again.

**As built today:** When the authorization's fraud status is blank or 'R', the system shall set it to 'F' with action 'F' (report fraud).

#### Acceptance criteria

1. When the authorization's fraud status is blank or 'R', the system shall set it to 'F' with action 'F' (report fraud). (rules CADFM-BR-117)
2. GIVEN fraud status: blank WHEN the Authorization Fraud Marking processes these inputs THEN The status becomes 'F' and action 'F' is sent. (CADFM-C14-AC-03; CADFM-BR-117)
3. GIVEN fraud status: R WHEN the Authorization Fraud Marking processes these inputs THEN The status becomes 'F' and action 'F' is sent. (CADFM-C14-AC-04; CADFM-BR-117)

### Requirement 4: CADFM-REQ-F-117 (side effect)

**Business need (CADFM-C14-N-02):** The system shall send every fraud mark change to fraud recording with the updated authorization, the account id, the customer id and the action.

**As built today:** The system shall pass the toggled authorization record, the account id, the customer id and the action to the fraud program 'COPAUS2C'.

#### Acceptance criteria

1. The system shall pass the toggled authorization record, the account id, the customer id and the action to the fraud program 'COPAUS2C'. (rules CADFM-BR-118)
2. GIVEN account: 00000012345; customer: 000000123; action: F WHEN the Fraud Service Submission processes these inputs THEN COPAUS2C receives the record with account 00000012345, customer 000000123 and action 'F'. (CADFM-C14-AC-05; CADFM-BR-118)

### Requirement 5: CADFM-REQ-F-118 (business rule)

**Business need (CADFM-C14-N-03):** The system shall save the authorization's new fraud mark only when fraud recording confirms success ('S'). It then shows 'AUTH FRAUD REMOVED...' when the mark is now 'R' and 'AUTH MARKED FRAUD...' otherwise.

**As built today:** When the fraud program call completes normally and returns update status 'S', the system shall save the updated authorization detail, commit, and show 'AUTH FRAUD REMOVED...' if the status is now 'R' or 'AUTH MARKED FRAUD...' otherwise.

#### Acceptance criteria

1. When the fraud program call completes normally and returns update status 'S', the system shall save the updated authorization detail, commit, and show 'AUTH FRAUD REMOVED...' if the status is now 'R' or 'AUTH MARKED FRAUD...' otherwise. (rules CADFM-BR-119)
2. GIVEN new fraud status: F; fraud program update status: S WHEN the Authorization Fraud Marking processes these inputs THEN The detail is saved and 'AUTH MARKED FRAUD...' is shown. (CADFM-C14-AC-06; CADFM-BR-119)
3. GIVEN new fraud status: R; fraud program update status: S WHEN the Authorization Fraud Marking processes these inputs THEN The detail is saved and 'AUTH FRAUD REMOVED...' is shown. (CADFM-C14-AC-07; CADFM-BR-119)

### Requirement 6: CADFM-REQ-F-119 (error handling)

**Business need (CADFM-C14-N-04):** The system shall undo the whole change when fraud recording does not confirm it. It shows fraud recording's message when one is returned, and no message when fraud recording could not be reached at all.

**As built today:** If the fraud program returns a status other than 'S', then the system shall roll back and show the fraud program's message.

#### Acceptance criteria

1. If the fraud program returns a status other than 'S', then the system shall roll back and show the fraud program's message. (rules CADFM-BR-120)
2. GIVEN The authorization shown has fraud status blank, and the fraud program call completes normally but returns a status other than 'S', with the message ' UPDT ERROR DB2: CODE:...' WHEN The operator presses PF5 THEN All changes are rolled back, the authorization's fraud status stays blank, and the message ' UPDT ERROR DB2: CODE:...' returned by the fraud program is shown (CADFM-C14-AC-09; CADFM-BR-120)

### Requirement 7: CADFM-REQ-F-120 (error handling)

**Business need (CADFM-C14-N-04):** The system shall undo the whole change when fraud recording does not confirm it. It shows fraud recording's message when one is returned, and no message when fraud recording could not be reached at all.

**As built today:** If the call to the fraud program itself fails, then the system shall roll back without a message.

#### Acceptance criteria

1. If the call to the fraud program itself fails, then the system shall roll back without a message. (rules CADFM-BR-120)
2. GIVEN fraud program call response: not NORMAL WHEN the Authorization Fraud Marking processes these inputs THEN Changes are rolled back and no message is shown. (CADFM-C14-AC-08; CADFM-BR-120)
