"""Module 4: extra tests for cases the locked file doesn't try. No key, files or database needed."""

from datetime import date

import pytest

from claim_rules import decide_claim

RULES = {"meal_limit": {"3": 2500.0}, "max_age_days": 30}
TODAY = date(2026, 12, 9)


def decide(amount=1200, expense_date="2026-12-07", earlier=()):
    claim = {"employee_id": "E012", "grade": "3", "vendor": "Cafe Aroma",
             "expense_date": expense_date, "amount": amount}
    return decide_claim(claim, RULES, list(earlier), TODAY)


@pytest.mark.parametrize("changes", [
    {"expense_date": "2026-12-15"},  # in the future
    {"expense_date": "07/12/2026"},  # not a date the desk can read
    {"amount": 0},
])
def test_anything_unclear_goes_to_the_manager(changes):
    result = decide(**changes)
    assert (result["decision"], result["decided_by"]) == ("manager_review", "")


def test_a_refused_earlier_claim_still_counts_as_a_duplicate():
    earlier = [{"vendor": "Cafe Aroma", "expense_date": "2026-12-07", "status": "refused"}]
    assert decide(earlier=earlier)["decided_by"] == "FIN-008"
