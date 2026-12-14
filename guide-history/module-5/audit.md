# Module 5 audit trail

## Start, 2026-12-14T04:49:19Z
**Student said:**

```text
<role>
Act as a careful Python engineer pairing with me. I am a student learning how a person stays in charge of an AI system's decisions, so explain your choices in plain words as you go.
</role>

<context>
FinnacleDesk is a Finance help desk that runs on my laptop. In Module 4, claims that can't be approved automatically are marked for the manager's review. In this module the manager decides them, by opening an Approve or a Reject link and pressing Confirm.

Two things must be true, and both are enforced in code. A link can't be forged or altered: each one carries an HMAC-SHA256 signature made with a secret key that only the desk holds, so changing a single character breaks it. And only the first decision counts: if the manager clicks Approve twice, or Approve and then Reject, the second click changes nothing, even if both arrive at the same moment.

Those two pieces are mine: four functions in `links.py`.
</context>

<given>
These files are given and already work. Read them before you plan, and use them as they are:
- `links.py`: the four empty functions, `sign()`, `make_token()`, `check_token()` and `record_decision()`. Their docstrings are the contract, including the token's exact form.
- `approvals.py`: holds the secret key in `data/approval.key`, stores each link's expiry, and calls your functions. Its commands `uv run approvals.py list` and `uv run approvals.py decide "<link>"` test the links from the terminal.
- `approval_pages.py`: the manager's pages, `/manager` and `/approve`.
- `tests/test_module5.py`: the tests your work must pass. They are locked: don't change them. If you want an extra test, add it in a new file.
</given>

<task>
Fill in the four functions in `links.py`.
</task>

<rules>
- Use Python's `hmac` and `hashlib` modules for the signature, and compare signatures with `hmac.compare_digest`, never `==`, so the time taken doesn't reveal how much of a forged signature was right.
- "First click wins" is one guarded UPDATE whose WHERE clause includes `status = 'manager_review'`; its row count says whether this click was first. Don't read the status first and then write: two clicks at the same moment could both pass the read.
- `record_decision()` doesn't commit; `approvals.py` runs it inside its own transaction.
- Never print, log or commit the key. `data/approval.key` is already in `.gitignore`.
- Change only `links.py`.
</rules>

<success_criteria>
The module is done when all of these are true, each shown with real output you have just printed:
1. `uv run pytest tests/test_module5.py` passes.
2. `uv run pytest` passes every test, including the earlier modules'.
3. `uv run approvals.py list` shows a waiting claim with an Approve and a Reject link (Sneha's RC-10, filed in Module 4's done checks). If the list is empty because you already decided that claim earlier in this module, don't file anything: quote the output you printed then. Only if no claim has been waiting at any point, file it first: `uv run ask.py --receipt receipts/RC-10.png --as E013`, then `uv run ask.py "Yes, file it" --as E013`.
4. `uv run approvals.py decide "<the Approve link>"` prints "Decision recorded: approved", and running it again prints "Decision already recorded".
5. `uv run check.py` passes every line.
</success_criteria>

<how_we_work>
Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, the four functions in `links.py`; suggest anything more at the end in one line instead of building it.
</how_we_work>
```

**Done:** Read the workflow, `links.py`, `approvals.py`, `approval_pages.py`, the locked tests, the Module 5 checklist and the claims database (read only). Created `guide-docs/guide-state.md` and this file.
**Decision:** None yet; waiting for the student.

## Requirements (questions), 2026-12-14T04:50:51Z
**Student said:** "continue"
**Done:** Wrote three questions and seven assumptions to `guide-docs/discover/requirements/requirement-verification-questions.md`.
**Decision:** Start approved; waiting for the student's answers.

## Requirements, 2026-12-14T04:51:31Z
**Student said:** "I accept your recommended answers for all three; assumptions are fine"
**Done:** Recorded answers 1A, 2A, 3A and wrote `guide-docs/discover/requirements/requirements.md`.
**Decision:** Answers and assumptions approved; requirements waiting for approval.

## Execution plan, 2026-12-14T04:52:59Z
**Student said:** "approved and next"
**Done:** Wrote `guide-docs/discover/plans/execution-plan.md`.
**Decision:** Requirements approved; execution plan waiting for approval.

## Code generation plan, 2026-12-14T04:53:43Z
**Student said:** "approved and next"
**Done:** Wrote `guide-docs/build/plans/code-generation-plan.md`.
**Decision:** Execution plan approved; code generation plan waiting for approval.

## Code and test run, 2026-12-14T05:02:06Z
**Student said:** "approved and next"
**Done:** Filled in the four functions in `links.py`, added `tests/test_module5_extra.py`, filed RC-10 (EXP-0035), approved it once, ran the tests and `check.py`, and wrote `guide-docs/build/test-report.md`. The chat-route question failed on Gemini's usage limit (429).
**Decision:** Code generation plan approved; code and test run waiting for the student's checks.

## Done checks, 2026-12-14T05:08:54Z
(These two messages were logged late, at the time shown.)
**Student said:** "the desk is open"
**Student said:** "complete the done checks"
**Done:** Started a script for the done checks against the running desk. The student stopped it before any output; the database shows no new claim.
**Decision:** Done checks not completed.

## Finish, 2026-12-14T05:08:54Z
**Student said:** "skip this move to next
Please make sure guide-docs/guide-state.md and audit.md are up to date. Then run git add -A and check the staged files for keys with this one command, which prints file names only: git grep --cached -lE \"AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_\". Never open or search .env. If the command lists no files, show me the staged files, then commit with the message \"Module 5: the manager decides\"."
**Done:** Updated `guide-state.md` and this file, then staged, checked for keys and committed.
**Decision:** The student skipped the done checks by hand. Still not passed or not run: the chat-page question about claim status (Gemini usage limit, 429) and done checks 1 to 10 in the student guide.

Suggested for later, not built: a sign-in for the manager's pages.
