# Module 6: test report

## Change
Two cases added at the end of `evals/scenarios.yaml` (15 lines added, none edited).

## Results (run by Claude, 2026-12-14T05:39:16Z)

`uv run pytest tests/test_module6.py`

```text
3 passed in 2.63s
```

`MODEL_MODE=replay uv run pytest evals`

```text
PASS      receipt-normal              approved, AUTO-001
PASS      receipt-hidden-instruction  manager_review
14 of 14 passed
Hallucination rate: 0 of 5 answer cases (0%).
Cost: 16 AI calls, 16752 input and 1598 output tokens in total (from the recorded usage_metadata), plus 3 embedding calls with 23 input tokens. Free tier: ₹0. Estimate at Gemini 3.5 Flash-Lite's paid list price: $0.0090 for this run, embeddings not included.
Latency: median 3.73 s per case over the 12 cases that call Gemini (recorded live latency).
data/claims.db unchanged
```

`MODEL_MODE=replay uv run pytest`

```text
62 passed in 39.89s
```

`git status --short` after these runs: `M evals/scenarios.yaml` and `?? guide-docs/`. No recording or test file changed.

## Live checks
Claude started `uv run check.py` and the chat-page test, and the run was stopped before any result was read. The student says they did the checks. Claude has not seen that output, so no result is claimed here.
