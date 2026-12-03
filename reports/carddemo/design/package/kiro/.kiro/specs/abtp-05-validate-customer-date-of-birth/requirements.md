# Requirements: Validate customer date of birth (ABTP-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk medium

## Introduction

When a customer service representative maintains a customer profile on the account update screen, the system refuses a date of birth of today or later. This keeps impossible birth dates out of customer records, and the check must never let a future or same-day birth date through.

**User story:** As a customer service representative, I want a date of birth that is today or in the future rejected when maintaining a customer profile, so that only valid birth dates are recorded.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C05-N-01**: The system shall refuse a customer date of birth that is not earlier than today, flagging the date and telling the operator it cannot be in the future. (restates ABTP-REQ-F-050)

## Requirements

### Requirement 1: ABTP-REQ-F-050 (business rule)

**Business need (ABTP-C05-N-01):** The system shall refuse a customer date of birth that is not earlier than today, flagging the date and telling the operator it cannot be in the future.

**As built today:** If the entered date of birth is not earlier than today, then the system shall flag the day, month and year as in error and report that the date cannot be in the future.

#### Acceptance criteria

1. If the entered date of birth is not earlier than today, then the system shall flag the day, month and year as in error and report that the date cannot be in the future. (rules ABTP-BR-059, ABTP-BR-060)
2. GIVEN Today: 2026-12-02; Date of birth: 1980-05-14 WHEN the Date of Birth Validation processes these inputs THEN Date of birth accepted (ABTP-C05-AC-01; ABTP-BR-059)
3. GIVEN Today: 2026-12-02; Date of birth: 2026-12-01 WHEN the Date of Birth Validation processes these inputs THEN Date of birth accepted (ABTP-C05-AC-02; ABTP-BR-060)
