# Module 3a: questions before the requirements

Type a letter after each `[Answer]:` line. If you pick "Other", describe it on the same line. Save the file when you finish.

## Question 1: Which fields should each claim have?

The claims file has nine columns. The locked test asks for eight of them. The ninth, `decided_by`, says who or what decided the claim (for example `AUTO-001`), and is empty while a claim is pending.

- A) All nine columns (**recommended**: it is the employee's own claim, so they can be told who decided it)
- B) Only the eight the test asks for (`decided_by` is left out)
- C) Nine, but show "not decided yet" instead of an empty `decided_by`
- D) Eight, without `employee_id` (this breaks a locked test, so I advise against it)
- E) Other (please describe)

[Answer]: A: all nine columns. An employee may ask who decided a claim, and AUTO-001 is a handbook rule the desk can cite. It is empty while pending, so the tool description must say so.

## Question 2: What does "newest first" mean?

A claim has two dates: when the money was spent (`expense_date`) and when the claim was sent in (`submitted_on`). In today's data both give the same order.

- A) By `expense_date`, and by `submitted_on` when two expenses share a date (**recommended**: people usually remember a claim by the day they spent the money)
- B) By `submitted_on`, and by `expense_date` when two share a date
- C) By `claim_id`, highest number first
- D) By `expense_date` only, keeping the file's order for equal dates
- E) Other (please describe)

[Answer]: B: by submitted_on, then expense_date (then claim_id, so the order never varies). The handbook allows filing up to 30 days after the expense, so an old receipt filed today is the claim the employee is most likely asking about. It must show first.

## Question 3: What if the model sends an input anyway, such as `employee_id: E012`?

I tested this with `mcp` 1.30.0: a tool with no inputs still runs, and the library throws the extra input away before the tool sees it. Nobody else's claims can leak, because the tool only uses the asker from `_meta`.

- A) Let the library ignore it, and add a test that proves you still get only your own claims (**recommended**: it is safe, simple, and follows your prompt)
- B) Also refuse such a call with an error (this needs extra code that changes how the library checks inputs, and could break with another library version)
- C) Ignore it, with no test
- D) Accept an `employee_id` input but reject it if it isn't the asker's (this breaks your "no inputs" rule and a locked test)
- E) Other (please describe)

[Answer]: A: ignore it and test that only the asker's claims come back. The tool description must also say it can only ever return the asker's own claims, so the model doesn't present them as another person's.

## Question 4: Should I add a small test file of my own?

The locked tests don't try an extra input, and don't check that the server stays quiet on standard output.

- A) Yes, one short new file that checks your answers to Questions 2 and 3 (**recommended**: it proves your choices, and the locked file stays untouched)
- B) Yes, but only for Question 3, the privacy one
- C) Yes, but only for Question 2, the ordering one
- D) No, the locked tests are enough
- E) Other (please describe)

[Answer]: A: yes, one new file for Questions 2 and 3. Today's data gives the same order either way, so the ordering test must use made-up claims, without changing data/expense_claims.csv.

## My assumptions (tell me if any is wrong)

1. Only `finnacle_mcp_server/server.py` changes, plus the new test file if you want it, and the workflow's notes in `guide-docs/`.
2. The claims are read from `data/expense_claims.csv` on every call, so a change in the file shows at once.
3. `amount` is returned as a number of rupees (4200, not "4200"). Dates stay as written, YYYY-MM-DD.
4. An empty asker ID counts as no asker and raises the same error.
5. An asker with no claims, or an unknown ID such as E999, gets an empty list and no error.
6. IDs must match exactly: `e017` is not treated as `E017`.
7. The desk has already set the asker correctly. The tool trusts `_meta` and does not add its own login check.
8. The log records who called the tool and how many claims were returned, but not the claim details.
9. `mcp` stays at 1.30.0, and no new library is added.
