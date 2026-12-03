# Requirements: Read statement data sources safely (ASG-C06)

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
