# Requirements: Record each authorization as pending (CADFM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Card Authorization Decision and Fraud Management · runs as online · risk medium

## Introduction

Records every authorization decision for a known card as a pending authorization, marked 'P' (awaiting a posted transaction) when approved or 'D' when declined, with no fraud mark yet. It serves card operations analysts who later match and review these, and must never lose a decision silently: a failure to record it stops processing.

**User story:** As a card operations analyst, I want every authorization decision recorded as a pending authorization, so that it can later be matched to posted transactions and reviewed.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C10-N-01**: The system shall record each approved authorization as pending a match with a posted transaction (match status 'P') and each declined one with match status 'D'. (restates CADFM-REQ-F-070, CADFM-REQ-F-071)
- **CADFM-C10-N-02**: The system shall record every new authorization as not reported for fraud, with no fraud report date. (restates CADFM-REQ-F-072)
- **CADFM-C10-N-03**: The system shall present each account's pending authorizations newest first. (restates CADFM-REQ-N-002)
- **CADFM-C10-N-04**: The system shall log critical error 'I004' 'IMS INSERT DETL FAILED' with the card number and stop processing when an authorization cannot be recorded. (restates CADFM-REQ-F-073)

## Requirements

### Requirement 1: CADFM-REQ-F-070 (business rule)

**Business need (CADFM-C10-N-01):** The system shall record each approved authorization as pending a match with a posted transaction (match status 'P') and each declined one with match status 'D'.

**As built today:** When the authorization was approved, the system shall store the detail with match status 'P' (pending match with a posted transaction).

#### Acceptance criteria

1. When the authorization was approved, the system shall store the detail with match status 'P' (pending match with a posted transaction). (rules CADFM-BR-068)
2. GIVEN decision: approved WHEN the authorization processor processes these inputs THEN Detail stored with match status 'P' (CADFM-C10-AC-01; CADFM-BR-068)

### Requirement 2: CADFM-REQ-F-071 (business rule)

**Business need (CADFM-C10-N-01):** The system shall record each approved authorization as pending a match with a posted transaction (match status 'P') and each declined one with match status 'D'.

**As built today:** When the authorization was declined, the system shall store the detail with match status 'D'.

#### Acceptance criteria

1. When the authorization was declined, the system shall store the detail with match status 'D'. (rules CADFM-BR-068)
2. GIVEN decision: declined WHEN the authorization processor processes these inputs THEN Detail stored with match status 'D' (CADFM-C10-AC-02; CADFM-BR-068)

### Requirement 3: CADFM-REQ-F-072 (business rule)

**Business need (CADFM-C10-N-02):** The system shall record every new authorization as not reported for fraud, with no fraud report date.

**As built today:** The system shall store every new authorization detail with the fraud flag and fraud report date blank.

#### Acceptance criteria

1. The system shall store every new authorization detail with the fraud flag and fraud report date blank. (rules CADFM-BR-069)
2. GIVEN decision: approved WHEN the authorization processor processes these inputs THEN Detail stored with fraud flag ' ' and fraud report date blank (CADFM-C10-AC-03; CADFM-BR-069)

### Requirement 4: CADFM-REQ-N-002 (design note)

**Business need (CADFM-C10-N-03):** The system shall present each account's pending authorizations newest first.

**As built today:** The system shall key each detail by an inverted date (99999 minus the current YYDDD date) and an inverted time (999999999 minus the current HHMMSS time times 1000 plus milliseconds), so the newest authorizations sort first.

#### Acceptance criteria

1. The system shall key each detail by an inverted date (99999 minus the current YYDDD date) and an inverted time (999999999 minus the current HHMMSS time times 1000 plus milliseconds), so the newest authorizations sort first. (rules CADFM-BR-070)
2. GIVEN current date YYDDD: 26335; current time: 14:30:15.250 WHEN the authorization processor processes these inputs THEN Date key 73664, time key 856984749 (CADFM-C10-AC-04; CADFM-BR-070)

### Requirement 5: CADFM-REQ-F-073 (error handling)

**Business need (CADFM-C10-N-04):** The system shall log critical error 'I004' 'IMS INSERT DETL FAILED' with the card number and stop processing when an authorization cannot be recorded.

**As built today:** If storing the detail fails, then the system shall log critical error 'I004' with message 'IMS INSERT DETL FAILED' and the card number, then end the task.

#### Acceptance criteria

1. If storing the detail fails, then the system shall log critical error 'I004' with message 'IMS INSERT DETL FAILED' and the card number, then end the task. (rules CADFM-BR-071)
2. GIVEN detail insert status: not OK WHEN the authorization processor processes these inputs THEN Error 'I004' 'IMS INSERT DETL FAILED' logged and the task ends (CADFM-C10-AC-05; CADFM-BR-071)
