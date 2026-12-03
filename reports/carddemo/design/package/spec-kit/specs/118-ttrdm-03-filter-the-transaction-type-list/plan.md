# Implementation plan: Filter the transaction type list (TTRDM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Transaction types (S-TRANTYPE-LIST)

Browse, filter and maintain the transaction type reference table in one place: filter by code or description, page through the table, edit a description in its row or delete a type after a confirmation, and start adding a new type.

Prototype: `ui-reference/index.html#/S-TRANTYPE-LIST`. Replaces the legacy screens CTRTLIA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Type code | text | Optional 2-digit type code; blank or 00 lists all types | If supplied, must be a 2-digit number: 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER' (shown under the field, field marked in error and focus moved to it; row actions disabled until fixed). |  | TTRDM-REQ-F-023, TTRDM-REQ-F-024, TTRDM-REQ-F-025, TTRDM-REQ-F-031 |
| Description contains | search | Text found anywhere in the description, surrounding spaces trimmed, matched as typed; blank means no description filter |  |  | TTRDM-REQ-F-026, TTRDM-REQ-F-027, TTRDM-REQ-F-032 |
| Apply filters | button | Re-reads the table from the first page with the new filters; a row edit or delete in progress is cancelled, never saved | On a filter error the message says what to fix; the current page is re-read only when neither filter was rejected. |  | TTRDM-REQ-F-028 |
| No matching transaction types | message | Error under the filters, linked to the filter fields, with no other information message | When the filters match nothing: 'No Records found for these filter conditions' (filter fields marked, focus on the first) - change or clear the filters; when nothing matches on the first page: 'No records found for this search condition.'; when the count cannot be read: 'Error reading TRANSACTION_TYPE table' with the database code. |  | TTRDM-REQ-F-029, TTRDM-REQ-F-030 |


## Data model

#### TRANSACTION_TYPE

Table of COTRTLIC. Source: `app/app-transaction-type-db2/ddl/TRNTYPE.ddl`.

Table `TRANSACTION_TYPE`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TR_TYPE | primary | CHAR(2) NOT NULL | text, 2 characters |  |  |  |
| TR_DESCRIPTION |  | VARCHAR(50) NOT NULL | text, 50 characters |  |  |  |

Host variables: copybook DCLTRTYP, declared as the table is.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.

- COCOM01Y (working storage of COTRTLIC): see data-contracts.md.
- COTTL01Y (working storage of COTRTLIC): see data-contracts.md.
- CSDAT01Y (working storage of COTRTLIC): see data-contracts.md.
- CSDB2RPY (working storage of COTRTLIC): see data-contracts.md.
- CSDB2RWY (working storage of COTRTLIC): see data-contracts.md.
- CSMSG01Y (working storage of COTRTLIC): see data-contracts.md.
- CSSTRPFY (working storage of COTRTLIC): see data-contracts.md.
- CSUSR01Y (working storage of COTRTLIC): see data-contracts.md.
- CVACT02Y (working storage of COTRTLIC): see data-contracts.md.
- CVCRD01Y (working storage of COTRTLIC): see data-contracts.md.

## Design notes

None.

## Decision tables

#### Type code and description filter handling

| Type Code filter | Description filter | Valid filters match a type | Filter applied or input rejected | Rule |
|---|---|---|---|---|
| blank, low values or '00' | - | - | No type code filter | TTRDM-BR-027 |
| not a 2-digit number | - | - | Reject 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER'; field red; row selections protected | TTRDM-BR-028 |
| 2-digit number other than '00' | - | - | List only the type with that code | TTRDM-BR-029 |
| - | entered | - | List types whose description contains the trimmed text ('%text%') | TTRDM-BR-030 |
| - | blank | - | No description filter | TTRDM-BR-032 |
| valid number, or not supplied | non-blank, or blank | no | Error 'No Records found for these filter conditions'; valid filter fields red; row selections protected | TTRDM-BR-035 |

