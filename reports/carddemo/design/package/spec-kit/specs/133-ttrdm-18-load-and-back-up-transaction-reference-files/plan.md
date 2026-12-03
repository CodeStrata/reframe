# Implementation plan: Load and back up transaction reference files (TTRDM-C18)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as scheduled job.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

No screens: it runs as scheduled job.

## Data model

None found in the source.

## Design notes

- TTRDM-BR-166: Before the load, clear the transaction type lookup completely, keyed by the 2-character type code, so that it ends up holding only the incoming records. A truncate-and-reload, or loading a new table and swapping it in, does this.
- TTRDM-BR-167: A bulk load of every transaction type record from the reference extract into the lookup store, run in one transaction or under an exclusive lock, so that readers never see a half-loaded table. The source stays readable by others.
- TTRDM-BR-168: A bulk load of every transaction category record from the reference extract into the keyed category lookup, under the same exclusive, all-or-nothing load as the transaction types.
- TTRDM-BR-169: A versioned backup of the transaction type reference data, kept as a new dated version in a retained backup series. Take it only when the backup location was set up successfully, and skip it otherwise.
- TTRDM-BR-170: A versioned backup of the transaction category reference data as a new version in its retained backup series. Take it only if every earlier set-up step succeeded.
- TTRDM-BR-171: A versioned backup of the disclosure group reference data as a new version in its retained backup series. Take it only if every earlier set-up step succeeded.

## Decision tables

None.
