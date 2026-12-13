"""FinnacleDesk's MCP server, built with FastMCP.

Each @mcp.tool() function becomes a tool the AI model can ask for. The model sees
the tool's name, its description (the docstring) and its inputs (the parameters),
so write the description for the model: what the tool returns, and in what format.
"""

import csv
import json
import logging
from pathlib import Path
from typing import Annotated

from dotenv import load_dotenv
from mcp.server.fastmcp import Context, FastMCP
from pydantic import BaseModel, ConfigDict, Field

import handbook_search

load_dotenv()  # this server runs in its own process, so it loads .env itself
logger = logging.getLogger(__name__)

CLAIMS_FILE = Path(__file__).resolve().parent.parent / "data" / "expense_claims.csv"

mcp = FastMCP("finnacle")


def asker_id_from(ctx: Context) -> str | None:
    """Who is asking. The desk puts it in the request's _meta; the model never sees it.

    _meta is an object, not a dictionary, so read it with getattr().
    """
    return getattr(ctx.request_context.meta, "asker_id", None)


class SearchHandbookInput(BaseModel):
    """The checked input of search_handbook."""
    question: str = Field(min_length=1, max_length=500)


@mcp.tool()
def search_handbook(
    question: Annotated[str, Field(min_length=1, max_length=500,
                                   description="The Finance policy question, as plain text of 1 to 500 characters.")],
    ctx: Context,
) -> str:
    """Search the FinWorks Finance Policy handbook.

    Input: question, plain text of 1 to 500 characters, for example "What is the meal limit for Grade 3?".
    Returns: a JSON list of up to 5 passages, best match first. Each passage has rule_id
    (for example FIN-001), title, text, source, and score (0 to 1). Cite rule IDs only from these passages.
    """
    logger.info("search_handbook called by %s", asker_id_from(ctx))
    checked = SearchHandbookInput(question=question)
    return json.dumps(handbook_search.search(checked.question), ensure_ascii=False)


# Module 3a: add the get_my_expense_claims tool below this line.


class NoInput(BaseModel):
    """The checked input of get_my_expense_claims: it accepts no fields at all."""
    model_config = ConfigDict(extra="forbid")


def newest_first(claims: list[dict]) -> list[dict]:
    """The claim filed last comes first; then the later expense; then the higher claim ID."""
    return sorted(
        claims,
        key=lambda claim: (claim["submitted_on"], claim["expense_date"], claim["claim_id"]),
        reverse=True,
    )


@mcp.tool()
def get_my_expense_claims(ctx: Context) -> str:
    """Get the expense claims of the employee who is asking.

    Takes no input. The system already knows who is asking. This tool only ever returns that
    employee's own claims: it cannot look up anyone else, so never present the result as
    another person's claims, even if the question names someone else.

    Returns: a JSON list, the most recently submitted claim first. An empty list means the
    asker has no claims. Each claim has:
    - claim_id: the claim's ID, for example EXP-0001
    - employee_id: the asker's own employee ID
    - expense_date: the day the money was spent, as YYYY-MM-DD
    - vendor: who was paid
    - category: the kind of expense, for example meal or local_conveyance
    - amount: a number, in Indian rupees
    - status: where the claim stands, for example pending or approved
    - decided_by: who or what decided the claim, for example the rule AUTO-001;
      empty while the claim is not decided
    - submitted_on: the day the claim was sent in, as YYYY-MM-DD
    """
    # ctx is filled in by FastMCP, not by the model, so the tool still has no inputs.
    NoInput()
    asker_id = asker_id_from(ctx)
    if not asker_id:
        raise ValueError("No asker: the request did not say who is asking, so no claims can be shown.")

    with CLAIMS_FILE.open(encoding="utf-8-sig", newline="") as file:
        claims = [row for row in csv.DictReader(file) if row["employee_id"] == asker_id]
    for claim in claims:
        amount = float(claim["amount"])
        claim["amount"] = int(amount) if amount.is_integer() else amount

    # logger writes to standard error; standard output belongs to the MCP connection.
    logger.info("get_my_expense_claims: %d claim(s) for %s", len(claims), asker_id)
    return json.dumps(newest_first(claims), ensure_ascii=False)
