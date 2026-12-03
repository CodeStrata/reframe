# Feature specification: Validate customer date of birth

**Feature:** ABTP-C05 · Account Balance and Transaction Processing · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ABTP-C05)

As a customer service representative, I want a date of birth that is today or in the future rejected when maintaining a customer profile, so that only valid birth dates are recorded.

When a customer service representative maintains a customer profile on the account update screen, the system refuses a date of birth of today or later. This keeps impossible birth dates out of customer records, and the check must never let a future or same-day birth date through.

**Acceptance scenarios:**

1. **Given** Today: 2026-12-02; Date of birth: 1980-05-14, **when** the Date of Birth Validation processes these inputs, **then** Date of birth accepted (ABTP-C05-AC-01)
2. **Given** Today: 2026-12-02; Date of birth: 2026-12-01, **when** the Date of Birth Validation processes these inputs, **then** Date of birth accepted (ABTP-C05-AC-02)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C05-N-01**: The system shall refuse a customer date of birth that is not earlier than today, flagging the date and telling the operator it cannot be in the future. (restates ABTP-REQ-F-050)

## Requirements

### Functional requirements

- **ABTP-REQ-F-050** (business rule): The system shall refuse a customer date of birth that is not earlier than today, flagging the date and telling the operator it cannot be in the future. *As built today:* If the entered date of birth is not earlier than today, then the system shall flag the day, month and year as in error and report that the date cannot be in the future. Rules: ABTP-BR-059, ABTP-BR-060.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-059 | Reject future date of birth | business rule | IF the date of birth is today or later, THEN THE Date of Birth Validation SHALL flag the input as in error | medium | app/cpy/CSUTLDPY.cpy:341,343,345-348,350,354-356,367-368, app/cbl/COACTUPC.cbl:1533-1543 |
| ABTP-BR-060 | Reject future date of birth | business rule | IF the entered date of birth is not earlier than today, THEN THE Date of Birth Validation SHALL raise an input error flagging day, month and year and report that the date cannot be in the future | medium | app/cpy/CSUTLDPY.cpy:341,343,345-348,350,354-368, app/cbl/COACTUPC.cbl:1533-1543 |

### Key entities

- CSMSG02Y (file record)
- CVACT01Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSLKPCDY (working storage)
- CSMSG01Y (working storage)
- CSSETATY (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CSUTLDPY (working storage)
- CSUTLDWY (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- SME-061: Where is the complete official list of valid state and ZIP-code-prefix pairs? The old system's check is described as rough and gives only examples. Should the new system keep this check, or use a stricter ZIP-code check instead? (Data governance) On ABTP-BR-059.
- SME-062: Are customer phone numbers optional? Should a phone number count as 'not supplied' only when all three parts (area code, prefix and line number) are blank? Today, a number with a blank area code and prefix but a filled-in line number is accepted as empty. (Customer data owner) On ABTP-BR-059.
- SME-063: Where is the complete official list of valid North American area codes (about 400 codes, from 201 to 989) that phone numbers must be checked against? (Data governance) On ABTP-BR-059.
- SME-064: When the date-checking service reports that an entered date is wrong, should the date count as invalid? Today the old system flags an input error but still marks the date valid, and this decides whether the 'date of birth is not in the future' check runs. (Product owner) On ABTP-BR-060.
- SME-065: Should the system accept dates outside 1900–2099? Today only years starting with 19 or 20 are accepted. (Product owner) On ABTP-BR-060.
- SME-066: When a month is entered, should the system first check that it is a number and only then check that it is between 1 and 12? Today the range check runs first. (Product owner) On ABTP-BR-060.
- SME-069: Should the second and third parts of a social security number be checked only when the first part passes its check, or always? (Business analyst) On ABTP-BR-059.

### Decision table gaps

None.
