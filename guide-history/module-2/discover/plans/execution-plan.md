# Module 2 execution plan

One unit of work: the three functions, plus one small test file.

## Files, in order

| Order | File | Change | Why this order |
|---|---|---|---|
| 1 | `build_index.py` | Fill `split_into_rules()` only | The index needs the rules first |
| 2 | `handbook_search.py` | Fill `search()` | It searches the index made from those rules |
| 3 | `handbook_search.py` | Fill `found_rule_ids()` | It filters what the search found |
| 4 | `tests/test_module2_extra.py` | New file | It checks your answers to Questions 1 and 2 |

## Tests and checks

1. `uv run pytest tests/test_module2.py`: the locked tests (the live test is skipped).
2. `uv run pytest tests/test_module2_extra.py`, with no key needed:
   - FIN-014 and AUTO-001 hold no section text.
   - `found_rule_ids()` keeps the order of first mention, lists each ID once and ignores `fin-001`.
3. `uv run build_index.py`: ends with "Rules indexed: 12".
4. `uv run ask.py` with the meal question and the FIN-099 question, as E012.
5. `uv run check.py`: every line passes.
6. The chat page's route, `POST /api/chat`, with the meal question.

## What I will not do

- Only `build_index.py` (`split_into_rules()`) and `handbook_search.py` (`search()`, `found_rule_ids()`) change, plus my own test file.
- The given parts stay as they are: the download, the embedding and storing in `build_index.py`, `open_collection()` and `embed_question()` in `handbook_search.py`, `handler.py`, `main.py`, `ui/`, and the locked test file `tests/test_module2.py`.
- No new library and no version change (`chromadb` stays at 1.5.9).
- `.env` is never opened or printed.
