# Feature specification: Enter and navigate the bill payment screen

**Feature:** ABTP-C25 · Account Balance and Transaction Processing · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ABTP-C25)

As a card holder using the online system, I want to open the bill payment screen, start from an account already chosen and move back or clear the screen, so that I can pay a bill without re-entering what I have already selected.

Lets a signed-in card holder open the bill payment screen. They can start with an empty screen or with an account they already picked elsewhere, which the screen fills in and looks up straight away. They can then go back, clear the screen or carry on. It must never be reachable without a valid session, and an unsupported key must not do anything.

**Acceptance scenarios:**

1. **Given** Arrived from: Main menu option 10 'Bill Payment', **when** the Bill Payment function processes these inputs, **then** An empty bill payment screen is shown with the cursor on Account ID (ABTP-C25-AC-01)
2. **Given** Key: PF3; Calling program: COMEN01C, **when** the Bill Payment function processes these inputs, **then** Control returns to the main menu (ABTP-C25-AC-02)
3. **Given** Key: PF3; Calling program: (none), **when** the Bill Payment function processes these inputs, **then** Control goes to COMEN01C (ABTP-C25-AC-03)
4. **Given** Session data: none, **when** the Bill Payment function processes these inputs, **then** The user is sent to sign-on COSGN00C (ABTP-C25-AC-04)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C25-N-01**: The system shall open bill payment ready for an account ID to be entered or, when an account was already chosen on the previous screen, shall fill in that account, show its balance and ask for confirmation without the user re-entering it. (restates ABTP-REQ-F-209, ABTP-REQ-F-210)
- **ABTP-C25-N-02**: The system shall let the user go back from bill payment to the screen they came from (or to the main menu when there is none) and clear the bill payment screen, and shall answer any other unsupported key with 'Invalid key pressed. Please see below...'. (restates ABTP-REQ-F-211, ABTP-REQ-F-212, ABTP-REQ-F-213)
- **ABTP-C25-N-03**: The system shall allow bill payment only within a signed-in session and send anyone without one to the sign-on screen. (restates ABTP-REQ-N-002)

## Requirements

### Functional requirements

- **ABTP-REQ-F-209** (formatting): The system shall open bill payment ready for an account ID to be entered or, when an account was already chosen on the previous screen, shall fill in that account, show its balance and ask for confirmation without the user re-entering it. *As built today:* When the bill payment function is first entered from another screen, the system shall clear the screen, place the cursor on the account ID and display the bill payment screen. Rules: ABTP-BR-241.
- **ABTP-REQ-F-210** (legacy interaction): The system shall open bill payment ready for an account ID to be entered or, when an account was already chosen on the previous screen, shall fill in that account, show its balance and ask for confirmation without the user re-entering it. *As built today:* When the bill payment function is first entered with an account ID already chosen by the caller, the system shall fill in that account ID and process it as if Enter were pressed, showing its balance and asking for confirmation. Rules: ABTP-BR-242.
- **ABTP-REQ-F-211** (design note): The system shall let the user go back from bill payment to the screen they came from (or to the main menu when there is none) and clear the bill payment screen, and shall answer any other unsupported key with 'Invalid key pressed. Please see below...'. *As built today:* When the user presses PF3 on the bill payment screen, the system shall return to the program that called it, or to the main menu when no caller is recorded. Rules: ABTP-BR-243.
- **ABTP-REQ-F-212** (legacy interaction): The system shall let the user go back from bill payment to the screen they came from (or to the main menu when there is none) and clear the bill payment screen, and shall answer any other unsupported key with 'Invalid key pressed. Please see below...'. *As built today:* When the user presses PF4 on the bill payment screen, the system shall clear the screen. Rules: ABTP-BR-244.
- **ABTP-REQ-F-213** (legacy interaction): The system shall let the user go back from bill payment to the screen they came from (or to the main menu when there is none) and clear the bill payment screen, and shall answer any other unsupported key with 'Invalid key pressed. Please see below...'. *As built today:* If any key other than Enter, PF3 or PF4 is pressed on the bill payment screen, then the system shall show 'Invalid key pressed. Please see below...'. Rules: ABTP-BR-244.
- **ABTP-REQ-N-002** (business rule): The system shall allow bill payment only within a signed-in session and send anyone without one to the sign-on screen. *As built today:* If the bill payment function is started without session data, then the system shall send the user to the sign-on screen. Rules: ABTP-BR-245.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-241 | Show bill payment screen on first entry | formatting | WHEN the bill payment function is first entered from another screen, THE Bill Payment function SHALL clear the screen, place the cursor on the account ID and display the bill payment screen. | medium | app/cbl/COBIL00C.cbl:111-122, app/cbl/COBIL00C.cbl:154-244 |
| ABTP-BR-242 | Show bill payment screen on first entry | legacy interaction | WHEN the bill payment function is first entered with an account ID already chosen by the caller (CDEMO-CB00-TRN-SELECTED), THE Bill Payment function SHALL fill in that account ID and process it as if Enter were pressed, showing its balance and asking for confirmation. | medium | app/cbl/COBIL00C.cbl:111-122, app/cbl/COBIL00C.cbl:154-244 |
| ABTP-BR-243 | Bill pay screen navigation and session entry rules | design note | WHEN the user presses PF3 on the bill payment screen, THE Bill Payment function SHALL return to the program that called it, or to the main menu (COMEN01C) when no caller is recorded. | medium | app/cbl/COBIL00C.cbl:107-149, app/cbl/COBIL00C.cbl:273-284, app/cpy/CSMSG01Y.cpy:20-21 |
| ABTP-BR-244 | Bill pay screen navigation and session entry rules | legacy interaction | WHEN the user presses PF4, THE Bill Payment function SHALL clear the screen; WHEN any key other than Enter, PF3 or PF4 is pressed, it SHALL show 'Invalid key pressed. Please see below...'. | medium | app/cbl/COBIL00C.cbl:107-149, app/cbl/COBIL00C.cbl:273-284, app/cpy/CSMSG01Y.cpy:20-21 |
| ABTP-BR-245 | Bill pay screen navigation and session entry rules | business rule | WHEN the bill payment function is started without session data, THE Bill Payment function SHALL send the user to the sign-on screen (COSGN00C). | medium | app/cbl/COBIL00C.cbl:107-149, app/cbl/COBIL00C.cbl:273-284, app/cpy/CSMSG01Y.cpy:20-21 |

### Key entities

- CVACT01Y (file record)
- CVACT03Y (file record)
- CVTRA05Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-082: For a bill payment, must the payment record and the reduction of the account balance succeed or fail together? Today the balance can be reduced even if the payment record was not written, and the payment record stays if the balance update fails. (Finance / accounting SME) On ABTP-BR-242.
- SME-083: Must the new system guarantee that two bill payments made at the same time never get the same transaction ID? Today the ID is the last ID plus one. (Architecture team) On ABTP-BR-242.
- SME-084: What type and length must a generated bill payment transaction ID have? (Data architecture team) On ABTP-BR-242.
- SME-085: If the bill payment record is written but saving the account balance then fails, what message should the operator see? (Business analyst) On ABTP-BR-242.
- SME-086: What should the bill payment screen do when it is opened without any data from the screen that called it? What should it do when the operator returns to it in a way the current rules do not cover? (Business analyst) On ABTP-BR-242.
- SME-087: Which data store holds bill payment transactions? (Data architecture team) On ABTP-BR-242.

### Decision table gaps

None.
