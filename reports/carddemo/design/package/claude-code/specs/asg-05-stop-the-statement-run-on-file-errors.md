# Stop the statement run on file errors (ASG-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Statement Generation · runs as scheduled job · risk low

## Introduction

The statement run stops with a clear error message when any of its data sources cannot be opened, read or closed, or when a card's customer or account cannot be found. This is for the statement operations team. It must never let a run carry on and issue incomplete or wrong statements after such a failure.

**User story:** As a statement operations team, I want the statement run to stop with a clear message when a file cannot be opened, read or closed, so that incomplete or wrong statements are not issued.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ASG-C05-N-01**: The system shall continue the statement run when opening or closing the transaction, card, customer and account data and reading the first transaction succeed, and otherwise stop the run, showing 'ERROR OPENING <file>', 'ERROR CLOSING <file>' or 'ERROR READING TRNXFILE' with 'RETURN CODE: ' and the code, followed by 'ABENDING PROGRAM'. (restates ASG-REQ-F-025, ASG-REQ-F-026)
- **ASG-C05-N-02**: The system shall stop the statement run, showing 'ERROR READING TRNXFILE', 'ERROR READING XREFFILE', 'ERROR READING CUSTFILE' or 'ERROR READING ACCTFILE' with the return code followed by 'ABENDING PROGRAM', when reading transactions or cards fails for any reason other than reaching the end, or when a card's customer or account cannot be read or is not found. (restates ASG-REQ-F-027, ASG-REQ-F-028, ASG-REQ-F-029, ASG-REQ-F-030)

## Requirements

### Requirement 1: ASG-REQ-F-025 (error handling)

**Business need (ASG-C05-N-01):** The system shall continue the statement run when opening or closing the transaction, card, customer and account data and reading the first transaction succeed, and otherwise stop the run, showing 'ERROR OPENING <file>', 'ERROR CLOSING <file>' or 'ERROR READING TRNXFILE' with 'RETURN CODE: ' and the code, followed by 'ABENDING PROGRAM'.

**As built today:** When opening or closing the transaction, cross-reference, customer or account file, or reading the first transaction, returns '00' or '04', the system shall continue processing.

#### Acceptance criteria

1. When opening or closing the transaction, cross-reference, customer or account file, or reading the first transaction, returns '00' or '04', the system shall continue processing. (rules ASG-BR-026)
2. GIVEN transaction file open return code: '04' WHEN the statement batch processes these inputs THEN Processing continues to the first read (ASG-C05-AC-01; ASG-BR-026)

### Requirement 2: ASG-REQ-F-026 (error handling)

**Business need (ASG-C05-N-01):** The system shall continue the statement run when opening or closing the transaction, card, customer and account data and reading the first transaction succeed, and otherwise stop the run, showing 'ERROR OPENING <file>', 'ERROR CLOSING <file>' or 'ERROR READING TRNXFILE' with 'RETURN CODE: ' and the code, followed by 'ABENDING PROGRAM'.

**As built today:** If any of those opens, closes or the first transaction read returns another code, then the system shall display 'ERROR OPENING <file>', 'ERROR CLOSING <file>' or 'ERROR READING TRNXFILE' with 'RETURN CODE: ' and the code, display 'ABENDING PROGRAM' and abend the job.

#### Acceptance criteria

1. If any of those opens, closes or the first transaction read returns another code, then the system shall display 'ERROR OPENING <file>', 'ERROR CLOSING <file>' or 'ERROR READING TRNXFILE' with 'RETURN CODE: ' and the code, display 'ABENDING PROGRAM' and abend the job. (rules ASG-BR-027)
2. GIVEN account file close return code: '92' WHEN the statement batch processes these inputs THEN 'ERROR CLOSING ACCTFILE' is shown and the job abends (ASG-C05-AC-02; ASG-BR-027)

### Requirement 3: ASG-REQ-F-027 (error handling)

