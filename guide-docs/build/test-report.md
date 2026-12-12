# Module 1: test report

Output copied from the runs of 12 December 2026.

## Given tests: `uv run pytest tests/test_module1.py`

```
6 passed, 1 skipped in 4.63s
```

## Friendly reply when Gemini keeps failing (fake Gemini, no file added)

```
handler - ERROR - Gemini API error: Failed to reach Gemini after 3 attempts
I apologize, but I'm having trouble connecting right now. Please try again in a moment.
[{'kind': 'ai', 'title': 'AI call failed after 3 retries', 'detail': 'Connection issue'}]
```

## Real question: `uv run ask.py "What is FinnacleDesk?" --as E012`

```
"reply": "I am FinnacleDesk, the FinWorks employee service desk assistant. I'm here to help you with HR, IT, and general workplace inquiries. How can I assist you today?"
"input_tokens": 44, "output_tokens": 38, "total_tokens": 82, "seconds": 1.37
```

## Setup check: `uv run check.py`

First run, with the output captured: all 7 checks printed PASS and `Results: 7/7 checks passed`, then the script stopped with
`UnicodeEncodeError` while printing its final tick mark (Windows uses the cp1252 encoding for captured output).
`check.py` is a given file and was not changed. Second run, with `PYTHONIOENCODING=utf-8`:

```
PASS: All .env settings have values
PASS: GET / returns the chat page
PASS: GET /api/employees returns staff list
PASS: POST /api/chat returns reply, steps, usage
PASS: Gemini answers test question
PASS: LangSmith tracing is configured
PASS: handle() returns a reply
Results: 7/7 checks passed
✓ All checks passed! FinnacleDesk is ready to use.
```

## Chat page route: `POST /api/chat`

```
200 ... 'usage': {'ai_calls': 1, 'input_tokens': 44, 'output_tokens': 41, 'total_tokens': 85, 'seconds': 0.96}
```
