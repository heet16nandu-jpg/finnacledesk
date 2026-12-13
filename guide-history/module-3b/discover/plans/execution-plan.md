# Module 3b execution plan

Two units of work, in this order. Each ends with its tests before the next starts.

## Unit 1: the guard
| Order | File | Change |
|---|---|---|
| 1 | `guard.py` | Fill `refusal_for()`: find staff IDs in any case (E012, E-012, E 012); refuse if any is not the asker's |
| 2 | `tests/test_module3b_extra.py` (new) | Spaced and hyphenated IDs are refused; EXP-0033 is not; your ID plus another is refused |

The guard goes first because it is small, needs no AI, and is the privacy rule.

## Unit 2: the agent
| Order | File | Change |
|---|---|---|
| 3 | `agent.py` | Fill `answer()`: a LangGraph `StateGraph` with a model step, a tool step and a routing edge, at most 4 AI calls |
| 4 | `tests/test_module3b_extra.py` | A failed tool is reported to the model and shown as "(failed)"; tools asked for on the 4th call are not run |

## Then the whole module
1. `uv run pytest` (all tests, so earlier modules are checked too).
2. `uv run check.py`.
3. The chat page's route, `POST /api/chat`, with the real model.
4. The three `ask.py` checks: meal limit (FIN-001), last claim (only EXP-0033), another's claims (refused).

Items 2 to 4 use the real Gemini key and make a few AI calls.

## What I will not do
- Change the given files (`mcp_runtime.py`, `model_tools.py`, `handler.py`, `main.py`, `ask.py`, `check.py`, the MCP server) or the locked test `tests/test_module3b.py`.
- Build conversation memory, questions back to the user, or a YAML allow-list.
- Add or upgrade any library.
