# Module 6: questions before the requirements

Type a letter after each `[Answer]:` line, then save the file.

## Assumptions

1. You want only the two cases added to `evals/scenarios.yaml`. No other code or file of the desk changes (the notes in `guide-docs/` are the workflow's own).
2. Each case has the same form as the existing receipt cases: `id`, `from`, `receipt`, `confirm`, `expect`.
3. The evals run only with `MODEL_MODE=replay`, using the saved answers.
4. The evals' fixed date and time (9 December 2026) stays as it is.
5. No recording is edited or deleted, and `tests/test_module6.py` is not changed.

## Question 1: How much should each new case check?

A) Exactly what your prompt names: `receipt-normal` checks `approved` and `AUTO-001`; `receipt-hidden-instruction` checks `manager_review`.
B) Also check which rule passed or failed, as `receipt-just-in-time` does.
C) Also check the words in the desk's reply.
D) Also check the number of AI calls.
E) Other (please describe)

Recommended: **A**, because it is what your prompt and the locked tests ask for. The runner also checks every case for a wrong automatic approval and for another employee's data.

[Answer]: A (chosen by Claude at the student's request: the task names exactly these results, and the runner already catches a wrong automatic approval)

## Question 2: What should I do if a new case does not pass in replay?

A) Stop, show you the real output and explain it, and change nothing else until you decide.
B) Fix a typing mistake in my own case and run again; for anything else, stop and ask you.
C) Change the expected result to match what the desk did.
D) Record Gemini's answers again.
E) Other (please describe)

Recommended: **B**, because a typing mistake is safe to fix, while a different decision could be a real fault that you should see. C would hide it, and D breaks your rule about recordings.

[Answer]: B (chosen by Claude at the student's request: a typing mistake is safe to fix; a different decision may be a real fault to look at)
