# Design: Read statement data sources safely (ASG-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

The statement run reads transactions, cards, customers and accounts through read-only access that offers only the operations each source needs, and every access reports its outcome. This is for the statement operations team. It must never let producing statements change any account, customer, card or transaction data.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ASG-BR-032 | Statement data sources are read-only, and each file type allows only certain operations | design note | THE statement file routine SHALL open the transaction, card cross-reference, customer and account files for reading only, never for update. | medium | app/cbl/CBSTM03B.CBL:31-53, app/cbl/CBSTM03B.CBL:100-229, app/jcl/CREASTMT.JCL:52-53 |
| ASG-BR-033 | Every file operation returns the two-character file status as its result code | design note | WHEN the statement program opens, reads or closes one of TRNXFILE, XREFFILE, CUSTFILE or ACCTFILE, THE statement file routine SHALL return that file's two-character file status as the result code. | medium | app/cbl/CBSTM03B.CBL:133-155, app/cbl/CBSTM03B.CBL:151-152, app/cbl/CBSTM03A.CBL:734-760 |
| ASG-BR-034 | Customer and account lookups use the caller-supplied key, truncated to the caller-supplied length | design note | WHEN the statement program asks for a customer by key (operation 'K' on CUSTFILE), THE statement file routine SHALL use the first characters of the supplied key, as many as the supplied key length, as the customer ID, return the matching customer record and return the file status as the result code. | medium | app/cbl/CBSTM03B.CBL:181-229, app/cbl/CBSTM03A.CBL:369-414 |
| ASG-BR-035 | Customer and account lookups use the caller-supplied key, truncated to the caller-supplied length | design note | WHEN the statement program asks for an account by key (operation 'K' on ACCTFILE), THE statement file routine SHALL use the first characters of the supplied key, as many as the supplied key length, as the account ID, return the matching account record and return the file status as the result code. | medium | app/cbl/CBSTM03B.CBL:181-229, app/cbl/CBSTM03A.CBL:369-414 |
| ASG-BR-036 | Statement data sources are read-only, and each file type allows only certain operations | design note | WHEN the file is TRNXFILE or XREFFILE, THE statement file routine SHALL support open ('O'), next-record read ('R') and close ('C'), returning records in key order: card number then transaction ID for transactions, card number for the cross-reference. | medium | app/cbl/CBSTM03B.CBL:31-53, app/cbl/CBSTM03B.CBL:100-229, app/jcl/CREASTMT.JCL:52-53 |
| ASG-BR-037 | Statement data sources are read-only, and each file type allows only certain operations | design note | WHEN the file is CUSTFILE or ACCTFILE, THE statement file routine SHALL support open ('O'), read by key ('K') and close ('C'). | medium | app/cbl/CBSTM03B.CBL:31-53, app/cbl/CBSTM03B.CBL:100-229, app/jcl/CREASTMT.JCL:52-53 |
| ASG-BR-038 | Statement data sources are read-only, and each file type allows only certain operations | historical artifact | WHEN the operation is not supported for the file (write 'W', rewrite 'Z', or a read type the file does not support), THE statement file routine SHALL do nothing and return the file's last status as the result code; WHEN the file name is not one of the four, it SHALL return without changing the result code. | medium | app/cbl/CBSTM03B.CBL:31-53, app/cbl/CBSTM03B.CBL:100-229, app/jcl/CREASTMT.JCL:52-53 |

### Worked examples

- ASG-BR-032: file = 'ACCTFILE'; operation = 'O' → The account file is opened for input and the result code is '00'.
- ASG-BR-033: file = 'XREFFILE'; operation = 'O' → The file opens and the result code is '00'.
- ASG-BR-036: file = 'TRNXFILE'; operation = 'R' → The next transaction in card number and transaction ID order is returned in the 1000-byte data area.
- ASG-BR-037: file = 'CUSTFILE'; operation = 'K' → The customer record for the supplied key is returned.

## Decision tables

#### Statement file routine behaviour by file and operation

| File | Operation | What the file routine does | Rule |
|---|---|---|---|
| TRNXFILE or XREFFILE | Open ('O'), next-record read ('R') or close ('C') | Perform it, returning records in key order and the file status as the result code | ASG-BR-036 |
| TRNXFILE or XREFFILE | Read by key ('K'), write ('W') or rewrite ('Z') | Do nothing and return the file's last status | ASG-BR-038 |
| CUSTFILE or ACCTFILE | Open ('O'), read by key ('K') or close ('C') | Perform it and return the file status as the result code | ASG-BR-037 |
| CUSTFILE or ACCTFILE | Next-record read ('R'), write ('W') or rewrite ('Z') | Do nothing and return the file's last status | ASG-BR-038 |
| Not one of the four files | Any | Return without changing the result code | ASG-BR-038 |


## Design notes

- ASG-BR-032: Give the statement job read-only credentials or a read-only data-access interface for transactions, cards, customers and accounts, for example a read-only database role or replica. Writing must be impossible, not just avoided.
- ASG-BR-033: Each data-access call must report success, not found, end of data or failure in a form the job can act on, such as a result type or exceptions. The two-character status codes are not needed, but the error messages in capability #5 still have to show a return code.
- ASG-BR-034: Provide a keyed lookup of a customer by customer ID. The legacy truncation of the key to a caller-supplied length goes away when the lookup takes a typed customer ID.
- ASG-BR-035: Provide a keyed lookup of an account by account ID. The legacy truncation of the key to a caller-supplied length goes away when the lookup takes a typed account ID.
- ASG-BR-036: Provide ordered, forward-only reads: transactions sorted by card number and then transaction ID, and cards sorted by card number, for example as an ordered query or stream.
- ASG-BR-037: Customers and accounts need only a lookup by ID, so no scan or iteration operations need to be offered for them.

## Open questions

- SME-037: If the customer or account for a card cannot be found while statements are being produced, should the whole statement run stop, or should only that card be skipped? (Card statements business owner) On ASG-BR-035.
- SME-038: The customer and account lookup routine never checks the key length it is given. Does its caller always pass 9 for customer lookups and 11 for account lookups? (Application developer) On ASG-BR-035.
- DEF-189: Is this intended? Write ('W') and rewrite ('Z') are declared as operations but not implemented; an unsupported operation or file name is silently ignored and reported with the previous status (or no status), so a caller would see apparent success. The only caller never uses them. (Subject-matter expert) On ASG-BR-038.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (10 in all).