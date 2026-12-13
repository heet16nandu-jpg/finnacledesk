# Module 4 execution plan

One unit of work: the decision function.

| Order | File | Change |
|---|---|---|
| 1 | `claim_rules.py` | Fill `decide_claim()`: the three checks, the duplicate set, then the decision |
| 2 | `tests/test_module4_extra.py` (new) | Future date and unreadable date go to manager review; zero amount goes to manager review; a refused earlier claim still counts as a duplicate |

## Then check the whole module
1. `uv run pytest tests/test_module4.py`, then `uv run pytest` (all modules).
2. `uv run check.py`.
3. The chat page's route, `POST /api/chat`, for a receipt.
4. `uv run ask.py --receipt receipts/RC-14.png --as E012`, then `uv run ask.py "Yes, file it" --as E012`.

Items 2 to 4 use your Gemini key. Items 3 and 4 write to your claims database (`data/claims.db`). For item 3, I will use a temporary copy of the database, so your own done checks start clean. I will not file RC-01.

## What I will not do
- Change the given files (`claim_decision.py`, `receipt_reader.py`, `receipt_flow.py`, `claims_store.py`, `handler.py` or any other) or the locked test `tests/test_module4.py`.
- Add a library, or ask the AI to decide anything.
