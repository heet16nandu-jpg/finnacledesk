# Module 5 execution plan

## Unit 1: the four functions
Change `links.py` only, in this order:
1. `sign()`: HMAC-SHA256 of the text with the key.
2. `make_token()`: join the three parts and add the signature.
3. `check_token()`: check the form, then the signature, then the expiry.
4. `record_decision()`: one guarded `UPDATE`, no commit.

## Unit 2: tests and checks
Add `tests/test_module5_extra.py`:
- two clicks at the same moment record exactly one decision;
- a capital letter in the signature, an extra line at the end and a leading zero in the expiry are invalid.

Then run, in this order:
1. `uv run pytest tests/test_module5.py`
2. `uv run pytest`
3. File RC-10 as E013 (your two `ask.py` commands)
4. `uv run approvals.py list`, then `decide` twice with the Approve link
5. `uv run check.py`
6. A test of the chat page's route, `POST /api/chat` (the workflow asks for it)

## What I will not do
- I will not change the given files (`approvals.py`, `approval_pages.py` and the rest) or the locked test `tests/test_module5.py`.
- I will not open `.env`, or print, log or commit `data/approval.key`.
- I will not build anything extra.
