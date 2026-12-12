# Module 1: requirements questions

Write a letter (or your own words) after each `[Answer]:`, save the file with **Ctrl+S**, then send:
`I've answered all the questions. Please continue.`

## Assumptions

Tell me if any of these is wrong.

- Only the inside of `call_gemini()` in `gemini_client.py` changes.
- The token counts come from Gemini's response (`usage_metadata`). They are never estimated.
- The key is read from `.env`, and nothing prints or logs it.
- Model name, `@traceable` line and library versions stay as they are.

## Question 1: When should the call be tried again?

*A "retry" means trying the same call again after it fails. At most 3 attempts in all.*

- A. After any error, waiting 1 second and then 2 seconds
- B. Only when Gemini says it is busy
- C. After any error, straight away with no wait
- D. Never
- Other (please describe)

**Recommended: A**, because it is simple, and the growing wait gives a busy Gemini time to recover.

[Answer]:A

## Question 2: What if Gemini sends back no text?

- A. Return an empty reply as it is
- B. Try again
- C. Show a made-up apology as the reply
- D. Raise an error
- Other (please describe)

**Recommended: A**, because the code's description asks for `""` when there is no text.

[Answer]:A

## Question 3: What does `duration` (the time taken) include?

- A. The total time, including retries and waits
- B. Only the attempt that worked
- C. Only the waiting time
- D. Nothing, always 0
- Other (please describe)

**Recommended: A**, because that is the time the employee actually waits.

[Answer]:A

## Question 4: What happens after the third failure?

- A. Raise `GeminiAPIError` with a short message; the desk then shows its friendly reply
- B. Return an empty reply
- C. Show Gemini's full error to the employee
- D. Keep trying
- Other (please describe)

**Recommended: A**, because the given `handler.py` already turns this error into a friendly reply.

[Answer]:A. Nothing logs the key or the settings.

## Question 5: How are Gemini's token counts named in the result?

*A "token" is a small piece of text. Gemini charges by the number of tokens.*

- A. `prompt_token_count` → `input_tokens`, `candidates_token_count` → `output_tokens`, `total_token_count` → `total_tokens`
- B. Keep Gemini's own names
- C. Return only the total
- D. Estimate them from the length of the text
- Other (please describe)

**Recommended: A**, because the desk and the tests expect those three names.

[Answer]:A
