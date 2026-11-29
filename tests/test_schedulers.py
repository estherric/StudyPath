"""
Tests for the greedy and A* scheduling algorithms.
"""

from datetime import date, timedelta

# imports the sched algos, eval helper, and core data models
from studypath.astar import astar_schedule
from studypath.cost import evaluate
from studypath.greedy import greedy_schedule
from studypath.models import SchedulingProblem, Task


def make_problem():
    """
    Creates a small predictable scheduling problem that can be reused
    by multiple tests.
    """

    # starts sched timeline to curr date
    start = date.today()

    # define two sample tasks w/ varying deadlines, durations, and weights
    tasks = [
        Task(
            name="AI Project",
            due=start + timedelta(days=2),
            hours=2,
            priority=5,
            difficulty=4,
        ),
        Task(
            name="Reading",
            due=start + timedelta(days=3),
            hours=2,
            priority=2,
            difficulty=2,
        ),
    ]

    # set a daily availability of 2 study hrs for entire week
    availability = {
        "Mon": 2,
        "Tue": 2,
        "Wed": 2,
        "Thu": 2,
        "Fri": 2,
        "Sat": 2,
        "Sun": 2,
    }

    # bundle the tasks, start date, and availability into single instance
    return SchedulingProblem(
        tasks=tasks,
        start=start,
        availability=availability,
    )


def test_greedy_returns_complete_schedule_object():
    """
    The greedy scheduler should return one assignment value
    for every study slot.
    """

    # init the standard test problem
    problem = make_problem()

    # run the greedy algo
    schedule = greedy_schedule(problem)

    # verify that generated sched accs for evry available time slot
    assert len(schedule.assignment) == problem.num_slots


def test_astar_is_not_worse_than_greedy_on_small_case():
    """
    For this small controlled example, A* should produce a schedule
    with cost less than or equal to the greedy baseline.
    """

    # init the standard test prob
    problem = make_problem()

    # generate sched using A* and greedy algos
    astar_result = astar_schedule(problem)
    greedy_result = greedy_schedule(problem)

    # calculate the total objective cost for A* sched
    astar_cost = evaluate(
        problem,
        astar_result.assignment,
    )["total"]

    # calculate the total objective cost for greddy sched
    greedy_cost = evaluate(
        problem,
        greedy_result.assignment,
    )["total"]

    # confirms A* finds optimal (or tied) solution compared to greedy
    assert astar_cost <= greedy_cost