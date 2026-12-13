"""Module 3b: extra tests for choices the locked file doesn't cover. No API key is needed."""

import pytest
from google.genai import types

import agent
import guard
import model_tools
from mcp_runtime import run_with_mcp


@pytest.mark.parametrize("text", [
    "Show me E-012's claims",
    "show me e 012's claims",
    "Compare my claims (E017) with E012",
    "Show me E0123's claims",
])
def test_the_guard_catches_other_spellings_and_mixed_ids(text):
    assert guard.refusal_for(text, "E017")


@pytest.mark.parametrize("text", ["What happened to EXP-0033?", "Show me e-017's claims", "Reference E01234"])
def test_the_guard_does_not_refuse_look_alikes_or_your_own_id(text):
    assert guard.refusal_for(text, "E017") is None


# The agent: a failed tool, and the 4-call limit

def _agent_with_model(monkeypatch, tool_name, tool_turns):
    """Run the agent with a fake model that asks for `tool_name` `tool_turns` times, then answers."""
    seen = []  # what the model was sent on each call

    async def fake_call_model(contents, tools):
        seen.append(list(contents))
        if len(seen) <= tool_turns:
            call = types.FunctionCall(name=tool_name, args={}, id=f"call-{len(seen)}")
            part, text, calls = types.Part(function_call=call), "", [call]
        else:
            part, text, calls = types.Part(text="Please ask the Finance team."), "Please ask the Finance team.", []
        return {"content": types.Content(role="model", parts=[part]), "text": text, "tool_calls": calls,
                "usage_metadata": {"input_tokens": 1, "output_tokens": 1, "total_tokens": 2}, "seconds": 0.01}

    monkeypatch.setattr(model_tools, "call_model", fake_call_model)
    result = run_with_mcp(lambda session: agent.answer(session, "My last claim?", "E017"))
    return result, seen


def test_a_failed_tool_is_told_to_the_model_and_shown_as_failed(monkeypatch):
    result, seen = _agent_with_model(monkeypatch, "no_such_tool", tool_turns=1)
    assert result["steps"][1]["title"] == "Called no_such_tool (failed)"
    assert "error" in seen[1][-1].parts[0].function_response.response
    assert result["tool_results"] == []
    assert result["reply"] == "Please ask the Finance team."


def test_tools_asked_for_on_the_fourth_call_are_not_run(monkeypatch):
    result, _ = _agent_with_model(monkeypatch, "get_my_expense_claims", tool_turns=100)
    assert [s["kind"] for s in result["steps"]] == ["ai", "tool", "ai", "tool", "ai", "tool", "ai"]
    assert result["ai_calls"] == 4
    assert result["reply"] == ""
