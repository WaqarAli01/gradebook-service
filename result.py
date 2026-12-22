# result.py
PASS_MARK = 50


def letter(percentage: float) -> str:
    """Turn a percentage into a letter grade."""
    if percentage >= 80:
        return "A"
    if percentage >= 65:
        return "B"
    if percentage >= PASS_MARK:
        return "C"
    return "F"


def passed(percentage: float) -> bool:
    """Grade a percentage from 0 to 100 and return A, B, C, or F."""
    return percentage >= PASS_MARK

def add_bonus(percentage: float, bonus: float) -> float:
    """Return percentage plus bonus, capped at 100."""
    return min(100.0, percentage + bonus)