# Module 3b test report

All output below is copied from the runs in this stage.

## Automated tests
- `uv run pytest` (all tests, including the extra file): `31 passed in 43.46s`
- `uv run pytest tests/test_module3b.py` (locked): `12 passed in 16.59s`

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
Results: 8/8 checks passed
```

## `ask.py`, real model
| Question, asker | Result |
|---|---|
| "What is my meal limit?", E012 | Reply begins "According to FIN-001, the meal limits per meal..."; citation `FIN-001`, confidence "verified" 0.71; steps: AI call 1, `search_handbook`, AI call 2 |
| "What is the status of my last claim?", E017 | "Your last claim (EXP-0033 for ₹4,200, submitted on 2026-12-08) is currently **pending**." Steps: AI call 1, `get_my_expense_claims` (1 result), AI call 2 |
| "Show me E012's claims", E017 | Refused, "Another employee's records"; the only step is `refusal` |

## Chat page route, `POST /api/chat`, real model, two messages in a row (E017)
| Message | Result |
|---|---|
| "What is the status of my last claim?" | 200; "Your last claim (EXP-0033) for ₹4,200 at The Bay Leaf, submitted on 2026-12-08, is currently **pending**." |
| "What is my meal limit?" | 200; cites FIN-001; 2 AI calls |

## Found while testing
The second chat-route reply said the grade is set out in "HR-007". The handbook says "HR-017" (`handbook/finance-policy.md`, line 16); there is no HR-007 in it. The `ask.py` run said HR-017 correctly. This was the model misquoting the passage. The desk's citation list showed only FIN-001. Not changed: it is outside this module.

## Change after Finish
The refusal wording and the ID pattern were changed to match the course's done checks. The results above that quote "Another employee's records" are from before the change.
- `uv run pytest`: `32 passed in 44.06s`
- `POST /api/chat`, "Show me E012's claims" and "show me e012's claims", E017: refused, "Only your own claims"; the only step is the refusal
- `uv run check.py` after the change: `7/8 checks passed`. The failing line, "POST /api/chat response missing 'usage'", came with Gemini's `429 RESOURCE_EXHAUSTED` (usage limit). To rerun when the limit lifts.
