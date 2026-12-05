# AI Usage

## What AI generated
Generated step-by-step guidance for the `GET /report` characterization test, `rg` caller scan, `NOTES.md` dependency table, and the `pct(state, sid)` seam refactoring across `gradebook.py` and the test suite.

## What I checked
Inspected `gradebook.py`, `tests/test_http.py`, `tests/test_pct.py`, and `tests/test_properties.py`, ran `pytest -q`, `ruff check .`, and `mypy gradebook.py` after changes, and confirmed all `pct(` call sites pass `state` explicitly.

## What I rejected and why
Kept the existing `pct()` calculation, `"0"` return value on zero total weight, and `/report` response format unchanged rather than mixing behavior changes into the seam refactoring.