# Deliver a test file to a remote server (SSOU-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

System Configuration Migration · System Setup and Operational Utilities · runs as scheduled job · risk high

## Introduction

Sends the CardDemo test file to a remote server, so that operators can show that outbound file delivery from the environment works. It serves system operators. It must deliver the file intact to the agreed folder under the agreed name. It must never expose the remote server's sign-in credentials.

**User story:** As a system operator, I want to send the FTP test file to the remote server, so that outbound file transfer from the CardDemo environment can be exercised.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **SSOU-C04-N-01**: The system shall deliver the outbound test file as text to the /ftpfolder directory on server 172.31.21.124 under the name welcome.txt, and close the connection when the transfer ends. (restates SSOU-REQ-F-007)
- **SSOU-C04-N-02**: The system shall sign in to the remote server unattended with the delivery account 'carddemousr', using credentials that are kept outside the job definition and are not readable in job input or output. (restates SSOU-REQ-N-001)

## Requirements

### Requirement 1: SSOU-REQ-F-007 (design note)

**Business need (SSOU-C04-N-01):** The system shall deliver the outbound test file as text to the /ftpfolder directory on server 172.31.21.124 under the name welcome.txt, and close the connection when the transfer ends.

**As built today:** The system shall connect by FTP to server 172.31.21.124 as user 'carddemousr' with password 'ftpdemo1', switch to text (ASCII) mode, show and list the remote directory, change to /ftpfolder, send the dataset 'AWS.M2.CARDEMO.FTP.TEST' as welcome.txt and end the session.

#### Acceptance criteria

1. The system shall connect by FTP to server 172.31.21.124 as user 'carddemousr' with password 'ftpdemo1', switch to text (ASCII) mode, show and list the remote directory, change to /ftpfolder, send the dataset 'AWS.M2.CARDEMO.FTP.TEST' as welcome.txt and end the session. (rules SSOU-BR-007)
2. GIVEN Mainframe dataset: 'AWS.M2.CARDEMO.FTP.TEST'; Remote folder: /ftpfolder WHEN the Outbound File Delivery job processes these inputs THEN The remote server holds the file as /ftpfolder/welcome.txt, converted to ASCII text. (SSOU-C04-AC-01; SSOU-BR-007)

### Requirement 2: SSOU-REQ-N-001 (business rule)

**Business need (SSOU-C04-N-02):** The system shall sign in to the remote server unattended with the delivery account 'carddemousr', using credentials that are kept outside the job definition and are not readable in job input or output.

**As built today:** The system shall carry the FTP user name and password in plain text in the Outbound File Delivery job's input.

#### Acceptance criteria

1. The system shall carry the FTP user name and password in plain text in the Outbound File Delivery job's input. (rules SSOU-BR-008)
2. GIVEN Job input lines 2-3: 'carddemousr' / 'ftpdemo1' WHEN the Outbound File Delivery job processes these inputs THEN Anyone who can read the job source or its listing sees the server credentials. (SSOU-C04-AC-02; SSOU-BR-008)

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| SSOU-BR-007 | Send test file to remote server | design note | THE Outbound File Delivery job SHALL connect by FTP to server 172.31.21.124 as user 'carddemousr' with password 'ftpdemo1', switch to text (ASCII) mode, show and list the remote directory, change to /ftpfolder, send the dataset 'AWS.M2.CARDEMO.FTP.TEST' as welcome.txt and end the session. | medium | app/jcl/FTPJCL.JCL:30-41, app/jcl/FTPJCL.JCL:21-29 |
| SSOU-BR-008 | Send test file to remote server | business rule | THE Outbound File Delivery job SHALL carry the FTP user name and password in plain text in the job's input. | medium | app/jcl/FTPJCL.JCL:30-41, app/jcl/FTPJCL.JCL:21-29 |

### Worked examples

- SSOU-BR-007: Mainframe dataset = 'AWS.M2.CARDEMO.FTP.TEST'; Remote folder = /ftpfolder → The remote server holds the file as /ftpfolder/welcome.txt, converted to ASCII text.
- SSOU-BR-008: Job input lines 2-3 = 'carddemousr' / 'ftpdemo1' → Anyone who can read the job source or its listing sees the server credentials.

## Decision tables

None.

## Design notes

- SSOU-BR-007: A scheduled outbound transfer task that connects to the configured host (172.31.21.124) as 'carddemousr' and sends the test file in text mode to /ftpfolder/welcome.txt. The password ('ftpdemo1' in the legacy job) comes from a secrets store, not from the job, and a secure protocol (SFTP or FTPS) should replace plain FTP. The task logs the remote directory listing and the transfer result, and fails visibly if it cannot connect or send.

## Open questions

- SME-247: The file-transfer job has a fixed server address, user name and password written into it. Should the new system keep these values, or read the server and credentials from secured configuration or a secrets store? (Security team) On SSOU-BR-008.
- SME-248: The file-transfer job is described as receiving a file, but it actually sends the test file to the remote server. Should the transfer send files out, receive them, or both? (Integration team) On SSOU-BR-008.
- SME-249: The old file-transfer job has a connection timeout of 20 that is commented out and never used. Should the new transfer use a connection timeout? If so, what value, and does the second server address (10.81.148.4) have any role? (Integration team) On SSOU-BR-008.
- SME-250: What should happen, and who should be told, if signing on to the remote server, changing folder or sending the file fails? (Batch operations team) On SSOU-BR-008.
- SME-251: During the file transfer, the job shows the remote folder and lists its contents, but nothing uses the result. Are these steps needed in the new system, for example as a diagnostic or audit record, or can they be dropped? (Integration team) On SSOU-BR-008.
- DEF-151: Confirm this is deliberate: The FTP password is hard-coded in clear text in the job, the header comment calls it a job to receive a file although it sends one, and the dataset name is spelled CARDEMO rather than CARDDEMO as every other CardDemo dataset is. (Subject-matter expert) On SSOU-BR-008.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (2 in all).
