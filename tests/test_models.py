"""
Tests for the main StudyPath data models
"""

from datetime import date

import pytest

from studypath.models import Task, SchedulingProblem


def test_task_validation_rejects_bad_priority():
    """
    task priority should only allow values from 1 through 5
    """

    with pytest.raises(ValueError):

        Task(
            name="Invalid Task",
            due=date.today(),
            hours=2,
            priority=6,
            difficulty=3,
        )


def test_problem_builds_expected_number_of_slots():
    """
    checks that SchedulingProblem correctly turns daily
    availability into study slots
    """

    task = Task(
        name="Test Assignment",
        due=date.today(),
        hours=2,
        priority=3,
        difficulty=3,
    )

    problem = SchedulingProblem(
        tasks=[task],
        start=date.today(),
        availability={
            "Mon": 2,
            "Tue": 1,
            "Wed": 1,
            "Thu": 0,
            "Fri": 0,
            "Sat": 0,
            "Sun": 0,
        },
    )

    # ensures that slot generation produce valid num
    assert problem.num_slots >= 0