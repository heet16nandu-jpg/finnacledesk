# Audit trail: Module 3a (the claims tool)

## Start, 2026-12-13T05:13:15Z
**Student said:**

```text
<role>
Act as a careful Python engineer pairing with me. I am a student learning how AI agents use tools, so explain your choices in plain words as you go.
</role>

<context>
FinnacleDesk is a Finance help desk that runs on my laptop. Its chat page sends every message to `handle(message, asker)` in `handler.py`. Modules 1 and 2 already work: the desk answers Finance rule questions from the handbook and cites the rule ID.

In this module the desk gets its first tool for private data: an employee's own expense claims. A bank or a finance team cares about one thing above all here: an employee must never see someone else's claims, however the question is worded. That is why the tool must learn who is asking from the system, never from the AI model, which only writes the tool's arguments.

This is part 3a. Part 3b, later, builds the agent that decides when to call this tool. Until then the chat page can't use this tool, so check it with the commands in the success criteria, not in the chat page.
</context>

<given>
These files are given and already work. Read them before you plan, and use them as they are:
- `finnacle_mcp_server/server.py`: an MCP server built with FastMCP. Its `search_handbook` tool is the pattern to follow: how a tool is declared, how its description is written, and how it reads who is asking.
- `mcp_runtime.py`: opens a fresh connection to the MCP server for each message and passes who is asking in the request's `_meta`. You don't need to change it.
- `tests/test_module3a.py`: the tests your work must pass. They are locked: don't change them. If you want an extra test, add it in a new file.
- `data/expense_claims.csv` and `data/employees.csv`: synthetic claims and staff.
</given>

<task>
Add one tool to `finnacle_mcp_server/server.py`: `get_my_expense_claims`. It returns the claims of the employee who is asking, newest first, as JSON.
</task>

<rules>
- Read the asker inside the tool with `getattr(ctx.request_context.meta, "asker_id", None)`. The meta is an object, not a dictionary. If there is no asker, raise an error that says so.
- Give the tool no inputs at all, so the model has no way to name an employee. Check that with a Pydantic model that accepts no fields.
- Write the tool's description for the AI model: what it returns, each field and its format (dates as YYYY-MM-DD, amounts in rupees), and that it takes no input.
- Log to standard error only. The MCP server talks to the desk over standard output, so a single print breaks the connection.
- Use the library versions already pinned in `pyproject.toml`: `mcp` 1.30.0. If you think a version is wrong, check PyPI rather than your memory, because these versions are newer than most training data.
</rules>

<success_criteria>
The module is done when all of these are true, each shown with real output you have just printed:
1. `uv run pytest tests/test_module3a.py` passes.
2. `uv run tools_check.py --as E017` lists EXP-0033 and no claim of any other employee.
3. `uv run tools_check.py --as E012` lists only E012's claims.
4. `uv run check.py` passes every line.
</success_criteria>

<how_we_work>
Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, the tool; suggest anything more at the end in one line instead of building it.
</how_we_work>
```

**Done:** Read the steering file, the given server, runtime, tests, data and the Module 3a checklist. Ran the tests before any change: 7 failed. Created this file and `guide-state.md`. No application code changed.
**Decision:** Waiting for the student to say go on to Requirements.

## Requirements (questions), 2026-12-13T05:17:23Z
**Student said:** "yes"
**Done:** Checked how mcp 1.30.0 treats an undeclared input (it drops it). Wrote four questions and nine assumptions to guide-docs/discover/requirements/requirement-verification-questions.md.
**Decision:** Start stage accepted. Waiting for the student's answers.

## Requirements (answers), 2026-12-13T05:19:24Z
**Student said:** "add the correct answers to this requirement verification questions md, make sure to not just go with the recommended but actually think about the use cases"
**Done:** At the student's request, filled in the four answers with reasons, after reading the handbook's claim rules: 1 A, 2 B (changed from the recommended A), 3 A, 4 A.
**Decision:** Answers proposed by the assistant; waiting for the student to confirm or change them.

## Requirements, 2026-12-13T05:19:57Z
**Student said:** "go on"
**Done:** Wrote guide-docs/discover/requirements/requirements.md and checked it against the checklist.
**Decision:** The four answers accepted (1 A, 2 B, 3 A, 4 A). Waiting for approval of the requirements.

## Execution plan, 2026-12-13T05:20:26Z
**Student said:** "approve and next"
**Done:** Wrote guide-docs/discover/plans/execution-plan.md and checked it against the checklist.
**Decision:** Requirements approved. Waiting for approval of the execution plan.

## Code generation plan, 2026-12-13T05:20:49Z
**Student said:** "approve and next"
**Done:** Wrote guide-docs/build/plans/code-generation-plan.md and checked it against the checklist.
**Decision:** Execution plan approved. Waiting for approval of the code generation plan.

## Code and test run (start), 2026-12-13T05:21:24Z
**Student said:** "approve and next"
**Done:** Started writing the code from the approved plan.
**Decision:** Code generation plan approved.

## Code and test run (result), 2026-12-13T05:23:39Z
**Student said:** "approve and next" (the same message as the entry above)
**Done:** Added get_my_expense_claims and tests/test_module3a_extra.py. Locked tests 7 passed; extra tests 2 passed; tools_check shows only own claims for E017 and E012; check.py 8/8; chat route answers with FIN-001. Wrote guide-docs/build/test-report.md.
**Decision:** Waiting for the student to do the done checks and approve.

## Finish, 2026-12-13T05:38:24Z
**Student said:**

```text
Please make sure guide-docs/guide-state.md and audit.md are up to date. Then run git add -A and check the staged files for keys with this one command, which prints file names only: git grep --cached -lE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_". Never open or search .env. If the command lists no files, show me the staged files, then commit with the message "Module 3a: the claims tool".
```

**Done:** Brought guide-state.md and audit.md up to date. The key check on the staged files and the commit follow this entry.
**Decision:** Code and test run accepted; the student asked for the commit.
