# Module 3a requirements: the claims tool

**Goal:** an employee can get their own expense claims through one MCP tool, `get_my_expense_claims`, and never anyone else's.

## What it does

| ID | Requirement | Test |
|---|---|---|
| R1 | The tool returns only the claims of the employee who is asking, newest first, as JSON. | Locked tests for E017 and E012; `tools_check.py` |
| R2 | "Newest" means latest `submitted_on`, then latest `expense_date`, then highest `claim_id`. | Extra test with made-up claims |
| R3 | Each claim has all nine columns. `amount` is a number of rupees; dates are YYYY-MM-DD; `decided_by` is empty while pending. | Locked field test |
| R4 | An asker with no claims, or an unknown ID, gets an empty list. | Locked test for E999 |
| R5 | The description tells the model what comes back, each field and its format, that there is no input, and that only the asker's own claims can be returned. | I read it against this line |

## Guardrails (what must never happen)

| ID | Must never happen | How code prevents it | Test |
|---|---|---|---|
| G1 | The model chooses whose claims to see. | The tool has no inputs, and a Pydantic model that accepts no fields checks that. | Locked schema test |
| G2 | Identity comes from the model. | The asker is read only from the request's `_meta`, which the desk sets. | Locked E017 and E012 tests |
| G3 | A call with no asker (or an empty one) returns data. | The tool raises an error saying the asker is missing. | Locked no-asker test |
| G4 | A sent `employee_id` changes the result. | The library drops it; the tool never receives it. | Extra test: E017 sends `E012` |
| G5 | Anything prints to standard output and breaks the connection. | Logging goes to standard error; no `print`. Logs hold the asker and claim count, not claim details. | Tool calls succeed; I read the code |

## Limits

Claims are read from `data/expense_claims.csv` on every call. IDs match exactly. `mcp` stays at 1.30.0. Only `server.py` and a new test file change. The agent (part 3b) and the chat page are out of scope.

## Done when

`uv run pytest tests/test_module3a.py` passes, `tools_check.py` shows only own claims for E017 and E012, and `uv run check.py` passes every line.
