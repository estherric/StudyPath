"""
Tests that A* really returns the cheapest schedule.

These cover the free-slot rule in astar.py: an hour that would cost more than
leaving it undone (far past its due date) is not scheduled, and the slot is
left free instead.
"""

import random
from datetime import date, timedelta

from studypath.astar import astar_schedule
from studypath.cost import DEFAULT_WEIGHTS, evaluate, slot_cost
from studypath.models import SchedulingProblem, Task

# a fixed Monday, so weekday availability lines up the same way on every run
MONDAY = date(2026, 11, 30)


def brute_force_min_cost(problem):
    """
    Tries every possible schedule (each slot is free or one task with hours
    left) and returns the lowest total cost. Only usable for tiny problems.
    """

    w = DEFAULT_WEIGHTS
    best = float("inf")

    def search(slot, remaining, cost_so_far):
        nonlocal best
        if slot == problem.num_slots:
            missed = sum(
                w.missed * problem.tasks[j].priority * r
                for j, r in enumerate(remaining)
            )
            best = min(best, cost_so_far + missed)
            return

        # leave this slot free
        search(slot + 1, remaining, cost_so_far)

        # or study one task that still has hours left
        for j, r in enumerate(remaining):
            if r > 0:
                remaining[j] -= 1
                search(slot + 1, remaining, cost_so_far + slot_cost(problem, slot, j, w))
                remaining[j] += 1

    search(0, [t.hours for t in problem.tasks], 0.0)
    return best


def random_small_problem(rng):
    """
    A random problem with 2-3 tasks and at most 8 study slots. Due dates are
    spread over the week, so some tasks can end up 6+ days late.
    """

    while True:
        tasks = [
            Task(
                name=f"Task {j}",
                due=MONDAY + timedelta(days=rng.randint(0, 6)),
                hours=rng.randint(1, 3),
                priority=rng.randint(1, 5),
                difficulty=rng.randint(1, 5),
            )
            for j in range(rng.randint(2, 3))
        ]
        availability = {
            day: rng.randint(0, 2)
            for day in ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
        }
        problem = SchedulingProblem(tasks=tasks, start=MONDAY, availability=availability)
        if 1 <= problem.num_slots <= 8:
            return problem


def test_astar_leaves_slot_free_when_late_hour_costs_more_than_missing_it():
    """
    Task 0 is due on day 2 but the last slot is on day 8: doing that hour there
    costs 10 * 1 * 6 = 60, while leaving it undone costs 50 * 1 = 50.
    The old A* always filled the slot and returned 340.87; the true minimum
    (checked with a min-cost-flow solver) is 330.87.
    """

    tasks = [
        Task("T0", MONDAY + timedelta(days=2), 1, priority=1, difficulty=2),
        Task("T1", MONDAY + timedelta(days=5), 3, priority=4, difficulty=5),
        Task("T2", MONDAY + timedelta(days=6), 1, priority=2, difficulty=4),
        Task("T3", MONDAY + timedelta(days=3), 5, priority=4, difficulty=1),
    ]
    availability = {"Mon": 0, "Tue": 4, "Wed": 1, "Thu": 0, "Fri": 1, "Sat": 0, "Sun": 0}
    problem = SchedulingProblem(tasks=tasks, start=MONDAY, availability=availability)

    schedule = astar_schedule(problem)

    assert round(evaluate(problem, schedule.assignment)["total"], 2) == 330.87
    assert schedule.optimal
    # the last slot (day 8) is left free instead of doing T0 six days late
    assert schedule.assignment[-1] is None


def test_astar_matches_brute_force_on_small_random_problems():
    """
    On 60 seeded tiny problems, A*'s schedule costs exactly the brute-force
    minimum over every possible schedule. With this seed the old A* (which
    always filled every slot) was wrong on 3 of the 60; the whole test runs
    in well under a second.
    """

    rng = random.Random(2026)
    for _ in range(60):
        problem = random_small_problem(rng)
        schedule = astar_schedule(problem)
        astar_cost = evaluate(problem, schedule.assignment)["total"]

        assert schedule.optimal
        assert abs(astar_cost - brute_force_min_cost(problem)) < 1e-9


def test_demo_problem_cost_is_unchanged():
    """
    The overloaded week used in the original demo still gives total 112.1.
    """

    start = date(2026, 11, 9)  # a Monday
    tasks = [
        Task("Reading quiz", start + timedelta(days=1), 3, priority=1, difficulty=1),
        Task("CPSC 483 project", start + timedelta(days=2), 7, priority=5, difficulty=4),
        Task("Math homework", start + timedelta(days=3), 3, priority=3, difficulty=3),
        Task("CPSC 490 report", start + timedelta(days=5), 4, priority=4, difficulty=2),
    ]
    availability = {"Mon": 3, "Tue": 2, "Wed": 3, "Thu": 2, "Fri": 4, "Sat": 5, "Sun": 2}
    problem = SchedulingProblem(tasks=tasks, start=start, availability=availability)

    schedule = astar_schedule(problem)

    assert round(evaluate(problem, schedule.assignment)["total"], 2) == 112.1
    assert schedule.optimal
