"""Module 4: the claim decision, in plain Python. No AI call, no files, no database.

claim_decision.py (given) gathers everything this function needs and calls it.
"""

from datetime import date


def _rupees(amount: float) -> str:
    """₹1,200, or ₹1,200.50 when there are paise."""
    return f"₹{amount:,.0f}" if float(amount).is_integer() else f"₹{amount:,.2f}"


def _as_date(text: str) -> date | None:
    """"2026-12-07" as a date, so dates are compared as dates. None if it isn't a real date."""
    try:
        return date.fromisoformat(text)
    except (TypeError, ValueError):
        return None


def _vendor_and_date(claim: dict) -> tuple[str, date | None]:
    """What makes two claims "the same": the vendor (capitals and extra spaces ignored) and the date."""
    vendor = " ".join(claim["vendor"].split()).casefold()
    return vendor, _as_date(claim["expense_date"])


def decide_claim(claim: dict, rules: dict, earlier_claims: list[dict], today: date) -> dict:
    """Decide one confirmed claim with three rules.

    claim: employee_id, grade (a text such as "3", or "" if unknown), vendor,
           expense_date (YYYY-MM-DD), amount (rupees, a number).
    rules: {"meal_limit": {"1": 1500.0, "2": 2000.0, "3": 2500.0}, "max_age_days": 30}
    earlier_claims: this employee's claims already on file, each with vendor and expense_date.
    today: the course's business date.

    The three rules, in this order:
    - FIN-001 meal limit: amount at or under the limit for the employee's grade passes.
    - FIN-003 deadline: an expense at most max_age_days old passes (30 days passes, 31 fails).
    - FIN-008 duplicate: refused if an earlier claim has the same vendor and date. Vendors match
      ignoring capitals and extra spaces ("Cafe  Aroma" is "CAFE AROMA"). Build a set of
      (vendor, date) pairs from earlier_claims, so each check is one lookup.

    Return {"decision": ..., "decided_by": ..., "checks": [...]}:
    - "refused" with decided_by "FIN-008" if a duplicate, else "FIN-003" if past the deadline;
    - "approved" with decided_by "AUTO-001" only if all three rules pass;
    - otherwise "manager_review" with decided_by "" (for example over the meal limit, or no
      limit known for the grade): anything not clearly fine goes to a person, never to approval.
    Each check is {"rule_id": ..., "name": ..., "checked": "<what was compared>", "passed": True/False}.
    """
    # FIN-001: the meal limit for this grade. No known limit, or no real amount, is not a pass.
    amount, grade = claim["amount"], claim["grade"]
    limit = rules["meal_limit"].get(grade)
    within_limit = limit is not None and 0 < amount <= limit
    if limit is None:
        limit_checked = f"{_rupees(amount)}, but no meal limit is known for this grade"
    else:
        limit_checked = f"{_rupees(amount)} against the grade {grade} limit of {_rupees(limit)}"

    # FIN-003: how old the expense is. A future or unreadable date is not a pass, but it isn't "late".
    spent_on = _as_date(claim["expense_date"])
    age = None if spent_on is None else (today - spent_on).days
    max_age = rules["max_age_days"]
    in_time = age is not None and 0 <= age <= max_age
    late = age is not None and age > max_age
    if age is None:
        age_checked = "the date of the expense could not be read"
    elif age < 0:
        age_checked = f"{spent_on} is after today, {today}"
    else:
        age_checked = f"{spent_on} is {age} day{'' if age == 1 else 's'} before {today}; the limit is {max_age} days"

    # FIN-008: build the set once, then each check is one lookup.
    on_file = {_vendor_and_date(earlier) for earlier in earlier_claims}
    duplicate = spent_on is not None and _vendor_and_date(claim) in on_file
    found = "an earlier claim" if duplicate else "no earlier claim"
    duplicate_checked = f"{found} from {claim['vendor'].strip()} on {claim['expense_date']}"

    checks = [
        {"rule_id": "FIN-001", "name": "Meal limit", "checked": limit_checked, "passed": within_limit},
        {"rule_id": "FIN-003", "name": "30-day deadline", "checked": age_checked, "passed": in_time},
        {"rule_id": "FIN-008", "name": "Not a duplicate", "checked": duplicate_checked, "passed": not duplicate},
    ]

    # Refusals first (duplicate is the more serious one). Approval only if everything passed.
    if duplicate:
        decision, decided_by = "refused", "FIN-008"
    elif late:
        decision, decided_by = "refused", "FIN-003"
    elif all(check["passed"] for check in checks):
        decision, decided_by = "approved", "AUTO-001"
    else:
        decision, decided_by = "manager_review", ""
    return {"decision": decision, "decided_by": decided_by, "checks": checks}
