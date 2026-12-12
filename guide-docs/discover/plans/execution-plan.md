# Module 1: execution plan

## Files

| Order | File | Change |
|---|---|---|
| 1 | `gemini_client.py` | Fill the body of `call_gemini()`. This is the only application file that changes. |

No new test file: the given tests cover the piece.

One unit of work.

## Tests and checks

| Check | What it shows |
|---|---|
| `uv run pytest tests/test_module1.py` | Answer, token counts, what is sent, duration, retries and giving up (6 tests; the live one is skipped) |
| A one-off command that makes a fake Gemini fail and calls `handle()` (no file added) | The employee gets the friendly reply |
| `uv run ask.py "What is FinnacleDesk?" --as E012` | A real reply with real token counts |
| `uv run check.py` | Every line PASS |
| `POST /api/chat` on `127.0.0.1` | The chat page's route answers too |

## What I will not do

- Change `main.py`, `handler.py`, `ask.py`, `check.py`, `ui/` or `tests/test_module1.py`.
- Change the `@traceable` line, `MODEL_NAME`, `GeminiAPIError` or the versions in `pyproject.toml`.
- Add conversation memory, streaming or anything else outside this module.
- Open or print `.env`.
