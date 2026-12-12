# Module 1: requirements

## Goal

The desk answers an employee's question using Gemini, reliably, and shows what each answer cost. The one piece to build is the inside of `call_gemini()` in `gemini_client.py`.

## What it must do

| # | Requirement | How it is tested |
|---|---|---|
| R1 | Send the question and the system instruction to Gemini, and return its answer. If Gemini sends no text, the reply is empty (`""`). | `test_it_returns_the_answer`, `test_it_sends_the_question_and_the_instruction`; the empty case by reading the code |
| R2 | Return the real token counts (input, output, total), read from the response's `usage_metadata`. Never estimate or make them up. | `test_it_returns_the_real_token_counts` |
| R3 | If a call fails for any reason, try again: at most 3 attempts in all, waiting 1 second and then 2 seconds. | `test_a_failure_is_retried`, `test_it_gives_up_after_three_attempts`; the waits by reading the code |
| R4 | After the third failure, raise `GeminiAPIError` with a short message. The desk then shows the employee a friendly reply. | `test_it_gives_up_after_three_attempts`; the friendly reply with a fake failing Gemini |
| R5 | Return `duration`: the total seconds, including retries and waits. | `test_it_reports_how_long_the_call_took`; retries included by reading the code |

## What must never happen

| Never | How it is prevented |
|---|---|
| The key is printed, logged or written into a file | The key is read from `.env` only, with `os.getenv`. The new code logs nothing. Staged files are checked for keys before the commit. |
| Token counts are invented | They come only from Gemini's response. |
| The call is retried without limit | A fixed limit of 3 attempts. |

## Out of scope

No changes to `handler.py`, `main.py`, `ask.py`, `check.py`, `ui/`, the tests, the `@traceable` line or the library versions.
