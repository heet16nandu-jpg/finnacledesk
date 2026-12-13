# Module 4 requirements: deciding a claim in code

## Goal
`decide_claim()` in `claim_rules.py` decides a confirmed claim from the facts alone, so nothing written on a receipt can change the result.

## The three rules, checked in this order
All three are always checked and recorded with rule ID, name, what was compared, and passed or failed. "Locked" means `tests/test_module4.py`; "extra" means the new `tests/test_module4_extra.py`.

| # | Rule | Passes when | If it fails | Test |
|---|---|---|---|---|
| R1 | FIN-001 meal limit | The amount is above zero and at or under the grade's limit | Manager review | Locked; extra for zero |
| R2 | FIN-003 deadline | The expense is 0 to 30 days before the course date | 31 days or more: refused. Future or unreadable date: manager review | Locked; extra |
| R3 | FIN-008 duplicate | No earlier claim, whatever its status, has the same vendor and date | Refused | Locked; extra for a refused earlier claim |

Vendors match ignoring capitals and extra spaces. Dates are compared as dates.

## The result
1. Duplicate: **refused**, FIN-008 (even if also late).
2. Otherwise late: **refused**, FIN-003.
3. Otherwise all three pass: **approved**, AUTO-001.
4. Anything else: **manager review**, no rule named.

## Guardrails: what must never happen
| Never | How code enforces it |
|---|---|
| Money approved for something unclear (over the limit, unknown grade, bad date or amount) | "Approved" is returned only when all three checks passed |
| Receipt wording or an AI changes the decision | No AI call; the function receives no receipt text |
| The function reads outside information | No files, database or clock: everything arrives as arguments |

## Efficiency
The (vendor, date) set is built once, so each duplicate check is a single lookup.

## Scope
Only `claim_rules.py` and the extra test file change. The given `claim_decision.py` adds its own conditions for automatic approval (a meal, no order-giving text, at most ₹2,000).
