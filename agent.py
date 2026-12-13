"""Module 3b: the agent. The AI model decides which tool to call; the desk calls it; the model answers.

A LangGraph StateGraph with two nodes and one routing edge:

    start -> model --(asked for tools, and under MAX_AI_CALLS)--> tools -> model
                   \\--(answered, or at the limit)---------------> end

Nodes change the state by returning the new values. The edge only reads it.
"""

import time
from typing import TypedDict

from google.genai import types
from langgraph.graph import END, START, StateGraph
from mcp import ClientSession

import model_tools

MAX_AI_CALLS = 4  # a confused model must not loop and spend money
TOKEN_KEYS = ("input_tokens", "output_tokens", "total_tokens")


class AgentState(TypedDict):
    """The notes passed from node to node while one message is answered."""

    contents: list      # the conversation sent to Gemini
    tool_calls: list    # tools the latest reply asks for
    reply: str
    steps: list
    ai_calls: int
    input_tokens: int
    output_tokens: int
    total_tokens: int
    tool_results: list


async def answer(session: ClientSession, text: str, asker_id: str) -> dict:
    """Answer one message with a LangGraph StateGraph: a model step, a tool step, and a routing edge.

    Return a dict with:
    - reply: the model's final text ("" if it stopped at the limit without one);
    - steps: the "What I did" lines in the order they happened;
    - ai_calls, input_tokens, output_tokens, total_tokens: summed over the AI calls;
    - tool_results: a list of {"name": tool name, "data": what the tool returned}.
    """
    tools = await model_tools.list_tools(session)

    async def model_node(state: AgentState) -> dict:
        result = await model_tools.call_model(state["contents"], tools)
        number = state["ai_calls"] + 1
        update = {
            # Gemini's own reply goes back unchanged: it carries signatures the next call needs.
            "contents": state["contents"] + [result["content"]],
            "tool_calls": result["tool_calls"],
            # Text that comes with a tool request is not the answer yet.
            "reply": "" if result["tool_calls"] else result["text"],
            "steps": state["steps"] + [model_tools.ai_step(number, result)],
            "ai_calls": number,
        }
        for key in TOKEN_KEYS:
            update[key] = state[key] + result["usage_metadata"][key]
        return update

    async def tool_node(state: AgentState) -> dict:
        steps, tool_results = list(state["steps"]), list(state["tool_results"])
        replies = []
        for call in state["tool_calls"]:  # one at a time, so the steps keep their true order
            start = time.time()
            try:
                # asker_id comes from the desk, never from the model's arguments.
                result = await model_tools.call_tool(session, call.name, call.args or {}, asker_id)
                tool_results.append({"name": call.name, "data": result})
            except Exception as error:  # the model is told, and can recover within the limit
                result = error
            steps.append(model_tools.tool_step(call.name, result, round(time.time() - start, 2)))
            replies.append((call, result))
        return {
            "contents": state["contents"] + [model_tools.tool_reply(replies)],
            "tool_calls": [],
            "steps": steps,
            "tool_results": tool_results,
        }

    def next_step(state: AgentState) -> str:
        """The routing edge: it only chooses. LangGraph ignores any state changed here."""
        if state["tool_calls"] and state["ai_calls"] < MAX_AI_CALLS:
            return "tools"
        return END

    graph = StateGraph(AgentState)
    graph.add_node("model", model_node)
    graph.add_node("tools", tool_node)
    graph.add_edge(START, "model")
    graph.add_conditional_edges("model", next_step, ["tools", END])
    graph.add_edge("tools", "model")

    return await graph.compile().ainvoke({
        "contents": [types.Content(role="user", parts=[types.Part(text=text)])],
        "tool_calls": [],
        "reply": "",
        "steps": [],
        "ai_calls": 0,
        "input_tokens": 0,
        "output_tokens": 0,
        "total_tokens": 0,
        "tool_results": [],
    })
