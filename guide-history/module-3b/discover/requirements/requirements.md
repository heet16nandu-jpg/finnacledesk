# Module 3b requirements: the guard and the agent

## Goal
The desk answers by letting the AI model choose a tool, running it, and replying from the result, without exposing other employees' claims or looping.

## Requirements, each with its test
"Locked" means `tests/test_module3b.py`; "extra" means the new `tests/test_module3b_extra.py`.

| # | The system must | Test |
|---|---|---|
| R1 | Refuse a message naming another employee's staff ID (E012, e012, E-012, E 012) | Locked; extra for the spaced forms |
| R2 | Let through a message with no staff ID, or only the asker's own; claim numbers such as EXP-0033 are not staff IDs | Locked; extra |
| R3 | Let the model call tools and answer from the results | Locked; `ask.py`: FIN-001 for E012's meal limit, only EXP-0033 for E017's last claim |
| R4 | Return the steps in order: each AI call and each tool call | Locked |
| R5 | Add up AI calls and tokens | Locked |
| R6 | Give a failed tool's error to the model and show the step as "(failed)" | Extra |
| R7 | Work for two chat-page messages in a row | Locked |

## Guardrails: what must never happen
| Never | How code enforces it |
|---|---|
| A named staff ID of someone else reaches the model | `handler.py` runs the guard first; a refusal ends there, with no AI call or tool call (locked test) |
| More than 4 AI calls for one message | The agent counts calls; the routing edge ends at 4. Tools requested by the 4th reply are not run, and the desk's Finance team message is shown (locked; extra) |
| The model chooses whose claims to read | The asker's ID comes from the desk, never from the model |

The refusal reads: **"Another employee's records"**, "I can only look up your own claims. Please ask the Finance team about anyone else."

## Efficiency
A refused message costs nothing. The tool list is fetched once per message. Tools run one at a time, which keeps the steps in true order; the server runs them one at a time anyway.

## Limits and scope
The guard does not recognise names ("Rohan's claims"). The claims tool still returns only the asker's own.

Only `guard.py`, `agent.py` and the extra test file change. No memory, questions back or allow-list. `langgraph` stays 1.2.16.

## Change after Finish
To match the course's done checks, the refusal now reads **"Only your own claims"**, "You can only see your own expense claims. Other employees' claims are private." A staff ID is E followed by three **or four** digits. This replaces the wording above.
