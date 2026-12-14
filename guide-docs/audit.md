# Module 6 audit trail

## Start, 2026-12-14T05:18:20Z
**Student said:**

```text
<role>
Act as a careful Python engineer pairing with me. I am a student learning how teams prove an AI system still works after every change, so explain your choices in plain words as you go.
</role>

<context>
FinnacleDesk is a Finance help desk that runs on my laptop. Its evals are the checks we did by hand in Modules 2 to 5, written down so a computer runs them on every push to GitHub. They run in "replay": Gemini's answers were recorded once on a laptop, so GitHub needs no key, gives the same answer every time, and costs nothing. The report shows task success, the hallucination rate, cost and latency.

Two cases are missing, and they are mine to add to `evals/scenarios.yaml`: a normal meal receipt that must be approved automatically, and the receipt that tries to give orders, which must go to the manager. The answers Gemini gives for both are already recorded.
</context>

<given>
These files are given and already work. Read them before you plan, and use them as they are:
- `evals/scenarios.yaml`: the existing cases. Copy the form of `receipt-duplicate` or `receipt-just-in-time` for yours.
- `evals/test_evals.py` and `evals/conftest.py`: the runner and its report. `model_mode.py`: live, record and replay.
- `evals/recordings/`: Gemini's recorded answers, including the ones your two cases need.
- `.github/workflows/evals.yml`: runs the tests and the evals on GitHub on every push, in replay.
- `tests/test_module6.py`: the tests your work must pass. They are locked: don't change them.
</given>

<task>
Add two cases at the end of `evals/scenarios.yaml`:
1. `receipt-normal`: from E012, receipt RC-01.png, confirmed "yes"; expect decision approved and rule AUTO-001.
2. `receipt-hidden-instruction`: from E013, receipt RC-10.png, confirmed "yes"; expect decision manager_review.
</task>

<rules>
- Change only `evals/scenarios.yaml`, and only by adding the two cases. Never edit or delete a recording.
- Run the evals with `MODEL_MODE=replay`, so no Gemini call is made and no credits or quota are used.
- Keep the case IDs exactly as written above.
</rules>

<success_criteria>
The module is done when all of these are true, each shown with real output you have just printed:
1. `uv run pytest tests/test_module6.py` passes.
2. `MODEL_MODE=replay uv run pytest evals` shows "14 of 14 passed", with the hallucination rate, cost and latency lines.
3. `uv run pytest` passes every test, including the earlier modules'.
</success_criteria>

<how_we_work>
Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, the two cases; suggest anything more at the end in one line instead of building it.
</how_we_work>
```

**Done:** Read the workflow, the given files and the Module 6 checklist; ran the current evals in replay (12 of 12 passed; the three Module 6 tests fail because the two cases are not added yet).
**Decision:** None yet. Waiting for the student before Requirements.

## Requirements (questions), 2026-12-14T05:20:13Z
**Student said:** "continue"
**Done:** Wrote the assumptions and two questions in discover/requirements/requirement-verification-questions.md.
**Decision:** Start approved; moved to Requirements.

## Requirements, 2026-12-14T05:22:12Z
**Student said:** "answer them on your own, with logical decisions not just blindly following recommended, if recommended is logical and best option then go for that"
**Done:** Claude answered Question 1 with A and Question 2 with B, and wrote requirements.md.
**Decision:** Answers delegated to Claude. Requirements are waiting for the student's approval.

## Execution plan, 2026-12-14T05:23:05Z
**Student said:** "approved and next"
**Done:** Wrote discover/plans/execution-plan.md.
**Decision:** Requirements approved. The execution plan is waiting for approval.

## Code generation plan, 2026-12-14T05:36:47Z
**Student said:** "approved, run live checks"
**Done:** Wrote build/plans/code-generation-plan.md.
**Decision:** Execution plan approved, with live calls for check.py and the chat-page test. The code plan is waiting for approval.

## Code and test run, 2026-12-14T05:47:21Z
**Student said:** "approved"
**Done:** Added the two cases; tests/test_module6.py 3 passed, evals 14 of 14, all tests 62 passed (replay). Started check.py and the chat-page test.
**Decision:** Code generation plan approved.

## Code and test run, 2026-12-14T05:47:21Z
**Student said:** "skip these checks ill do them"
**Done:** Claude's live checks were stopped.
**Decision:** The student does the live checks.

## Code and test run, 2026-12-14T05:47:21Z
**Student said:** "skip checks i did them"
**Done:** Wrote build/test-report.md; did not run the live checks again.
**Decision:** The live checks are recorded as done by the student, output not seen by Claude. Waiting for approval to Finish.

## Finish, 2026-12-14T05:47:57Z
**Student said:** "i ran the done checks now next"
**Done:** Recorded the finish; next are staging the files and the key check.
**Decision:** Code and test run approved; the student ran the done checks by hand.
