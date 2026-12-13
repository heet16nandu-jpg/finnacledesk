# Module 3a code generation plan

## `finnacle_mcp_server/server.py`

- [x] 1. Add the imports: `csv`, `Path` and Pydantic's `ConfigDict`. Note where the claims file is: `data/expense_claims.csv`, found from the server's own folder, so it works from any starting folder.
- [x] 2. Add `NoInput`, a Pydantic model with no fields and `extra="forbid"` (it accepts nothing).
- [x] 3. Add `newest_first(claims)`: sort by `submitted_on`, then `expense_date`, then `claim_id`, highest first.
- [x] 4. Add `get_my_expense_claims(ctx: Context)`. `ctx` is filled in by FastMCP, so the model sees no inputs. In order, it:
  - checks the empty input with `NoInput()`;
  - reads the asker with `asker_id_from(ctx)`, the existing helper, which is `getattr(ctx.request_context.meta, "asker_id", None)`;
  - raises an error saying "no asker" if it is missing or empty, before opening the file;
  - reads the claims file and keeps only rows whose `employee_id` equals the asker;
  - turns `amount` into a number, sorts the rows and returns them as JSON.
- [x] 5. Write the description for the model: it returns a JSON list of the asker's own claims only, newest first; it takes no input and cannot look up anyone else; each field and its format (`claim_id`, `employee_id`, `expense_date` YYYY-MM-DD, `vendor`, `category`, `amount` in rupees, `status`, `decided_by` empty while pending, `submitted_on` YYYY-MM-DD).
- [x] 6. Log the asker and the number of claims with `logger.info`, which goes to standard error. No `print`.

## `tests/test_module3a_extra.py` (new)

- [x] 7. Ordering test with made-up claims.
- [x] 8. Privacy test: call as E017 while sending `employee_id: E012`; only EXP-0033 comes back.

## Test run

- [x] 9. `uv run pytest tests/test_module3a.py`, then the extra tests.
- [x] 10. `uv run tools_check.py --as E017` and `--as E012`.
- [x] 11. `uv run check.py`, and one message through `POST /api/chat`.
- [x] 12. Write `guide-docs/build/test-report.md` with the real output.

`pyproject.toml` and `uv.lock` are not touched, so `mcp` stays at 1.30.0.
