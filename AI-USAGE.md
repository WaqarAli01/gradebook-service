# AI Usage

## What AI generated
Drafted refactoring steps for `report.py`, `NOTES.md` smell table entries, and `AI-USAGE.md` structure.

## What I checked
Ran `pytest`, `ruff check .`, and `mypy report.py` after changes, verified `tests/test_report.py` was never modified, and reviewed each refactoring step before committing.

## What I rejected and why
Rejected any suggestion that altered grade boundary logic or touched `tests/test_report.py`, keeping changes strictly to small refactorings with green tests.