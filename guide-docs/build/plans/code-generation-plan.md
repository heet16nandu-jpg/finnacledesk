# Module 1: code generation plan

All code goes inside `call_gemini()` in `gemini_client.py`. The `@traceable` line above it stays exactly as it is.

## Steps

- [x] 1. Note the start time, so `duration` covers every attempt and wait.
- [x] 2. Write a small inner function that makes one attempt:
  `genai.Client(api_key=os.getenv("GEMINI_API_KEY")).models.generate_content(model=MODEL_NAME, contents=message_text, config=types.GenerateContentConfig(system_instruction=system_instruction))`
- [x] 3. Put tenacity's retry on that inner function: `stop_after_attempt(3)` and `wait_exponential(multiplier=1, min=1, max=4)`, which waits 1 second and then 2 seconds. It retries after any error.
- [x] 4. If all 3 attempts fail, raise `GeminiAPIError("Failed to reach Gemini after 3 attempts")`. The new code prints and logs nothing.
- [x] 5. Return a dict:
  - `reply`: `response.text`, or `""` if there is none;
  - `usage_metadata`: `input_tokens`, `output_tokens` and `total_tokens`, read from `prompt_token_count`, `candidates_token_count` and `total_token_count`;
  - `duration`: seconds since step 1.
- [x] 6. Run `uv run pytest tests/test_module1.py`.
- [x] 7. Run the friendly-reply check with a fake failing Gemini.
- [x] 8. Run `uv run ask.py "What is FinnacleDesk?" --as E012`, `uv run check.py`, and the `POST /api/chat` test.
- [x] 9. Write the test report with the real output.
