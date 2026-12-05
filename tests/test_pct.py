from typing import Any

import pytest

import gradebook


@pytest.fixture
def state() -> dict[str, Any]:
    return {
        "students": {"S1": {"id": "S1", "name": "Ayesha"}},
        "assessments": {
            "A1": {"id": "A1", "weight": 10.0, "total": 20.0},
            "A2": {"id": "A2", "weight": 30.0, "total": 50.0},
        },
        "marks": [],
    }


def test_student_without_marks_has_zero_percent(state: dict[str, Any]) -> None:
    assert gradebook.pct(state, "S1") == "0"


def test_one_mark_counts_score_over_total_times_weight(state: dict[str, Any]) -> None:
    state["marks"].append({"student": "S1", "assessment": "A1", "score": 15})
    assert gradebook.pct(state, "S1") == "7.5"


def test_mark_for_unknown_assessment_is_ignored(state: dict[str, Any]) -> None:
    state["marks"].append({"student": "S1", "assessment": "GHOST", "score": 5})
    assert gradebook.pct(state, "S1") == "0"


def test_pct_accepts_supplied_state_directly() -> None:
    local_state: dict[str, Any] = {
        "assessments": {"A1": {"weight": 10.0, "total": 20.0}},
        "marks": [{"student": "S1", "assessment": "A1", "score": 15}],
    }
    assert gradebook.pct(local_state, "S1") == "7.5"

def test_pct_independent_states_do_not_interfere() -> None:
    first_state: dict[str, Any] = {
        "assessments": {"A1": {"weight": 20, "total": 20}},
        "marks": [{"student": "S1", "assessment": "A1", "score": 20}],
    }
    second_state: dict[str, Any] = {
        "assessments": {"A1": {"weight": 20, "total": 20}},
        "marks": [{"student": "S1", "assessment": "A1", "score": 10}],
    }

    assert gradebook.pct(first_state, "S1") == "20.0"
    assert gradebook.pct(second_state, "S1") == "10.0"
    assert gradebook.pct(first_state, "S1") == "20.0"