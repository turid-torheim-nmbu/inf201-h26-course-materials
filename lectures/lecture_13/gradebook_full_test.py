# A completed test script for gradebook.py in the gradebook_demo repository

import pytest
from gradebook import StudentResult, compute_average, process_gradebook


def test_basic_gradebook() -> None:
    raw = """
    s01, 90, 95, 100
    s02, 70, 75, 80
    """.strip()

    results = process_gradebook(raw)

    assert results == [
        StudentResult(student_id="s01", average=97.5, letter_grade="A"),
        StudentResult(student_id="s02", average=77.5, letter_grade="C"),
    ]


def test_two_scores_should_not_drop_lowest() -> None:
    raw_scores = [80.0, 90.0]
    assert compute_average(raw_scores) == 85.0
    # Ensure original list was not mutated
    assert raw_scores == [80.0, 90.0]


def test_rounding_boundary_promotes_grade() -> None:
    # Average of 89.96 rounds to 90.0 -> should be an A
    raw = "s03, 89.96, 89.96, 89.96"
    results = process_gradebook(raw)
    assert results[0] == StudentResult(student_id="s03", average=90.0, letter_grade="A")


def test_blank_lines_and_missing_cells_ignored() -> None:
    raw = """
    s04, 80, , 90, 100

    s05, 60, 70
    """
    results = process_gradebook(raw)
    assert results == [
        StudentResult(student_id="s04", average=95.0, letter_grade="A"),
        StudentResult(student_id="s05", average=65.0, letter_grade="D"),
    ]
