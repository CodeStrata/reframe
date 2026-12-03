# Read statement data sources safely (ASG-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Statement Generation · runs as scheduled job · risk high

## Introduction

The statement run reads transactions, cards, customers and accounts through read-only access that offers only the operations each source needs, and every access reports its outcome. This is for the statement operations team. It must never let producing statements change any account, customer, card or transaction data.

**User story:** As a statement operations team, I want the statement run to read the transaction, cross-reference, customer and account files without ever changing them, so that producing statements cannot alter account or customer data.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ASG-C06-N-01**: The system shall give the statement run read-only access to transaction, card, customer and account data, so that producing statements can never change them. (restates ASG-REQ-N-001)
- **ASG-C06-N-02**: The system shall report the outcome of every access the statement run makes to its data, so that failures can be detected. (restates ASG-REQ-F-031)
- **ASG-C06-N-03**: The system shall let the statement run look up a customer by customer ID and an account by account ID. (restates ASG-REQ-F-032, ASG-REQ-F-033, ASG-REQ-F-035)
- **ASG-C06-N-04**: The system shall give the statement run transactions in card number and then transaction ID order, and cards in card number order. (restates ASG-REQ-F-034)
- **ASG-C06-N-05**: The system shall refuse any write, update or unsupported request from the statement run, and any request for a source other than transactions, cards, customers or accounts, without changing any data. (restates ASG-REQ-F-036, ASG-REQ-F-037)

## Requirements

### Requirement 1: ASG-REQ-N-001 (design note)

**Business need (ASG-C06-N-01):** The system shall give the statement run read-only access to transaction, card, customer and account data, so that producing statements can never change them.

**As built today:** The system shall open the transaction, card cross-reference, customer and account files for reading only, never for update.

#### Acceptance criteria

1. The system shall open the transaction, card cross-reference, customer and account files for reading only, never for update. (rules ASG-BR-032)
2. GIVEN file: 'ACCTFILE'; operation: 'O' WHEN the statement file routine processes these inputs THEN The account file is opened for input and the result code is '00'. (ASG-C06-AC-01; ASG-BR-032)

### Requirement 2: ASG-REQ-F-031 (design note)

**Business need (ASG-C06-N-02):** The system shall report the outcome of every access the statement run makes to its data, so that failures can be detected.

**As built today:** When the statement program opens, reads or closes one of TRNXFILE, XREFFILE, CUSTFILE or ACCTFILE, the system shall return that file's two-character file status as the result code.

#### Acceptance criteria

1. When the statement program opens, reads or closes one of TRNXFILE, XREFFILE, CUSTFILE or ACCTFILE, the system shall return that file's two-character file status as the result code. (rules ASG-BR-033)
2. GIVEN file: 'XREFFILE'; operation: 'O' WHEN the statement file routine processes these inputs THEN The file opens and the result code is '00'. (ASG-C06-AC-02; ASG-BR-033)

### Requirement 3: ASG-REQ-F-032 (design note)

**Business need (ASG-C06-N-03):** The system shall let the statement run look up a customer by customer ID and an account by account ID.

**As built today:** When the statement program asks for a customer by key (operation 'K' on CUSTFILE), the system shall use the first characters of the supplied key, as many as the supplied key length, as the customer ID, return the matching customer record and return the file status as the result code.

#### Acceptance criteria

1. When the statement program asks for a customer by key (operation 'K' on CUSTFILE), the system shall use the first characters of the supplied key, as many as the supplied key length, as the customer ID, return the matching customer record and return the file status as the result code. (rules ASG-BR-034)
2. GIVEN A customer with ID '000000001' exists, and the statement program asks for a customer by key with key '000000001XYZ' and key length 9 WHEN The customer lookup runs THEN '000000001' is used as the customer ID, that customer's record is returned and the result code is the file status '00' (ASG-C06-AC-05; ASG-BR-034)
3. GIVEN No customer with ID '999999999' exists, and the statement program asks for that customer by key with key length 9 WHEN The customer lookup runs THEN No customer record is returned and the result code is the file status for record not found ('23') (ASG-C06-AC-06; ASG-BR-034)

### Requirement 4: ASG-REQ-F-033 (design note)

**Business need (ASG-C06-N-03):** The system shall let the statement run look up a customer by customer ID and an account by account ID.

