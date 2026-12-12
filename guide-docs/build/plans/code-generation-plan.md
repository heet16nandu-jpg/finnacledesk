# Module 2 code generation plan

## Step 1: `split_into_rules()` in `build_index.py`

- [x] 1.1 Find every rule heading with the given `RULE_ID_PATTERN` (group 1 is the ID, group 2 the title).
- [x] 1.2 For each rule, take the text from the end of its heading to the next heading of any kind (a line starting with `#`), or to the end of the handbook. Trim the spaces at both ends.
- [x] 1.3 Return `rule_id`, `title`, `text` and `full_content = f"{rule_id} {title}\n\n{text}"`, in handbook order.

## Step 2: `search()` in `handbook_search.py`

- [x] 2.1 Open the index with the given `open_collection()`. Doing this first means a missing index fails before any Gemini call.
- [x] 2.2 Turn the question into a vector with the given `embed_question()`.
- [x] 2.3 Ask the collection's `query()` for the `TOP_K` closest passages. Chroma returns them closest first.
- [x] 2.4 For each, copy `rule_id`, `title`, `text` and `source`, and set `score` to 1 minus the cosine distance, kept from 0 to 1.

## Step 3: `found_rule_ids()` in `handbook_search.py`

- [x] 3.1 Collect the rule IDs in the search's passages.
- [x] 3.2 Read the IDs in the reply, left to right, with the given `RULE_ID` pattern.
- [x] 3.3 Keep only IDs that are in the passages, in the order the reply first names them, once each. Plain Python, no AI call.

## Step 4: `tests/test_module2_extra.py` (new)

- [x] 4.1 FIN-014 and AUTO-001 hold no section text, and AUTO-001 keeps its conditions.
- [x] 4.2 `found_rule_ids()` keeps the order of first mention, lists each ID once and ignores `fin-001`.

## Step 5: run and report

- [x] 5.1 `uv run pytest tests/test_module2.py`, then the new test file.
- [x] 5.2 `uv run build_index.py`, and check whether the saved handbook changed.
- [x] 5.3 `uv run ask.py` with the meal question and the FIN-099 question, as E012.
- [x] 5.4 `uv run check.py`.
- [x] 5.5 The meal question through `POST /api/chat`.
- [x] 5.6 Write the test report with the real output.