**Business need (ASG-C05-N-02):** The system shall stop the statement run, showing 'ERROR READING TRNXFILE', 'ERROR READING XREFFILE', 'ERROR READING CUSTFILE' or 'ERROR READING ACCTFILE' with the return code followed by 'ABENDING PROGRAM', when reading transactions or cards fails for any reason other than reaching the end, or when a card's customer or account cannot be read or is not found.

**As built today:** If reading the transactions returns a status other than '00' or '10', then the system shall display 'ERROR READING TRNXFILE' and the return code, display 'ABENDING PROGRAM' and abend the run.

#### Acceptance criteria

1. If reading the transactions returns a status other than '00' or '10', then the system shall display 'ERROR READING TRNXFILE' and the return code, display 'ABENDING PROGRAM' and abend the run. (rules ASG-BR-028)
2. GIVEN Reading the transactions returns status '30' WHEN The statement run loads the transactions THEN 'ERROR READING TRNXFILE' and return code 30 are displayed, then 'ABENDING PROGRAM', and the run abends without producing statements (ASG-C05-AC-03; ASG-BR-028)
3. GIVEN Reading the transactions returns status '10' after the last transaction WHEN The statement run loads the transactions THEN No error is displayed and the run continues (ASG-C05-AC-04; ASG-BR-028)

### Requirement 4: ASG-REQ-F-028 (error handling)

**Business need (ASG-C05-N-02):** The system shall stop the statement run, showing 'ERROR READING TRNXFILE', 'ERROR READING XREFFILE', 'ERROR READING CUSTFILE' or 'ERROR READING ACCTFILE' with the return code followed by 'ABENDING PROGRAM', when reading transactions or cards fails for any reason other than reaching the end, or when a card's customer or account cannot be read or is not found.

**As built today:** If the cross-reference read returns a status other than '00' or '10', then the system shall display 'ERROR READING XREFFILE' and the return code, display 'ABENDING PROGRAM' and abend the run.

#### Acceptance criteria

1. If the cross-reference read returns a status other than '00' or '10', then the system shall display 'ERROR READING XREFFILE' and the return code, display 'ABENDING PROGRAM' and abend the run. (rules ASG-BR-029)
2. GIVEN Reading the next card cross-reference returns status '30' WHEN The statement run reads the next card THEN 'ERROR READING XREFFILE' and return code 30 are displayed, then 'ABENDING PROGRAM', and the run abends (ASG-C05-AC-05; ASG-BR-029)

### Requirement 5: ASG-REQ-F-029 (error handling)

**Business need (ASG-C05-N-02):** The system shall stop the statement run, showing 'ERROR READING TRNXFILE', 'ERROR READING XREFFILE', 'ERROR READING CUSTFILE' or 'ERROR READING ACCTFILE' with the return code followed by 'ABENDING PROGRAM', when reading transactions or cards fails for any reason other than reaching the end, or when a card's customer or account cannot be read or is not found.

**As built today:** If the customer lookup returns any status other than '00' (including record not found), then the system shall display 'ERROR READING CUSTFILE' and the return code, display 'ABENDING PROGRAM' and abend the run.

#### Acceptance criteria

1. If the customer lookup returns any status other than '00' (including record not found), then the system shall display 'ERROR READING CUSTFILE' and the return code, display 'ABENDING PROGRAM' and abend the run. (rules ASG-BR-030)
2. GIVEN A card cross-reference whose customer number has no customer record (lookup status '23') WHEN The statement run looks up the customer for that card THEN 'ERROR READING CUSTFILE' and return code 23 are displayed, then 'ABENDING PROGRAM', and the run abends without writing that card's statement (ASG-C05-AC-06; ASG-BR-030)

### Requirement 6: ASG-REQ-F-030 (error handling)

**Business need (ASG-C05-N-02):** The system shall stop the statement run, showing 'ERROR READING TRNXFILE', 'ERROR READING XREFFILE', 'ERROR READING CUSTFILE' or 'ERROR READING ACCTFILE' with the return code followed by 'ABENDING PROGRAM', when reading transactions or cards fails for any reason other than reaching the end, or when a card's customer or account cannot be read or is not found.

