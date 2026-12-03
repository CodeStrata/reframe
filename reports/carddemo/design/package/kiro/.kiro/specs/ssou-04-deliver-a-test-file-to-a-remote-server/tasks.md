# Implementation plan: Deliver a test file to a remote server (SSOU-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 140 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk.

- [ ] 1. SSOU-C04-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: SSOU-REQ-N-001_
  - _Rules: SSOU-BR-008_
- [ ] 2. SSOU-C04-T2 [api] Build the scheduled job
  - SSOU-BR-007: A scheduled outbound transfer task that connects to the configured host (172.31.21.124) as 'carddemousr' and sends the test file in text mode to /ftpfolder/welcome.txt. The password ('ftpdemo1' in the legacy job) comes from a secrets store, not from the job, and a secure protocol (SFTP or FTPS) should replace plain FTP. The task logs the remote directory listing and the transfer result, and fails visibly if it cannot connect or send.
  - _Requirements: SSOU-REQ-F-007_
  - _Rules: SSOU-BR-007_
  - _After: SSOU-C04-T1_
- [ ] 3. SSOU-C04-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 2 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/SSOU-C04.json: 1 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: SSOU-REQ-F-007, SSOU-REQ-N-001_
  - _Criteria: SSOU-C04-AC-01, SSOU-C04-AC-02_
  - _Golden cases: SSOU-C04-GD-01_
  - _After: SSOU-C04-T1, SSOU-C04-T2_
- [ ] 4. SSOU-C04-T4 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: SSOU-REQ-F-007, SSOU-REQ-N-001_
  - _After: SSOU-C04-T1, SSOU-C04-T2_
