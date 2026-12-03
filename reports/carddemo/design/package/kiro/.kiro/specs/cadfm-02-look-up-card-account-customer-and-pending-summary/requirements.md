# Requirements: Look up card, account, customer and pending summary (CADFM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Card Authorization Decision and Fraud Management · runs as online · risk high

## Introduction

Gathers the card, account, customer and pending-authorization totals an authorization decision depends on. A record that simply does not exist is logged as a warning and the decision carries on; any other failure to read is a critical error that stops processing, so a decision is never made on data that could not be read reliably.

**User story:** As a card issuer, I want the authorization process to read the card cross-reference, account, customer and pending authorization summary and stop on unexpected read failures, so that decisions are made only on reliably read data.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C02-N-01**: The system shall stop authorization processing and log critical error 'C001' 'FAILED TO READ XREF FILE' with the card number when the card lookup fails for any reason other than the card not existing. (restates CADFM-REQ-F-008)
- **CADFM-C02-N-02**: The system shall treat a card's account as found when it exists, and otherwise as not found with warning 'A002' 'ACCT NOT FOUND IN XREF' logged, so the decision can proceed. (restates CADFM-REQ-F-009)
- **CADFM-C02-N-03**: The system shall stop authorization processing and log critical error 'C002' 'FAILED TO READ ACCT FILE' when the account cannot be read for any reason other than not existing. (restates CADFM-REQ-F-010)
- **CADFM-C02-N-04**: The system shall treat a card's customer as found when it exists, and otherwise as not found with warning 'A003' 'CUST NOT FOUND IN XREF' logged, so the decision can proceed. (restates CADFM-REQ-F-011)
- **CADFM-C02-N-05**: The system shall stop authorization processing and log critical error 'C003' 'FAILED TO READ CUST FILE' when the customer cannot be read for any reason other than not existing. (restates CADFM-REQ-F-012)
- **CADFM-C02-N-06**: The system shall use the account's pending-authorization totals when they exist, treat the account as having none when they do not, and stop with critical error 'I002' 'IMS GET SUMMARY FAILED' when they cannot be read. (restates CADFM-REQ-F-013)

## Requirements

### Requirement 1: CADFM-REQ-F-008 (error handling)

**Business need (CADFM-C02-N-01):** The system shall stop authorization processing and log critical error 'C001' 'FAILED TO READ XREF FILE' with the card number when the card lookup fails for any reason other than the card not existing.

**As built today:** If the card cross-reference read fails for any reason other than not found, then the system shall log critical error 'C001' 'FAILED TO READ XREF FILE' with the card number and end processing.

#### Acceptance criteria

1. If the card cross-reference read fails for any reason other than not found, then the system shall log critical error 'C001' 'FAILED TO READ XREF FILE' with the card number and end processing. (rules CADFM-BR-008)
2. GIVEN Cross-reference read: I/O error WHEN the authorization processor processes these inputs THEN Error 'C001' 'FAILED TO READ XREF FILE' is logged and the run ends (CADFM-C02-AC-01; CADFM-BR-008)

### Requirement 2: CADFM-REQ-F-009 (error handling)

**Business need (CADFM-C02-N-02):** The system shall treat a card's account as found when it exists, and otherwise as not found with warning 'A002' 'ACCT NOT FOUND IN XREF' logged, so the decision can proceed.

**As built today:** When a found card's account is read from the account master, the system shall mark the account found on success, and mark it not found and log warning 'A002' 'ACCT NOT FOUND IN XREF' when it is not found.

#### Acceptance criteria

1. When a found card's account is read from the account master, the system shall mark the account found on success, and mark it not found and log warning 'A002' 'ACCT NOT FOUND IN XREF' when it is not found. (rules CADFM-BR-009)
2. GIVEN account read result: not found WHEN the authorization processor processes these inputs THEN Warning 'A002' logged; processing continues with account not found (CADFM-C02-AC-02; CADFM-BR-009)

### Requirement 3: CADFM-REQ-F-010 (error handling)

**Business need (CADFM-C02-N-03):** The system shall stop authorization processing and log critical error 'C002' 'FAILED TO READ ACCT FILE' when the account cannot be read for any reason other than not existing.

**As built today:** If reading the account master fails for any reason other than not found, then the system shall log critical error 'C002' 'FAILED TO READ ACCT FILE' and end the task.

#### Acceptance criteria

1. If reading the account master fails for any reason other than not found, then the system shall log critical error 'C002' 'FAILED TO READ ACCT FILE' and end the task. (rules CADFM-BR-009)
2. GIVEN account read result: I/O error WHEN the authorization processor processes these inputs THEN Critical 'C002' logged and the task ends (CADFM-C02-AC-03; CADFM-BR-009)

### Requirement 4: CADFM-REQ-F-011 (error handling)

**Business need (CADFM-C02-N-04):** The system shall treat a card's customer as found when it exists, and otherwise as not found with warning 'A003' 'CUST NOT FOUND IN XREF' logged, so the decision can proceed.

**As built today:** When a found card's customer is read from the customer master, the system shall mark the customer found on success, and mark it not found and log warning 'A003' 'CUST NOT FOUND IN XREF' when it is not found.

#### Acceptance criteria

1. When a found card's customer is read from the customer master, the system shall mark the customer found on success, and mark it not found and log warning 'A003' 'CUST NOT FOUND IN XREF' when it is not found. (rules CADFM-BR-010)
2. GIVEN customer read result: not found WHEN the authorization processor processes these inputs THEN Warning 'A003' logged; processing continues (CADFM-C02-AC-04; CADFM-BR-010)

### Requirement 5: CADFM-REQ-F-012 (error handling)

**Business need (CADFM-C02-N-05):** The system shall stop authorization processing and log critical error 'C003' 'FAILED TO READ CUST FILE' when the customer cannot be read for any reason other than not existing.

**As built today:** If reading the customer master fails for any reason other than not found, then the system shall log critical error 'C003' 'FAILED TO READ CUST FILE' and end the task.

#### Acceptance criteria

1. If reading the customer master fails for any reason other than not found, then the system shall log critical error 'C003' 'FAILED TO READ CUST FILE' and end the task. (rules CADFM-BR-010)
2. GIVEN customer read result: I/O error WHEN the authorization processor processes these inputs THEN Critical 'C003' logged and the task ends (CADFM-C02-AC-05; CADFM-BR-010)

### Requirement 6: CADFM-REQ-F-013 (error handling)

**Business need (CADFM-C02-N-06):** The system shall use the account's pending-authorization totals when they exist, treat the account as having none when they do not, and stop with critical error 'I002' 'IMS GET SUMMARY FAILED' when they cannot be read.

**As built today:** When a found card's pending authorization summary is read by account ID, the system shall mark it found on an OK status (blank or 'FW'), mark it not found on 'GE', and otherwise log critical error 'I002' 'IMS GET SUMMARY FAILED' and end the task.

#### Acceptance criteria

1. When a found card's pending authorization summary is read by account ID, the system shall mark it found on an OK status (blank or 'FW'), mark it not found on 'GE', and otherwise log critical error 'I002' 'IMS GET SUMMARY FAILED' and end the task. (rules CADFM-BR-011)
2. GIVEN summary read status: 'GE' WHEN the authorization processor processes these inputs THEN Summary marked not found; decision uses account master limits (CADFM-C02-AC-06; CADFM-BR-011)
3. GIVEN summary read status: 'BA' WHEN the authorization processor processes these inputs THEN Critical 'I002' logged and the task ends (CADFM-C02-AC-07; CADFM-BR-011)
