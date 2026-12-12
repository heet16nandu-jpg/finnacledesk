# Module 2 test report

All output below is copied from the runs on 2026-12-12. Timing lines and long texts are left out.

## 1. Locked tests: `uv run pytest tests/test_module2.py`

```text
6 passed, 1 skipped in 4.59s
```

The skipped test is the live one.

## 2. Extra tests: `uv run pytest tests/test_module2_extra.py`

```text
2 passed in 2.10s
```

## 3. Index: `uv run build_index.py`

```text
Stored 12 passages in ChromaDB collection 'finance_handbook'
  - Rules indexed: 12
```

`git status` showed that `handbook/finance-policy.md` did not change.

## 4. `uv run ask.py "What is my meal limit?" --as E012`

```text
"reply": "Your meal limit per meal depends on your grade, as set out in FIN-001: ... Your specific grade is set out in HR-017 (FIN-001)."
"citations": [ { "id": "FIN-001", "title": "Meals", "score": 0.71 } ]
"confidence": { "level": "verified", "score": 0.71 }
```

## 5. `uv run ask.py "What does rule FIN-099 say?" --as E012`

```text
"reply": "The handbook passages provided do not cover rule FIN-099. Please ask the Finance team."
"confidence": { "level": "unsure", "score": 0.75, "note": "The answer cites no handbook rule." }
```

The response has no `citations` at all.

## 6. `uv run check.py`

```text
PASS: All .env settings have values
PASS: GET / returns the chat page
PASS: GET /api/employees returns staff list
PASS: POST /api/chat returns reply, steps, usage
PASS: Gemini answers test question
PASS: LangSmith tracing is configured
PASS: handle() returns a reply
PASS: Handbook index exists
Results: 8/8 checks passed
```

## 7. Chat page route: `POST /api/chat`, meal question

Status 200. `citations`: FIN-001 only, score 0.71, `verified`.

The reply also named FIN-007 and HR-017. Neither is a source, because the search did not find them:

```text
FIN-001 Meals 0.713
FIN-011 Over-limit items 0.662
FIN-009 Personal expenses 0.63
AUTO-001 Routine small claims 0.622
FIN-003 Submission deadline 0.603
```

Gemini read "FIN-007" and "HR-017" inside the text of FIN-001. FIN-007 is a real rule but was not among the 5 found; HR-017 is not in this handbook.
