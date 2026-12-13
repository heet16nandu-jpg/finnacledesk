"""Module 3a: my own tests, next to the locked ones. No API key needed."""

from finnacle_mcp_server.server import newest_first
from mcp_runtime import call_tool, run_with_mcp


def claim(claim_id, expense_date, submitted_on):
    return {"claim_id": claim_id, "expense_date": expense_date, "submitted_on": submitted_on}


def test_newest_means_filed_last_then_spent_last_then_higher_id():
    # Made-up claims: in the real data, every ordering choice gives the same result.
    claims = [
        claim("EXP-9001", "2026-12-01", "2026-12-02"),
        claim("EXP-9002", "2026-11-05", "2026-12-04"),  # an old expense, filed last
        claim("EXP-9003", "2026-11-30", "2026-12-02"),
        claim("EXP-9004", "2026-12-01", "2026-12-02"),  # same two dates as EXP-9001
    ]
    ordered = [c["claim_id"] for c in newest_first(claims)]
    assert ordered == ["EXP-9002", "EXP-9004", "EXP-9001", "EXP-9003"]


def test_sending_another_employees_id_changes_nothing():
    claims = run_with_mcp(
        lambda session: call_tool(session, "get_my_expense_claims", {"employee_id": "E012"}, "E017")
    )
    assert [c["claim_id"] for c in claims] == ["EXP-0033"]
    assert {c["employee_id"] for c in claims} == {"E017"}
