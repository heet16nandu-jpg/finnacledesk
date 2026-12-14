# Module 4 test report

All output below is copied from the runs in this stage.

## Automated tests (final code)
- `uv run pytest tests/test_module4.py`: `11 passed in 0.03s`
- `uv run pytest` (all modules, with the extra file): `47 passed in 36.95s`

## `uv run check.py` (final code)
```
PASS: All .env settings have values
PASS: GET / returns the chat page
PASS: GET /api/employees returns staff list
PASS: POST /api/chat returns reply, steps, usage
PASS: Gemini answers test question
PASS: LangSmith tracing is configured
PASS: handle() returns a reply
PASS: Handbook index exists
Results: 8/8 checks passed
```

## Receipt RC-14, real model
Run before the one wording fix below.
- `POST /api/chat` (temporary database copy): read UDUPI CORNER, 2026-12-08, ₹1,800; after "Yes, file it": "**Approved automatically (AUTO-001).** Claim EXP-0034 is filed"
- `ask.py --receipt receipts/RC-14.png --as E012`, then `ask.py "Yes, file it" --as E012`: "**Approved automatically (AUTO-001).** Claim EXP-0034 is filed: UDUPI CORNER, 2026-12-08, ₹1,800." This claim is now in the real database.

## Wording fix
The deadline check read "1 days". It now reads: "2026-12-08 is 1 day before 2026-12-09; the limit is 30 days". The tests and `check.py` above were run after this change.
