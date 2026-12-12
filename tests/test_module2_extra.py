"""Extra Module 2 tests for two choices the locked tests don't check. No API key is needed."""

from pathlib import Path

import build_index
import handbook_search

HANDBOOK = Path(__file__).parent.parent / "handbook" / "finance-policy.md"


def test_a_rule_stops_before_a_section_heading():
    text = build_index.clean_markdown(HANDBOOK.read_text(encoding="utf-8"))
    rules = {rule["rule_id"]: rule["text"] for rule in build_index.split_into_rules(text)}
    assert "Who approves a claim" not in rules["FIN-014"]
    assert "How to claim" not in rules["AUTO-001"]
    assert "AUTO-001 conditions" in rules["AUTO-001"], "A bold line is not a heading, so it stays in the rule."


def test_ids_keep_first_named_order_once_each_and_exact_spelling():
    passages = [{"rule_id": "FIN-001"}, {"rule_id": "FIN-003"}, {"rule_id": "FIN-004"}]
    reply = "FIN-003 applies, then FIN-001. FIN-003 again, and fin-004."
    assert handbook_search.found_rule_ids(reply, passages) == ["FIN-003", "FIN-001"]
