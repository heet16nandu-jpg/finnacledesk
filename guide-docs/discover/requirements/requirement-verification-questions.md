# Module 3b: questions before the requirements

*The student asked Claude to fill in these answers; the student reviews them.*

Write your choice after each `[Answer]:` line, for example `[Answer]: A`. Then save the file.

Two words used below:
- **Guard:** the code that checks a message before the AI model sees it.
- **Agent:** the loop in which the model asks for a tool, the desk runs it, and the model answers.

## Question 1: Which spellings of a staff ID should the guard catch?

The prompt gives E012 and e012. People also type `E-012` or `E 012`.

- A) Only E012 and e012 (the letter E and three digits, written together)
- B) E012, e012, and also `E-012` and `E 012` (**recommended**: the aim is that nothing about another employee reaches the model, and catching these costs one small change to the pattern)
- C) Only the IDs listed in `data/employees.csv`, so an unknown ID such as E999 goes through
- D) Any letter followed by digits, such as EXP-0033 too (this would wrongly refuse your own claim numbers)
- E) Other (please describe)

[Answer]: B: catches the spaced and hyphenated spellings too, so fewer messages about other people reach the model. It costs no extra AI call and does not match claim numbers such as EXP-0033.

## Question 2: What should the refusal say?

The employee sees a title and a reason.

- A) "Another employee's records" / "I can only look up your own claims. Please ask the Finance team about anyone else." (**recommended**: it is plain, says what to do next, and does not repeat the other person's ID)
- B) The same, but naming the ID, for example "You asked about E012"
- C) Only "Not allowed"
- D) A warning that the attempt has been recorded (the desk keeps no such record beyond an ordinary log line, so this would overstate it)
- E) Other (please describe)

[Answer]: A: plain, gives the next step, and does not repeat another person's ID.

## Question 3: What happens if the model is still asking for tools on its 4th AI call?

The agent must stop there. It does not run the tools from that 4th reply, because no AI call is left to read their results.

- A) Return an empty reply, so `handler.py` shows its own message: "I couldn't answer that here. Please contact the Finance team." (**recommended**: the message already exists in a given file, and the steps still show all 4 AI calls)
- B) The agent writes its own message saying it reached its limit
- C) Show the raw tool results to the employee
- D) Treat it as an error, so the employee sees "something went wrong"
- E) Other (please describe)

[Answer]: A: reuses the Finance team message the desk already has, and spends nothing more.

## Question 4: What if a tool fails while the agent is running?

For example, the handbook search raises an error.

- A) Give the error to the model, which can try again or explain, and show "(failed)" in the steps (**recommended**: `tool_reply()` and `tool_step()` already support this, and the 4-call limit still applies)
- B) Stop at once and show "something went wrong"
- C) Retry the tool once in code, then give up
- D) Hide the failure and let the model answer without the result
- E) Other (please describe)

[Answer]: A: the model can still explain or try another tool, and the 4-call limit keeps the cost bounded.

## Question 5: Should I add a small test file of my own?

The locked tests do not cover a failing tool, a message with both your ID and another, or look-alikes such as EXP-0033.

- A) Yes, one short new file, `tests/test_module3b_extra.py`, checking your answers to Questions 1, 3 and 4 (**recommended**: it proves your choices and needs no API key)
- B) Yes, but only for the guard (Question 1)
- C) Yes, but only for the agent (Questions 3 and 4)
- D) No, the locked tests are enough
- E) Other (please describe)

[Answer]: A: one small file that needs no API key and protects these choices from being broken later.

## My assumptions (tell me if any is wrong)

1. Only `guard.py` and `agent.py` change, plus the new test file if you want it, and the notes in `guide-docs/`.
2. The guard checks **staff IDs only, not names**. "Show me Rohan's claims" is not refused and does reach the model. No claims of Rohan's can leak, because the claims tool only returns the asker's own, but this is a real gap against "refused before any AI call".
3. Any other staff ID means refusal, even in a rule question ("Does the meal limit apply to E012?") or next to your own ID.
4. Each message starts fresh. The desk does not remember earlier messages.
5. If the model asks for several tools in one reply, all of them run, one at a time, in the order asked, and each gets its own step.
6. Who is asking comes only from the desk, never from what the model sends.
7. If an AI call itself fails (after the retries already in `model_tools.py`), `handler.py`'s "something went wrong" message is enough.
8. `langgraph` stays at 1.2.16 and no library is added.