**As built today:** When the statement program asks for an account by key (operation 'K' on ACCTFILE), the system shall use the first characters of the supplied key, as many as the supplied key length, as the account ID, return the matching account record and return the file status as the result code.

#### Acceptance criteria

1. When the statement program asks for an account by key (operation 'K' on ACCTFILE), the system shall use the first characters of the supplied key, as many as the supplied key length, as the account ID, return the matching account record and return the file status as the result code. (rules ASG-BR-035)
2. GIVEN An account with ID '00000000001' exists, and the statement program asks for an account by key with key '00000000001ABC' and key length 11 WHEN The account lookup runs THEN '00000000001' is used as the account ID, that account's record is returned and the result code is the file status '00' (ASG-C06-AC-07; ASG-BR-035)

### Requirement 5: ASG-REQ-F-034 (design note)

**Business need (ASG-C06-N-04):** The system shall give the statement run transactions in card number and then transaction ID order, and cards in card number order.

**As built today:** While the file is TRNXFILE or XREFFILE, the system shall support open ('O'), next-record read ('R') and close ('C'), returning records in key order: card number then transaction ID for transactions, card number for the cross-reference.

#### Acceptance criteria

1. While the file is TRNXFILE or XREFFILE, the system shall support open ('O'), next-record read ('R') and close ('C'), returning records in key order: card number then transaction ID for transactions, card number for the cross-reference. (rules ASG-BR-036)
2. GIVEN file: 'TRNXFILE'; operation: 'R' WHEN the statement file routine processes these inputs THEN The next transaction in card number and transaction ID order is returned in the 1000-byte data area. (ASG-C06-AC-03; ASG-BR-036)

### Requirement 6: ASG-REQ-F-035 (design note)

**Business need (ASG-C06-N-03):** The system shall let the statement run look up a customer by customer ID and an account by account ID.

**As built today:** While the file is CUSTFILE or ACCTFILE, the system shall support open ('O'), read by key ('K') and close ('C').

#### Acceptance criteria

1. While the file is CUSTFILE or ACCTFILE, the system shall support open ('O'), read by key ('K') and close ('C'). (rules ASG-BR-037)
2. GIVEN file: 'CUSTFILE'; operation: 'K' WHEN the statement file routine processes these inputs THEN The customer record for the supplied key is returned. (ASG-C06-AC-04; ASG-BR-037)

### Requirement 7: ASG-REQ-F-036 (historical artifact)

**Business need (ASG-C06-N-05):** The system shall refuse any write, update or unsupported request from the statement run, and any request for a source other than transactions, cards, customers or accounts, without changing any data.

**As built today:** If the operation is not supported for the file (write 'W', rewrite 'Z', or a read type the file does not support), then the system shall do nothing and return the file's last status as the result code.

#### Acceptance criteria

1. If the operation is not supported for the file (write 'W', rewrite 'Z', or a read type the file does not support), then the system shall do nothing and return the file's last status as the result code. (rules ASG-BR-038)
2. GIVEN The last operation on TRNXFILE returned status '00' WHEN The statement program asks for a write ('W') or a rewrite ('Z') on TRNXFILE THEN Nothing is written or changed and the result code returned is '00' (ASG-C06-AC-08; ASG-BR-038)
3. GIVEN The last operation on CUSTFILE returned status '00' WHEN The statement program asks for a next-record read ('R') on CUSTFILE THEN Nothing is read and the result code returned is '00' (ASG-C06-AC-09; ASG-BR-038)

### Requirement 8: ASG-REQ-F-037 (historical artifact)

**Business need (ASG-C06-N-05):** The system shall refuse any write, update or unsupported request from the statement run, and any request for a source other than transactions, cards, customers or accounts, without changing any data.

**As built today:** If the file name is not one of TRNXFILE, XREFFILE, CUSTFILE or ACCTFILE, then the system shall return without changing the result code.

#### Acceptance criteria

1. If the file name is not one of TRNXFILE, XREFFILE, CUSTFILE or ACCTFILE, then the system shall return without changing the result code. (rules ASG-BR-038)
2. GIVEN The caller's result code is 'XX' WHEN The statement program asks for any operation on a file named 'OTHERFIL' THEN Nothing happens and the result code is still 'XX' (ASG-C06-AC-10; ASG-BR-038)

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
