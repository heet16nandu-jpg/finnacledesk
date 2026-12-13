# Module 3b code generation plan

Plain words used here: a **node** is one step of the graph, the **state** is the notes passed from step to step, and an **edge** is the arrow that picks the next step.

```
start -> model --(asked for tools, and under 4 AI calls)--> tools -> back to model
               \--(answered, or 4 AI calls made)---------> end
```

## Unit 1: the guard
- [x] 1. `guard.py`: one pattern for staff IDs, any case: E, an optional space or hyphen, then exactly three digits. EXP-0033 and E0123 do not match.
- [x] 2. `refusal_for()`: if any ID found differs from the asker's, return the agreed title and reason; otherwise return None.
- [x] 3. New `tests/test_module3b_extra.py`: spaced and hyphenated IDs refused; EXP-0033 allowed; own ID plus another refused.
- [x] 4. Run the guard tests.

## Unit 2: the agent (`agent.py`)
- [x] 5. State: conversation, waiting tool calls, reply, steps, AI calls, three token totals, tool results.
- [x] 6. Fetch the tool list once with `model_tools.list_tools()`.
- [x] 7. **Model node:** call `model_tools.call_model()`; keep Gemini's reply in the conversation unchanged; add the AI step, call count and tokens. Set the reply only when no tools are asked for.
- [x] 8. **Tool node:** run each asked tool with `model_tools.call_tool()` and the asker's ID from the desk; an error is caught and passed on as the result; add one step per tool; add `tool_reply()` to the conversation. Keep only successful results in `tool_results`.
- [x] 9. **Routing edge:** go to the tool node if tools were asked for and AI calls are under `MAX_AI_CALLS` (4), otherwise end. It only reads the state.
- [x] 10. Build the `StateGraph`, run it with `ainvoke` (the async form, because the helpers are async), and return the dictionary `handler.py` expects.
- [x] 11. Add two tests to the extra file: a failed tool shows "(failed)" and the model receives the error; tools asked for on the 4th call are not run.

## Test run
- [x] 12. `uv run pytest`
- [x] 13. `uv run check.py`
- [x] 14. `POST /api/chat` with the real model, two messages in a row
- [x] 15. The three `ask.py` checks
- [x] 16. Write `guide-docs/build/test-report.md` quoting the real output

## Fixed points
Only the given `call_model()` and `call_tool()` talk to the model and tools. `langgraph` stays at 1.2.16.
