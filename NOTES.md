## Lab 9 — SOLID Principles and Restraint

### SOLID Principles Applied (Tasks 2–5)
- **Task 2 (Single Responsibility):** Extracted `to_csv(rows)` and `to_json(rows)` so format rendering is separated from report export and file writing.
- **Task 3 (Open/Closed):** Replaced `if/elif` format selection with the `FORMATTERS` dictionary and `render(rows, fmt)`.
- **Task 4 (Open/Closed):** Added `"text"` output by adding `to_text(rows)` and `"text": to_text` without modifying existing formatters.
- **Task 5 (Dependency Inversion):** Extracted `write_file(path, text)` and injected `write: Writer = write_file` into `export_report` so tests can use a fake writer without real files.

### Why No `Formatter` Base Class With Subclasses
Each formatter is a plain function mapping rows to a string, and `FORMATTERS` dispatches by format name directly. An abstract `Formatter` class with one subclass per format would add unneeded classes and boilerplate in Python.# Lab 10 notes
