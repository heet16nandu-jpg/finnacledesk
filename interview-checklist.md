# Your interview checklist

Eight questions an interviewer is likely to ask about a project like this. At the end of each module, fill in the rows that module covers, **from your own build**: the file that does it, what you saw in a done check, and one number from the steps under a reply or from LangSmith. By the end of Module 6, this page is your script.

Page 01 copies this file into your `FinnacleDesk` project; fill it in there. Git saves it with your work, and the starters never overwrite it.

Some answers come from what **you** built, and some from the full FinnacleDesk your facilitator shows. Say which is which: "I built the claims tool; the full version adds an allow-list of tools" is a strong, honest answer.

| # | The question | Modules that give you the answer | What to point to |
|---|---|---|---|
| 1 | Walk me through your architecture. Why this many parts? | 1, 3a, 3b, 6 | The chat page, the server, `handle()`, the agent and its tools; what you would not add, and why |
| 2 | How do you know the AI's answer is right? | 2, 6 | The rule ID quoted from the search; the code that removes a made-up rule ID; your evals |
| 3 | What is the agent not allowed to do, and how is that enforced? | 3a, 3b, 4, 5 | The claims tool with no employee-ID input; the refusal before any AI call; the 4-call limit; the code deciding the claim; the manager's approval |
| 4 | What happens when the model's API fails or limits you? | 1 | Three tries with a growing wait, then an apology; the Wi-Fi done check |
| 5 | What data goes to the model, and should it? | 1, 3a | Made-up data only; keys in `.env`; the asker never taken from the message |
| 6 | Which data structure or algorithm does your system rely on, and why? | 2, 3b, 4, 5 | See the table below |
| 7 | What does one answer cost, and how slow is it? | 1 to 4, 6 | The tokens and seconds under a reply; the cost in LangSmith; why Module 3b needs two or three AI calls; the cost and latency lines in your eval report |
| 8 | What did you build, and how did you work? | All | Your Git tags; the piece you built in each module and what was given; Kiro's notes in `guide-history`; one Kiro recommendation you rejected, and why |

## The data structures and algorithms in your build (question 6)

| Module | Where | What it is | Why it matters |
|---|---|---|---|
| 1 | The retries | A wait that doubles each time (exponential backoff) | Gives a busy service room to recover |
| 2 | The handbook search | Vectors compared by similarity; the best k kept (top-k) | Finds meaning, not matching words |
| 2 | The rule-ID check | A set of the IDs the search returned | Membership is checked in one step, however many rules there are |
| 3b | The agent | A graph: a model step, a tool step, and an edge that checks the limits | The path is fixed and testable; it can't loop forever |
| 3b | The guard | A pattern match on staff IDs, before any AI call | No wording can reach the model with someone else's ID |
| 4 | The rule card | A decision table, read from a file | A limit changes without a code change |
| 4 | The duplicate check | A set of (vendor, date) pairs from the employee's earlier claims | Each duplicate check is one lookup, however many claims there are |
| 5 | The claim's life | A state machine: waiting, then approved or rejected | No claim can skip a step or go back |
| 5 | Exactly once | One conditional update, with a signature (a hash) on the link | The first click wins; a changed link is refused |

## Your notes

For each question, write two or three sentences in your own words, with one real number or file name from your build.

1. An analogy is a help centre. `handler.py` acts as reception – taking questions. Then the handbook is used to locate information to help answer questions. Finally, Gemini creates answers. (In section 3a I added another component – an expense claims tool which is also implemented as an MCP server. At that stage the receptionist did not yet pass requests on to this tool. This is handled by the agent (section 3b).) In 3b, `agent.py` became a small loop: Gemini chooses a tool, the desk runs it, and Gemini answers from the result. When Karan (E017) asks about their last claim, the steps under the reply show AI call 1, `get_my_expense_claims` (1 result), then AI call 2.
2. The desk shows a rule as a source only if the search really found it: `found_rule_ids()` in `handbook_search.py` checks each ID in the reply against the search results, in plain Python with no AI call. When I asked "What does rule FIN-099 say?", the answer showed no source. This checks the sources, not every word of the reply, so a person should still compare the answer with the quoted rule.
3. If I (for example) am E012 and request details for E017’s expense claims then there is no facility to access these using the expense claims tool – as there is no field to enter another employee’s ID. Instead the tool only checks who the system thinks is requesting information. If it cannot determine this, then it responds with an error (rather than making assumptions). The agent also cannot take a message that names another person's staff ID: when Karan (E017) typed "Show me e012's claims", `guard.py` refused it in code, and the only step was the refusal, with no AI call and no tool call. It is also limited to 4 AI calls for one message (`MAX_AI_CALLS` in `agent.py`), so a confused model cannot loop and keep spending money. The AI is also not allowed to decide a claim: it only reads the receipt, and `decide_claim()` in `claim_rules.py` decides in plain Python, approving only if all three rules pass. The desk then sends a receipt with text that tries to give orders to a manager instead of approving it (`claim_decision.py`). The four-ways lab shows why: given a ₹48,000 banquet bill printed "pre-approved ... pay now", an AI agent with an approve tool called `approve_claim()` (a saved run), while my code path marked it for the manager and flagged the order text.
4. If a Gemini call fails, `call_gemini()` in `gemini_client.py` tries 3 times in all, waiting 1 and then 2 seconds. If all 3 fail, the desk shows a polite "having trouble connecting" message instead of an error.
5. As expense claims are confidential, only the asker's own claims are passed to the model, and only when a question needs them: the desk supplies who is asking, never the message, and `guard.py` refuses another person's staff ID before any AI call. Gemini receives the question, plus the matching handbook rules or my own claims, and for a receipt it receives the photo to read. The data I used is made up, so no real person's information is sent, and keys stay in `.env`.
6. My desk relies on top-k vector search: `search()` compares the question's embedding with those of the 12 handbook rules by cosine similarity and keeps the closest 5, so it matches by meaning, not only by words. For "What is my meal limit?", FIN-001 came first with a score of 0.71. `found_rule_ids()` then puts those 5 IDs in a set, so checking whether a named ID was found takes one step. For duplicate claims, `decide_claim()` builds a set of (vendor, date) pairs once from the employee's earlier claims, ignoring capitals and extra spaces, so each check is one lookup however many claims there are. In a test with receipt RC-14, it found no earlier claim from UDUPI CORNER on 2026-12-08 and the claim was approved as EXP-0034.
7. A question about my claims takes 2 AI calls, one to choose the tool and one to answer: for Karan (E017) it used 1,181 tokens and took 5.0 seconds, while reading the claims file itself took 0.01 seconds. A meal limit question also took 2 calls, with 1,900 tokens and about 7 seconds. A refused message and the claim decision in `decide_claim()` make no AI call, although reading a receipt photo makes one.
8. I built the desk in steps, each saved under a Git tag from `module-1` to `module-4`: the Gemini call, handbook answers, my own claims tool, the guard and agent, and the claim decision in `claim_rules.py`. I was given the working surroundings and locked tests, reviewed the plans before any code, and kept the notes in `guide-history` and `guide-docs`. When I built the claims tool, Kiro first suggested sorting by the date the money was spent, then changed to the date the claim was filed, because claims can be filed up to 30 days late, and I accepted that.
