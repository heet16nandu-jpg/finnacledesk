# Module 5 requirements: signed links and "first click wins"

## Goal
The manager decides a waiting claim by a link that cannot be forged or altered, and only the first decision counts. The work is four functions in `links.py`.

## Requirements and their tests

| # | Requirement | Test |
|---|---|---|
| R1 | A token is `claim_id.decision.expiry.signature`, and the signature is HMAC-SHA256 (64 hex characters) over the first three parts, made with the secret key. | Locked tests: signature and good link |
| R2 | A token with any changed character, the wrong form, or another key is invalid; a token at or after its expiry is expired. | Locked tests: changed, other key, badly formed, expired |
| R3 | The manager's decision is recorded only if the claim is still waiting; a second click changes nothing. | Locked tests: first click, second click, not waiting |
| R4 | Two clicks at the same moment record exactly one decision. | `tests/test_module5_extra.py` |

A claim ID is `EXP-` and one or more digits. The form check is exact: a capital letter in the signature or an extra line is invalid (extra test). `make_token()` signs what it is given.

## What must never happen, and how code prevents it

| Never | Prevented by |
|---|---|
| A forged or altered link is accepted | The signature is recalculated from the received text and compared |
| Timing reveals part of a signature | `hmac.compare_digest`, never `==` |
| An altered link's claim or decision is trusted | The signature is checked before the expiry; invalid returns empty text |
| A second decision overwrites the first | One `UPDATE ... WHERE claim_id = ? AND status = 'manager_review'`; its row count says who was first |
| A half-saved decision | `record_decision()` does not commit; `approvals.py` owns the transaction |
| The key leaks | `links.py` receives it as an argument and never prints or logs it |

## Final checks
`uv run pytest` passes, `approvals.py list` and `decide` behave as your prompt describes (after filing RC-10), and `uv run check.py` passes every line.

## Out of scope
Changes to any given file or the locked test.
