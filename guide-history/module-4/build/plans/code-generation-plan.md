# Module 4 code generation plan

## Unit 1: `decide_claim()` in `claim_rules.py`
- [x] 1. A small helper that writes money the way the desk does: ₹1,200.
- [x] 2. A small helper that makes a (vendor, date) pair: the vendor with extra spaces removed and capitals ignored, the date as a `datetime.date`.
- [x] 3. FIN-001: look up the grade's limit. Pass only if a limit is known and the amount is above 0 and at or under it.
- [x] 4. FIN-003: turn the text into a `datetime.date` and subtract it from `today`. Pass if 0 to `max_age_days` days; "late" means more days than that. A future or unreadable date fails but is not late.
- [x] 5. FIN-008: build the set of pairs once from `earlier_claims`, then make one lookup.
- [x] 6. Record each check with rule_id, name, what was compared, and passed.
- [x] 7. Decide: duplicate, then late, then all passed, otherwise manager review.

## Unit 2: extra tests
- [x] 8. New `tests/test_module4_extra.py`: future date, unreadable date and zero amount go to manager review; a refused earlier claim counts as a duplicate.

## Test run
- [x] 9. `uv run pytest tests/test_module4.py`, then `uv run pytest`
- [x] 10. `uv run check.py`
- [x] 11. A receipt through `POST /api/chat`, using a temporary copy of the database
- [x] 12. `ask.py` with RC-14, then "Yes, file it"
- [x] 13. Write `guide-docs/build/test-report.md` quoting the real output

## Fixed points
No imports beyond Python's own `datetime`. No AI call, file, database or clock inside the function.
