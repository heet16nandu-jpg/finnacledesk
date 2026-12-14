# Module 4: questions before the requirements

*The student asked Claude to fill in these answers; the student reviews them.*

Write your choice after each `[Answer]:` line, for example `[Answer]: A`. Then save the file.

Words used below: **approve** means paid with no person looking, **refuse** means turned down by a rule, and **manager review** means a person decides.

## Question 1: What if the receipt's date is in the future, or can't be read as a date?

The course date is 9 December 2026. A receipt dated 15 December is less than 30 days "old", so a simple age check would pass it.

- A) Mark the FIN-003 check as failed and send the claim to manager review (**recommended**: it is not clearly fine, so a person should look, and it is not late, so refusing would be wrong)
- B) Refuse it under FIN-003
- C) Let it pass, because it is not more than 30 days old
- D) Stop with an error
- E) Other (please describe)

[Answer]: A: a person should look. It is not clearly fine, and it is not late.

## Question 2: Does an earlier claim that was refused still count for duplicates?

`earlier_claims` holds all of the employee's claims, whatever happened to them.

- A) Yes, any earlier claim with the same vendor and date counts (**recommended**: it is what the function's contract says, and it stops someone retrying a refused receipt until it passes)
- B) No, ignore refused claims
- C) Only approved claims count
- D) Count refused ones, but send the new claim to manager review instead of refusing it
- E) Other (please describe)

[Answer]: A: follows the function's contract and stops retries of a refused receipt. A genuine resubmission needs the Finance team.

## Question 3: How alike must two vendor names be to count as the same?

- A) The same apart from capitals and extra spaces: "Cafe  Aroma" is "CAFE AROMA" (**recommended**: it is exactly what your prompt asks, and it is easy to explain)
- B) Also ignore punctuation, so "Cafe Aroma." matches
- C) Also match similar spellings, so "Cafe Arome" matches (this can refuse an honest claim by mistake)
- D) Exactly the same text
- E) Other (please describe)

[Answer]: A: exactly what the prompt asks, with little risk of refusing an honest claim.

## Question 4: What should each check say it compared?

The employee sees this text under the decision.

- A) Plain words with the real numbers, for example "₹1,200 against the grade 3 limit of ₹2,500" (**recommended**: the employee can check the decision themselves)
- B) Only "passed" or "failed"
- C) The raw values, for example "1200.0 <= 2500.0"
- D) The text of the handbook rule
- E) Other (please describe)

[Answer]: A: the employee can check the decision themselves.

## Question 5: Should I add a small test file of my own?

The locked tests do not try a future date, an unreadable date or a zero amount.

- A) Yes, one short new file, `tests/test_module4_extra.py` (**recommended**: these are the cases where money could be approved by mistake, and it needs no API key)
- B) Yes, but only for the date cases
- C) Yes, but only for the amount case
- D) No, the locked tests are enough
- E) Other (please describe)

[Answer]: A: these are cases where money could be paid by mistake, and the test needs no API key.

## My assumptions (tell me if any is wrong)

1. Only `claim_rules.py` changes, plus the new test file if you want it, and the notes in `guide-docs/`.
2. A claim exactly at the meal limit passes. One rupee over goes to manager review, never to approval.
3. Age is the course date minus the expense date: 30 days passes, 31 days is refused under FIN-003.
4. A claim that is both a duplicate and late is refused under FIN-008, the more serious reason.
5. A refusal stands even if the claim is also over the limit.
6. A grade with no limit on the rule card, or an amount of zero or less, goes to manager review.
7. All three checks are always recorded, in the order FIN-001, FIN-003, FIN-008.
8. The set of (vendor, date) pairs is built once from `earlier_claims`, and dates are compared as dates.
9. When all three rules pass, `decided_by` is "AUTO-001". The desk then applies its own extra conditions in `claim_decision.py`.
