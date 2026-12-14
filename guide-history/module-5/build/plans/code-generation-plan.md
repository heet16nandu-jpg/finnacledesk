# Module 5 code generation plan

## `links.py`
- [x] 1. `sign()`: `hmac.new(key, payload.encode("utf-8"), hashlib.sha256).hexdigest()`.
- [x] 2. `make_token()`: join claim ID, decision and expiry with dots, then add `.` and `sign()` of that text.
- [x] 3. `check_token()`, form: the whole token must match `EXP-` digits, `approve` or `reject`, digits, and 64 lower-case hex characters (`re.fullmatch`, digits 0 to 9 only). If not, return `("invalid", "", "")`.
- [x] 4. `check_token()`, signature: recalculate it from the received text and compare with `hmac.compare_digest`, never `==`. If different, return `("invalid", "", "")`.
- [x] 5. `check_token()`, expiry: if `now` is at or after the expiry, return `"expired"`, else `"ok"`, with the claim ID and decision.
- [x] 6. `record_decision()`: one statement, `UPDATE claims SET status = ?, decided_by = 'manager' WHERE claim_id = ? AND status = 'manager_review'`. Return `True` only if the row count is 1. No read first, and no commit (`approvals.py` owns the transaction).

## Tests and checks
- [x] 7. `tests/test_module5_extra.py`: two threads, each with its own connection to a temporary database, click at the same moment; exactly one wins.
- [x] 8. Same file: a capital letter in the signature, an extra line at the end and a leading zero in the expiry are invalid.
- [x] 9. Run `uv run pytest tests/test_module5.py`, then `uv run pytest`.
- [x] 10. File RC-10 as E013, run `approvals.py list`, then `decide` twice with the Approve link.
- [ ] 11. Run `uv run check.py` and the `POST /api/chat` test. (`check.py` passed 9/9; the chat question failed on Gemini's usage limit.)
- [x] 12. Write the test report in `guide-docs/build/test-report.md`, quoting real output.
