def top_student(marks: dict[str, float]) -> str:
    """Return the name of the student with the highest percentage."""
    if not marks:
        raise ValueError("marks must not be empty")
    best_name = ""
    best_score: float | None = None
    for name, percentage in marks.items():
        if best_score is None or percentage > best_score:
            best_name = name
            best_score = percentage
    return best_name


def class_average(marks: dict[str, float]) -> float:
    """Return the average percentage of the class."""
    if not marks:
        raise ValueError("marks must not be empty")
    total = 0.0
    for percentage in marks.values():
        total += percentage
    return total / len(marks)


def honour_list(name: str, names: list[str] | None = None) -> list[str]:
    """Return a new list containing names plus the given student name."""
    updated = [] if names is None else list(names)
    updated.append(name)
    return updated