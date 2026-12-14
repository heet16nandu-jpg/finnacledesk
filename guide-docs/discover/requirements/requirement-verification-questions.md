# Module 5: questions before the requirements

Write your choice after each `[Answer]:` line, for example `[Answer]: A`. Then save the file.

Words used below: a **token** is the text inside a link, `claim ID.decision.expiry.signature`. The **signature** is a code made from the first three parts and the secret key, so only the desk can make it.

## Question 1: What should count as a claim ID in a link?

The contract says claim IDs "look like `EXP-0035`". The desk writes at least four digits, and can write more after `EXP-9999`.

- A) `EXP-` followed by one or more digits (**recommended**: it matches the pattern already in `approvals.py`, so the two files agree)
- B) Exactly four digits (claim 10000 could then never be approved)
- C) Four or more digits
- D) Any text without a dot
- E) Other (please describe)

[Answer]: A

## Question 2: What if `make_token()` is asked for a decision that is not approve or reject?

- A) Sign it as given; `check_token()` refuses it when the link is used (**recommended**: it keeps to the docstring, and only `approvals.py` calls it, with fixed words)
- B) Stop with an error in `make_token()`
- C) Change it to reject
- D) Return an empty text
- E) Other (please describe)

[Answer]: A

## Question 3: Should I add a small test file of my own?

The locked tests click twice one after the other. They never click twice **at the same moment**, and they do not try a few odd tokens (capital letters in the signature, an extra line at the end).

- A) Yes, one short new file, `tests/test_module5_extra.py`, covering both (**recommended**: "even if both arrive at the same moment" is one of your two promises, and this shows it)
- B) Yes, but only the two-clicks-at-once test
- C) Yes, but only the odd-token tests
- D) No, the locked tests are enough
- E) Other (please describe)

[Answer]: A

## My assumptions (tell me if any is wrong)

1. Only `links.py` changes, plus the new test file if you want it, and the notes in `guide-docs/`.
2. The signature is checked before the expiry. A link that is both altered and old is "invalid", because nothing in an altered link can be trusted.
3. The check is exact: a capital letter in the signature, a space or an extra line makes the token invalid. (`approvals.py` already trims spaces around a pasted link before calling your function.)
4. The signature is worked out over the text exactly as received, so even an added leading zero in the expiry breaks the link.
5. `record_decision()` writes the status it is given ("approved" or "rejected", chosen by `approvals.py`). The guard is that the claim is still in `manager_review`.
6. The key arrives as an argument. `links.py` never reads the key file, prints it or logs it.
7. RC-10 is not filed yet, so before the `list` check we file it with your two `ask.py` commands. This uses your Gemini key from `.env`, which I will not open.
