## Lab 9

### What AI generated
Generated refactoring steps for `export.py`, `NOTES.md` entries, and unit/fake-writer test cases in `tests/test_export.py`.

### What I checked
Ran `pytest -q`, `ruff check .`, and `mypy export.py tests` after steps, verified `git diff --stat export.py` in Task 4 had insertions only, and kept the first three tests in `tests/test_export.py` unchanged.

### What I rejected and why
Rejected adding abstract base classes or extra wrapper layers with a single implementation, keeping `export.py` focused on plain functions and a formatter dictionary.