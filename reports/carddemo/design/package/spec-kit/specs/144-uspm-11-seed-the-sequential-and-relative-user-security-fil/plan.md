# Implementation plan: Seed the sequential and relative user security files (USPM-C11)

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

- USPM-BR-083: A seed step that empties the relative-record user store and loads every seed user into it, run regardless of earlier steps' outcome; if the modern design needs no separate store, it becomes a no-op on the single user store.
- USPM-BR-084: A seed step that empties the entry-sequenced user store and loads every seed user into it in seed order, run regardless of earlier steps' outcome; if the modern design needs no separate store, it becomes a no-op on the single user store.

## Decision tables

None.