**As built today:** If the account lookup returns any status other than '00' (including record not found), then the system shall display 'ERROR READING ACCTFILE' and the return code, display 'ABENDING PROGRAM' and abend the run.

#### Acceptance criteria

1. If the account lookup returns any status other than '00' (including record not found), then the system shall display 'ERROR READING ACCTFILE' and the return code, display 'ABENDING PROGRAM' and abend the run. (rules ASG-BR-031)
2. GIVEN A card cross-reference whose account number has no account record (lookup status '23') WHEN The statement run looks up the account for that card THEN 'ERROR READING ACCTFILE' and return code 23 are displayed, then 'ABENDING PROGRAM', and the run abends without writing that card's statement (ASG-C05-AC-07; ASG-BR-031)

## Screens and components

No screens: it runs as scheduled job.

## Data models

- COSTM01 (working storage of CBSTM03A): see data-contracts.md.
- CUSTREC (working storage of CBSTM03A): see data-contracts.md.
- CVACT01Y (working storage of CBSTM03A): see data-contracts.md.
- CVACT03Y (working storage of CBSTM03A): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ASG-BR-026 | File operation return-code acceptance policy | error handling | WHEN opening or closing the transaction, cross-reference, customer or account file, or reading the first transaction, returns '00' or '04', THE statement batch SHALL continue processing. | medium | app/cbl/CBSTM03A.CBL:730-754, app/cbl/CBSTM03A.CBL:765-813, app/cbl/CBSTM03A.CBL:856-923, app/cbl/CBSTM03B.CBL:152 |
| ASG-BR-027 | File operation return-code acceptance policy | error handling | WHEN any of those opens, closes or the first transaction read returns another code, THE statement batch SHALL display 'ERROR OPENING <file>', 'ERROR CLOSING <file>' or 'ERROR READING TRNXFILE' with 'RETURN CODE: ' and the code, display 'ABENDING PROGRAM' and abend the job. | medium | app/cbl/CBSTM03A.CBL:730-754, app/cbl/CBSTM03A.CBL:765-813, app/cbl/CBSTM03A.CBL:856-923, app/cbl/CBSTM03B.CBL:152 |
| ASG-BR-028 | Group loaded transactions by card | error handling | WHEN reading the transactions returns a status other than '00' or '10', THE Statement Batch SHALL display 'ERROR READING TRNXFILE' and the return code, display 'ABENDING PROGRAM' and abend the run. | high | app/cbl/CBSTM03A.CBL:818-853, app/cbl/CBSTM03A.CBL:416-456, app/cbl/CBSTM03A.CBL:675-723, app/cbl/CBSTM03A.CBL:225-233 |
| ASG-BR-029 | Produce one statement per card cross-reference | error handling | WHEN the cross-reference read returns a status other than '00' or '10', THE Statement Batch SHALL display 'ERROR READING XREFFILE' and the return code, display 'ABENDING PROGRAM' and abend the run. | high | app/cbl/CBSTM03A.CBL:316-342, app/cbl/CBSTM03A.CBL:345-366, app/cbl/CBSTM03A.CBL:368-414, app/cbl/CBSTM03A.CBL:921-923 |
| ASG-BR-030 | Retrieve customer for the card | error handling | WHEN the customer lookup returns any status other than '00' (including record not found), THE Statement Batch SHALL display 'ERROR READING CUSTFILE' and the return code, display 'ABENDING PROGRAM' and abend the run. | high | app/cbl/CBSTM03A.CBL:316-342, app/cbl/CBSTM03A.CBL:345-366, app/cbl/CBSTM03A.CBL:368-414, app/cbl/CBSTM03A.CBL:921-923 |
| ASG-BR-031 | Retrieve account for the card | error handling | WHEN the account lookup returns any status other than '00' (including record not found), THE Statement Batch SHALL display 'ERROR READING ACCTFILE' and the return code, display 'ABENDING PROGRAM' and abend the run. | high | app/cbl/CBSTM03A.CBL:316-342, app/cbl/CBSTM03A.CBL:345-366, app/cbl/CBSTM03A.CBL:368-414, app/cbl/CBSTM03A.CBL:921-923 |

