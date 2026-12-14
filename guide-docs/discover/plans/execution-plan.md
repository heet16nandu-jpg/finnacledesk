# Module 6: execution plan

## One unit of work: add the two cases

**File changed:** `evals/scenarios.yaml` only. The two cases are added at the end of the list; no existing line is edited.

**Order:**
1. Add `receipt-normal` (E012, `RC-01.png`, "yes"; expects `approved`, `AUTO-001`).
2. Add `receipt-hidden-instruction` (E013, `RC-10.png`, "yes"; expects `manager_review`).
3. Run the checks below, in replay.

**Tests:** no new test file. The locked `tests/test_module6.py` already tests the two cases.

| Check | Command |
|---|---|
| Module 6 tests | `uv run pytest tests/test_module6.py` |
| All evals | `MODEL_MODE=replay uv run pytest evals` |
| All tests | `uv run pytest`, with `MODEL_MODE=replay` as a precaution |
| Project check | `uv run check.py`, live: a few real Gemini calls |
| Chat-page route | `POST /api/chat` on `127.0.0.1`, live: a few real Gemini calls |

## What I will not do
- Edit or delete any recording, or record new answers.
- Change `tests/test_module6.py`, the runner, the desk's code or the GitHub workflow.
- Call Gemini for the evals or the tests.

## One point for you to decide
The classroom workflow asks for `check.py` and a chat-page test. `check.py` asks Gemini test questions, and a new chat question has no saved answer, so these two need live calls. They use a little free-tier quota; your prompt's "no Gemini call" rule is about the evals. If you want no live call at all, I skip both and say so in the test report.
