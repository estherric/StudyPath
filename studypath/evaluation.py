"""
Helpers for comparing A* against the greedy baseline.

Both algorithms are scored using the same evaluate() function,
which makes the comparison fair.
"""

from .astar import astar_schedule
from .cost import evaluate
from .greedy import greedy_schedule
from .models import SchedulingProblem


def compare_algorithms(problem: SchedulingProblem):
    """
    runs both schedulers on the same SchedulingProblem and returns
    their performance metrics

    This is mainly used for the final project evaluation.
    """

    # run 'A*' on the problem
    astar_result = astar_schedule(problem)

    # run the 'greedy' baseline on the same problem
    greedy_result = greedy_schedule(problem)

    # scores both schedules using the same cost function.
    astar_metrics = evaluate(
        problem,
        astar_result.assignment,
    )

    greedy_metrics = evaluate(
        problem,
        greedy_result.assignment,
    )

    # adds info that comes directly from the Schedule object.
    astar_metrics["runtime_s"] = astar_result.runtime_s
    astar_metrics["expanded"] = astar_result.expanded
    astar_metrics["optimal"] = astar_result.optimal

    greedy_metrics["runtime_s"] = greedy_result.runtime_s
    greedy_metrics["expanded"] = greedy_result.expanded
    greedy_metrics["optimal"] = greedy_result.optimal

    return {
        "A*": astar_metrics,
        "Greedy": greedy_metrics,
    }