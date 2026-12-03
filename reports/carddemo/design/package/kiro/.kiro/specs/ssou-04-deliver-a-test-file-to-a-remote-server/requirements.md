# Requirements: Deliver a test file to a remote server (SSOU-C04)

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
