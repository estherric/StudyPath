"""
Simple greedy baseline scheduler.

The greedy scheduler always chooses the unfinished task with:
1. the closest deadline
2. the higher priority
3. the higher difficulty
"""

from __future__ import annotations

import time

from .models import SchedulingProblem, Schedule


def greedy_schedule(problem: SchedulingProblem) -> Schedule:
    """creates a study schedule using a simple greedy strategy."""

    start_time = time.perf_counter()

    # tracks how many hours are still needed for each task
    remaining = [task.hours for task in problem.tasks]

    # stores which task is assigned to each available study slot
    assignment = []

    for _slot in range(problem.num_slots):

        # find evry task that still needs study time
        candidates = [
            index
            for index, hours_left in enumerate(remaining)
            if hours_left > 0
        ]

        # if all work has already been scheduled
        # => leave the remaining study slots empty
        if not candidates:
            assignment.append(None)
            continue

        # choose the task that seems most urgent right now
        # earlier deadlines should be preferred first
        # if deadlines tie => higher priority and difficulty win
        chosen = min(
            candidates,
            key=lambda index: (
                problem.due_offsets[index],
                -problem.tasks[index].priority,
                -problem.tasks[index].difficulty,
                index,
            ),
        )

        assignment.append(chosen)

        # one hr of the chosen task has now been scheduled
        remaining[chosen] -= 1

    runtime = time.perf_counter() - start_time

    return Schedule(
        problem=problem,
        assignment=assignment,
        algorithm="Greedy (earliest deadline)",
        expanded=0,
        optimal=False,
        runtime_s=runtime,
    )