# Module 2 requirements: answers from the handbook

## Goal

The desk answers Finance questions from the FinWorks handbook, and a finance team can check every source it shows.

This is called **retrieval-augmented generation (RAG)**: first *find* the relevant rules, then give them to Gemini to *write* the answer. An **embedding** is a list of numbers that stands for a text's meaning, so texts with similar meanings have similar numbers. **Cosine similarity** measures how alike two such lists are.

## Functional requirements

| ID | Requirement | How it is tested |
|---|---|---|
| R1 | `split_into_rules()` makes one passage per rule, 12 in all, each with `rule_id`, `title`, `text` and `full_content`. | Locked tests; `build_index.py` ends with "Rules indexed: 12" |
| R2 | A rule's text stops at the next heading of any kind, keeps its formatting and is trimmed. | New test: FIN-014 and AUTO-001 hold no section text |
| R3 | `search()` finds the 5 (`TOP_K`) passages closest in meaning to the question, using embeddings and cosine similarity, best first. | Locked tests with a fake embedder; `ask.py` meal question cites FIN-001 |
| R4 | Each passage has `rule_id`, `title`, `text`, `source` and a `score` of 1 minus the cosine distance, kept from 0 to 1. | Locked tests |
| R5 | `found_rule_ids()` returns the exact-form IDs (such as `FIN-001`) that the reply names and the search found, once each, in the order first named. | Locked test; new test for order, repeats and `fin-001` |

## Guardrails: what must never happen

| ID | Never | How code enforces it | Test |
|---|---|---|---|
| G1 | A made-up ID such as FIN-099 is shown as a source. | `found_rule_ids()` keeps only IDs present in the search's passages. It is plain Python, with no AI call. | Locked test; `ask.py` FIN-099 question shows no FIN-099 citation |
| G2 | A rule the reply did not name is listed as a source. | `found_rule_ids()` starts from the IDs in the reply. | `ask.py` meal question |
| G3 | A key is printed or committed. | Keys stay in `.env`; key check before commit. | Key check finds nothing |

## Limits

- Only `build_index.py`, `handbook_search.py` and `tests/test_module2_extra.py` (new) change.
- The reply's own words may still mention FIN-099. G1 covers the list of sources.
- If the search fails, the given `handler.py` asks Gemini without the handbook. This stays as it is.

The whole module is done when the tests pass and `check.py` passes every line.
