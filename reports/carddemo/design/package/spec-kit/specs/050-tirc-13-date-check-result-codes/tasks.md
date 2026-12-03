# Tasks: Date check result codes (TIRC-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 12 of 144, read-only. Read-only, so first: it touches nothing on the list; low risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] TIRC-C13-T1 [business-rules] Implement the business rules. Requirements: TIRC-REQ-F-140, TIRC-REQ-F-141, TIRC-REQ-F-142, TIRC-REQ-F-143, TIRC-REQ-F-144, TIRC-REQ-F-145, TIRC-REQ-F-146, TIRC-REQ-N-004. Rules: TIRC-BR-139, TIRC-BR-140, TIRC-BR-141, TIRC-BR-142, TIRC-BR-143, TIRC-BR-144, TIRC-BR-145.
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: TIRC-BR-139, TIRC-BR-140, TIRC-BR-141, TIRC-BR-142, TIRC-BR-143, TIRC-BR-144, TIRC-BR-145.
- [ ] TIRC-C13-T2 [api] Build the services behind the screens. Requirements: TIRC-REQ-F-140, TIRC-REQ-F-141, TIRC-REQ-F-142, TIRC-REQ-F-143, TIRC-REQ-F-144, TIRC-REQ-F-145, TIRC-REQ-F-146, TIRC-REQ-N-004. Rules: TIRC-BR-139, TIRC-BR-140, TIRC-BR-141, TIRC-BR-142, TIRC-BR-143, TIRC-BR-144, TIRC-BR-145. After: TIRC-C13-T1.
  - Expose the rules as the service the screens call.
- [ ] TIRC-C13-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: TIRC-REQ-F-140, TIRC-REQ-F-141, TIRC-REQ-F-142, TIRC-REQ-F-143, TIRC-REQ-F-144, TIRC-REQ-F-145, TIRC-REQ-F-146, TIRC-REQ-N-004. Criteria: TIRC-C13-AC-01, TIRC-C13-AC-02, TIRC-C13-AC-03, TIRC-C13-AC-04, TIRC-C13-AC-05, TIRC-C13-AC-06, TIRC-C13-AC-07. Golden cases: TIRC-C13-GD-01, TIRC-C13-GD-02, TIRC-C13-GD-03, TIRC-C13-GD-04, TIRC-C13-GD-05, TIRC-C13-GD-06, TIRC-C13-GD-07, TIRC-C13-GD-08, TIRC-C13-GD-09, TIRC-C13-GD-10, TIRC-C13-GD-11, TIRC-C13-GD-12, TIRC-C13-GD-13, TIRC-C13-GD-14. After: TIRC-C13-T1, TIRC-C13-T2.
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C13.json: 14 cases, 7 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
