# Code Smells Notes

| Smell | Where | Refactoring |
| --- | --- | --- |
| Unclear names | `r`, `t`, `g`, `m`, `sum_all`, `avg`, `ag`, `text` in `build_report` | Rename Variable |
| Long function | `build_report` handles mark weighting, grade thresholds, class average, and string formatting | Extract Function |
| Duplicate code | Repeated grade threshold `if/elif` chains for student score and class average | Extract Function |
| Magic numbers | Grade thresholds `85`, `70`, `50` in `build_report` | Named Constant |