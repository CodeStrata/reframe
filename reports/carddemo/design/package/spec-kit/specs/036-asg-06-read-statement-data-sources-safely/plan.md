# Implementation plan: Read statement data sources safely (ASG-C06)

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

- ASG-BR-032: Give the statement job read-only credentials or a read-only data-access interface for transactions, cards, customers and accounts, for example a read-only database role or replica. Writing must be impossible, not just avoided.
- ASG-BR-033: Each data-access call must report success, not found, end of data or failure in a form the job can act on, such as a result type or exceptions. The two-character status codes are not needed, but the error messages in capability #5 still have to show a return code.
- ASG-BR-034: Provide a keyed lookup of a customer by customer ID. The legacy truncation of the key to a caller-supplied length goes away when the lookup takes a typed customer ID.
- ASG-BR-035: Provide a keyed lookup of an account by account ID. The legacy truncation of the key to a caller-supplied length goes away when the lookup takes a typed account ID.
- ASG-BR-036: Provide ordered, forward-only reads: transactions sorted by card number and then transaction ID, and cards sorted by card number, for example as an ordered query or stream.
- ASG-BR-037: Customers and accounts need only a lookup by ID, so no scan or iteration operations need to be offered for them.

## Decision tables

#### Statement file routine behaviour by file and operation

| File | Operation | What the file routine does | Rule |
|---|---|---|---|
| TRNXFILE or XREFFILE | Open ('O'), next-record read ('R') or close ('C') | Perform it, returning records in key order and the file status as the result code | ASG-BR-036 |
| TRNXFILE or XREFFILE | Read by key ('K'), write ('W') or rewrite ('Z') | Do nothing and return the file's last status | ASG-BR-038 |
| CUSTFILE or ACCTFILE | Open ('O'), read by key ('K') or close ('C') | Perform it and return the file status as the result code | ASG-BR-037 |
| CUSTFILE or ACCTFILE | Next-record read ('R'), write ('W') or rewrite ('Z') | Do nothing and return the file's last status | ASG-BR-038 |
| Not one of the four files | Any | Return without changing the result code | ASG-BR-038 |

