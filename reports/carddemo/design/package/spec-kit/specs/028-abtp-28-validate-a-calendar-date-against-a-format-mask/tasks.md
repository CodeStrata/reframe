# Tasks: Validate a calendar date against a format mask (ABTP-C28)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 1 of 144, read-only. Read-only, so first: it touches nothing on the list; low risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] ABTP-C28-T1 [business-rules] Implement the business rules. Requirements: ABTP-REQ-F-240, ABTP-REQ-F-241, ABTP-REQ-F-242, ABTP-REQ-F-243, ABTP-REQ-F-244, ABTP-REQ-F-246, ABTP-REQ-F-245. Rules: ABTP-BR-274, ABTP-BR-275, ABTP-BR-276, ABTP-BR-277, ABTP-BR-278, ABTP-BR-279, ABTP-BR-280, ABTP-BR-281, ABTP-BR-282, ABTP-BR-283, ABTP-BR-284, ABTP-BR-285, ABTP-BR-286.
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: ABTP-BR-278, ABTP-BR-279, ABTP-BR-280, ABTP-BR-281, ABTP-BR-282, ABTP-BR-283, ABTP-BR-284, ABTP-BR-285.
- [ ] ABTP-C28-T2 [business-rules] Implement error handling and messages. Requirements: ABTP-REQ-F-238. Rules: ABTP-BR-272.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] ABTP-C28-T3 [api] Build the services behind the screens. Requirements: ABTP-REQ-F-235, ABTP-REQ-F-236, ABTP-REQ-F-237, ABTP-REQ-F-239. Rules: ABTP-BR-269, ABTP-BR-270, ABTP-BR-271, ABTP-BR-273. After: ABTP-C28-T1, ABTP-C28-T2.
  - ABTP-BR-269: Provide a date-parsing service that takes a date of up to 10 characters and a format mask of up to 10 characters. It converts the date to a day number, starting from 0, and returns a severity and a message number for any problem. Use the platform's date library in place of the IBM date service, and keep the same message numbers.
  - ABTP-BR-270: Build a fresh 80-character result on every call to the date check and return it to the caller. Nothing may carry over from the previous call.
  - ABTP-BR-271: Return a structured result with severity, message number, verdict, tested date and mask. Also provide a formatted text form using the labels 'Mesg Code:', 'TstDate:' and 'Mask used:', for logs and diagnostics.
  - ABTP-BR-273: Give the severity from the date service back to the caller as the call's status code, so that callers can branch on it without parsing the message.
- [ ] ABTP-C28-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: ABTP-REQ-F-235, ABTP-REQ-F-236, ABTP-REQ-F-237, ABTP-REQ-F-238, ABTP-REQ-F-239, ABTP-REQ-F-240, ABTP-REQ-F-241, ABTP-REQ-F-242, ABTP-REQ-F-243, ABTP-REQ-F-244, ABTP-REQ-F-245, ABTP-REQ-F-246. Criteria: ABTP-C28-AC-01, ABTP-C28-AC-02, ABTP-C28-AC-03, ABTP-C28-AC-04, ABTP-C28-AC-05, ABTP-C28-AC-06, ABTP-C28-AC-07, ABTP-C28-AC-08, ABTP-C28-AC-09, ABTP-C28-AC-10, ABTP-C28-AC-11, ABTP-C28-AC-12, ABTP-C28-AC-13, ABTP-C28-AC-14, ABTP-C28-AC-15, ABTP-C28-AC-16, ABTP-C28-AC-17, ABTP-C28-AC-18, ABTP-C28-AC-19, ABTP-C28-AC-20, ABTP-C28-AC-21, ABTP-C28-AC-22. Golden cases: ABTP-C28-GD-01, ABTP-C28-GD-02, ABTP-C28-GD-03, ABTP-C28-GD-04, ABTP-C28-GD-05, ABTP-C28-GD-06, ABTP-C28-GD-07, ABTP-C28-GD-08, ABTP-C28-GD-09, ABTP-C28-GD-10, ABTP-C28-GD-11, ABTP-C28-GD-12, ABTP-C28-GD-13, ABTP-C28-GD-14, ABTP-C28-GD-15, ABTP-C28-GD-16, ABTP-C28-GD-17, ABTP-C28-GD-18, ABTP-C28-GD-19, ABTP-C28-GD-20, ABTP-C28-GD-21, ABTP-C28-GD-22, ABTP-C28-GD-23, ABTP-C28-GD-24. After: ABTP-C28-T1, ABTP-C28-T2, ABTP-C28-T3.
  - 22 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C28.json: 24 cases, 17 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
