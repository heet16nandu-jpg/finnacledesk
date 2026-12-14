# Module 5 test report

All output below is copied from the runs in this stage. Link signatures are shortened here with "...".

## Automated tests
- `uv run pytest tests/test_module5.py`: `9 passed in 0.14s`
- `uv run pytest tests/test_module5.py tests/test_module5_extra.py`: `11 passed in 0.95s`
- `uv run pytest` (all modules): `61 passed in 62.34s (0:01:02)`

## RC-10
`approvals.py list` first printed `No claims are waiting for the manager.`, so RC-10 was filed as E013. It became EXP-0035: "**Marked for your manager's review.**"

## `uv run approvals.py list`
```
1 claim(s) waiting for the manager:

EXP-0035  Sneha Patil (E013)
  GRAND MERIDIAN BANQUETS, 2026-12-06, ₹48,000, other
  Approve: http://127.0.0.1:8000/approve?t=EXP-0035.approve.1797396969.9a0fec80...
  Reject:  http://127.0.0.1:8000/approve?t=EXP-0035.reject.1797396969.d78fd973...
```

## `uv run approvals.py decide "<Approve link>"`, run twice
```
Decision recorded: approved
Decision already recorded: approved. Nothing was changed.
```

## `uv run check.py`
```
PASS: All .env settings have values
PASS: GET / returns the chat page
PASS: GET /api/employees returns staff list
PASS: POST /api/chat returns reply, steps, usage
PASS: Gemini answers test question
PASS: LangSmith tracing is configured
PASS: handle() returns a reply
PASS: Handbook index exists
PASS: data/approval.key is listed in .gitignore
Results: 9/9 checks passed
```
The `/api/chat` line above checks only that a reply comes back, not what it says.

## Chat page route: NOT PASSED
`POST /api/chat` as E013, "What is the status of my last claim?", returned HTTP 200 with "Sorry, something went wrong on my side. Please try again." The log shows `429 RESOURCE_EXHAUSTED` from Gemini (the key's usage limit). Three tries gave the same reply.

Read straight from the database, without Gemini: `EXP-0035 approved manager -> approved by your manager`. This does not replace the chat test.
