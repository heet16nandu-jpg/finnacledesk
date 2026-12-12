# Module 2: questions before the requirements

Type a letter after each `[Answer]:` line. If you pick "Other", describe it on the same line.

## Question 1: Where should a rule's text stop?

The handbook has section headings that are not rules, such as `## **Who approves a claim**` after FIN-014 and `## **How to claim**` after AUTO-001. The locked tests pass either way.

- A) At the next heading of any kind (**recommended**: a rule then holds only its own words, so the source a finance team checks is clean)
- B) Only at the next rule heading (FIN-014 and AUTO-001 would also hold the section text that follows them)
- C) At the next rule heading, but add the section text to the list as extra passages (there would be more than 12 passages, so it breaks "Rules indexed: 12")
- D) At the first blank line after the heading (FIN-001 would lose its list of limits)
- E) Other (please describe)

[Answer]:A: at the next heading of any kind, so FIN-014 doesn't pick up the "Who approves a claim" section

## Question 2: Which spellings of a rule ID should count?

This is how `found_rule_ids()` reads Gemini's reply.

- A) Only the exact form, such as `FIN-001` (**recommended**: it uses the given `RULE_ID` pattern and matches how the handbook writes IDs)
- B) Also lower case, such as `fin-001`
- C) Also without the hyphen, such as `FIN 001`
- D) Both B and C
- E) Other (please describe)

[Answer]:A

## Question 3: Should I add a small test file of my own?

The locked tests check that FIN-001 stops before the next rule, but not that a rule stops before a section heading.

- A) Yes, one short new file that checks your answers to Questions 1 and 2 (**recommended**: it proves the choices you made, and the locked file stays untouched)
- B) Yes, but only for Question 1
- C) Yes, but only for Question 2
- D) No, the locked tests are enough
- E) Other (please describe)

[Answer]:A: yes, to check your choices for 1 and 2

## My assumptions (tell me if any is wrong)

1. Only `build_index.py` and `handbook_search.py` change, plus the new test file if you want it.
2. A rule's text keeps the handbook's formatting (lists and bold); only the spaces at both ends are trimmed.
3. A rule ID named twice in a reply is listed once.
4. If the index is missing or Gemini can't embed the question, `search()` raises the error. The given `handler.py` catches it and then asks Gemini **without** the handbook. I won't change that.
5. `build_index.py` downloads the online handbook and overwrites `handbook/finance-policy.md`. If that file changes, I'll tell you, and you decide whether to commit it.
6. Your Gemini key is already in `.env` from Module 1. I won't open that file.
7. `chromadb` stays at 1.5.9.