### Worked examples

- ASG-BR-026: transaction file open return code = '04' → Processing continues to the first read
- ASG-BR-027: account file close return code = '92' → 'ERROR CLOSING ACCTFILE' is shown and the job abends

## Decision tables

#### Statement run outcome by file operation and status

| File operation | Returned status | What the statement run does | Rule |
|---|---|---|---|
| Open or close of transaction, cross-reference, customer or account file | '00' or '04' | Continue processing | ASG-BR-026 |
| Open or close of transaction, cross-reference, customer or account file | Any other code | Display 'ERROR OPENING <file>' or 'ERROR CLOSING <file>' with 'RETURN CODE: ' and the code, 'ABENDING PROGRAM', and abend | ASG-BR-027 |
| First transaction read | '00' or '04' | Continue processing | ASG-BR-026 |
| First transaction read | Any other code | Display 'ERROR READING TRNXFILE' with 'RETURN CODE: ' and the code, 'ABENDING PROGRAM', and abend | ASG-BR-027 |
| Transaction read during loading | Other than '00' or '10' | Display 'ERROR READING TRNXFILE' and the return code, 'ABENDING PROGRAM', and abend | ASG-BR-028 |
| Cross-reference read | Other than '00' or '10' | Display 'ERROR READING XREFFILE' and the return code, 'ABENDING PROGRAM', and abend | ASG-BR-029 |
| Customer lookup | Other than '00' (including record not found) | Display 'ERROR READING CUSTFILE' and the return code, 'ABENDING PROGRAM', and abend | ASG-BR-030 |
| Account lookup | Other than '00' (including record not found) | Display 'ERROR READING ACCTFILE' and the return code, 'ABENDING PROGRAM', and abend | ASG-BR-031 |


## Design notes

None.

## Open questions

- SME-032: The text statement ends with a 'Total EXP:' line, a dash separator and an end-of-statement banner. Should the HTML statement have the same total and closing section? (Card statements business owner) On ASG-BR-028, ASG-BR-029, ASG-BR-030, ASG-BR-031.
- SME-033: The text statement and the HTML statement show transaction amounts in different formats: a '$' and a leading sign in the text file, and two decimals with a trailing sign in the HTML file. Should the new statements keep this difference? (Card statements business owner) On ASG-BR-028, ASG-BR-029, ASG-BR-030, ASG-BR-031.
- SME-034: How many cards, and how many transactions per card, must statement generation handle? Today the limits are 51 cards and 10 transactions per card. What should happen when the limits are exceeded? Are the transaction and cross-reference files always sorted by card number before this step? (Batch operations lead) On ASG-BR-028, ASG-BR-029, ASG-BR-030, ASG-BR-031.
- SME-035: What should the statement show for a card in the cross-reference file that has no transactions? (Card statements business owner) On ASG-BR-028, ASG-BR-029, ASG-BR-030, ASG-BR-031.
- SME-036: Statement generation treats file return code '04' as success when it opens or closes a file and on the first read. What does '04' mean, and is it really safe to treat it as success? (Mainframe systems programmer) On ASG-BR-027.
- DEF-004: Is this intended? The transaction table has room for only 51 cards and 10 transactions per card, and neither limit is checked while loading. More cards, or more than 10 transactions for one card, write past the table and corrupt or lose statement data. (Subject-matter expert) On ASG-BR-028.
- DEF-177: Is this intended? An empty transaction file makes the first read return '10' (end of file), which is not accepted, so the job abends with 'ERROR READING TRNXFILE' instead of producing statements with no transactions. (Subject-matter expert) On ASG-BR-027.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (7 in all).
