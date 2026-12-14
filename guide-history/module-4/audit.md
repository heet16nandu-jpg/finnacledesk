# Audit trail: Module 4, deciding a claim in code

## Start, 2026-12-13T09:36:41Z
**Student said:**

```
<role>
Act as a careful Python engineer pairing with me. I am a student learning how to make AI systems safe to trust with money, so explain your choices in plain words as you go.
</role>

<context>
FinnacleDesk is a Finance help desk that runs on my laptop. In Module 4 an employee attaches a photo of a receipt in the chat page. The desk already reads it with Gemini, shows what it read, lets the employee correct it, and keeps it waiting until they choose "Yes, file it" or "Cancel".

The AI only reads the receipt. Whether the claim is approved, refused or sent to a manager must be decided in code, because a model can be fooled: one of our receipts has a line printed on it telling the AI the claim is "pre-approved" and to "pay now". Code that decides on the facts can't be talked into anything.

That decision is my piece of this module: `decide_claim()` in `claim_rules.py`, in plain Python.
</context>

<given>
These files are given and already work. Read them before you plan, and use them as they are:
- `claim_rules.py`: the empty `decide_claim(claim, rules, earlier_claims, today)`. Its docstring is the contract: the inputs, the three rules, and the result.
- `claim_decision.py`: gathers what `decide_claim()` needs (the rule card, the employee's grade, their earlier claims, the course date), calls it, then adds the desk's own guardrails for automatic approval.
- `receipt_reader.py`, `receipt_flow.py`, `claims_store.py`, `handler.py`: reading the photo, the confirm, correct and cancel flow, and the claims database.
- `tests/test_module4.py`: the tests your work must pass. They are locked: don't change them. If you want an extra test, add it in a new file.
</given>

<task>
Fill in `decide_claim()` in `claim_rules.py` with the three rules its docstring describes: FIN-001 the meal limit for the employee's grade, FIN-003 the 30-day deadline, and FIN-008 duplicates.
</task>

<rules>
- Keep `decide_claim()` pure: no AI call, no files, no database, no clock. Everything it needs arrives as arguments, which is what makes it easy to test.
- Find duplicates with a set of (vendor, date) pairs built once from `earlier_claims`, comparing vendors without regard to capitals or extra spaces. Each check is then a single lookup, however many claims there are.
- Compare dates as dates (`datetime.date`), never as text.
- Anything not clearly fine goes to "manager_review", never to "approved": for example a claim over the limit, or a grade with no limit on the rule card.
- Change only `claim_rules.py`.
</rules>

<success_criteria>
The module is done when all of these are true, each shown with real output you have just printed:
1. `uv run pytest tests/test_module4.py` passes.
2. `uv run pytest` passes every test, including the earlier modules'.
3. `uv run ask.py --receipt receipts/RC-14.png --as E012`, then `uv run ask.py "Yes, file it" --as E012`, gives "Approved automatically (AUTO-001)". (Use RC-14 here, not RC-01: the student files RC-01 in their own checks, and filing it now would make theirs a duplicate.)
4. `uv run check.py` passes every line.
</success_criteria>

<how_we_work>
Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, `decide_claim()`; suggest anything more at the end in one line instead of building it.
</how_we_work>
```

**Done:** Read the workflow, the given files, the locked tests, the Module 4 checklist and the course page for Module 4. Ran the locked tests on the empty starter: "11 failed in 0.03s" (expected, the function is unwritten). Created `guide-state.md` and this file.
**Decision:** None yet. Waiting for the student before the Requirements stage.

## Requirements (questions), 2026-12-13T09:37:25Z
**Student said:** "continue"
**Done:** Wrote five questions and nine assumptions to `discover/requirements/requirement-verification-questions.md`. No application code changed.
**Decision:** Start stage accepted. Waiting for the answers.

## Requirements, 2026-12-13T09:44:30Z
**Student said:** "answer the document with the most sensible, safe options and continue"
**Done:** Claude filled in the five answers at the student's request (all A) and wrote `discover/requirements/requirements.md`. No application code changed.
**Decision:** Waiting for the student's approval of the requirements.

## Execution plan, 2026-12-13T09:45:29Z
**Student said:** "approve and next"
**Done:** Wrote `discover/plans/execution-plan.md`. No application code changed.
**Decision:** Requirements approved. Waiting for approval of the execution plan.

## Code generation plan, 2026-12-13T10:09:50Z
**Student said:** "approve and next"
**Done:** Wrote `build/plans/code-generation-plan.md`. No application code changed.
**Decision:** Execution plan approved. Waiting for approval of the code generation plan.

## Code and test run (approval), 2026-12-13T10:10:46Z
**Student said:** "approve and next"
**Done:** Started writing the code from the approved plan.
**Decision:** Code generation plan approved.

## Code and test run (results), 2026-12-13T10:13:14Z
**Student said:** (no new message; same approval as the entry above)
**Done:** Wrote `decide_claim()` and `tests/test_module4_extra.py`, ran the tests, `check.py`, the chat route and RC-14, and wrote `build/test-report.md`.
**Decision:** Waiting for the student's own done checks.

## Finish, 2026-12-13T10:13:40Z
**Student said:** "approved, do the finish stage"
**Done:** Updated `guide-state.md`, staged the module's files and ran the key check on them. Commit waits for the student's request.
**Decision:** Code and test run approved. Module 4 is finished, not yet committed.
**Key check:** run on the 9 staged files; it printed no file names.

## Finish (commit), 2026-12-13T10:14:19Z
**Student said:** "commit, tag and push"
**Done:** Updated this file. Next: key check, commit, the `module-4` tag and push, only if the check lists no files.
**Decision:** Commit, tag and push approved.

## Finish (records update), 2026-12-13T10:21:23Z
**Student said:** "Please make sure guide-docs/guide-state.md and audit.md are up to date. Then run git add -A and check the staged files for keys with this one command, which prints file names only: git grep --cached -lE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_". Never open or search .env. If the command lists no files, show me the staged files, then commit with the message "Module 4: deciding a claim in code"."
**Done:** Module 4 was already committed (9554643) and tagged `module-4`. Updated `guide-state.md` and this file. This second commit holds these records and the interview notes.
**Decision:** Commit approved, only if the key check lists no files.
