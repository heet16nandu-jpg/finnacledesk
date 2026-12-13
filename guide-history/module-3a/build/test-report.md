# Module 3a test report

All output below is quoted from runs on 2026-12-13, after the code was written.

| Check | Real output |
|---|---|
| `uv run pytest tests/test_module3a.py` | `7 passed in 21.00s` |
| `uv run pytest tests/test_module3a_extra.py` | `2 passed in 5.91s` |
| `uv run tools_check.py --as E017` | `Claims for E017: 1` (EXP-0033, employee_id E017) |
| `uv run tools_check.py --as E012` | `Claims for E012: 2` (EXP-0031, then EXP-0027, both employee_id E012) |
| `uv run check.py` | `Results: 8/8 checks passed` |
| `POST /api/chat`, "What is my meal limit?" as E012 | status `200`, citation `FIN-001` |

The chat page cannot use the new tool yet (that is part 3b). The chat route test only shows the desk still answers.
