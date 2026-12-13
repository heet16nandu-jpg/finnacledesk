# Module 3a execution plan

One unit of work: the tool and its tests.

## Files, in order

| Order | File | Change |
|---|---|---|
| 1 | `finnacle_mcp_server/server.py` | Add `get_my_expense_claims` below the marked line, with an empty Pydantic input model and a small sorting function. Add the two imports it needs (`csv`, `pathlib`). `search_handbook` stays as it is. |
| 2 | `tests/test_module3a_extra.py` (new) | Two tests, below. |

Only these two application files change. The workflow's notes go in `guide-docs/`.

## Tests I will write

1. **Ordering (R2):** give the sorting function made-up claims, including an old expense filed late and two filed on the same day, and check the order.
2. **Extra input (G4):** call the real server as E017 while sending `employee_id: E012`, and check that only EXP-0033 comes back.

## How I will check it

`uv run pytest tests/test_module3a.py`, the extra tests, `tools_check.py` for E017 and E012, `uv run check.py`, and one message through the chat page's route (`POST /api/chat`) to show the desk still answers.

## What I will not do

- Not change the given files: `mcp_runtime.py`, `tools_check.py`, `data/expense_claims.csv`, `data/employees.csv`.
- Not change the locked test `tests/test_module3a.py`.
- Not change `handler.py`, the chat page, `pyproject.toml` or `uv.lock`.
- Not build the agent (part 3b).
