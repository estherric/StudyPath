# ensures the main StudyPath classes and scheduling functions
# easier to import from other files in the project.

from .models import Task, SchedulingProblem, Schedule
from .astar import astar_schedule
from .greedy import greedy_schedule


__all__ = [
    "Task",
    "SchedulingProblem",
    "Schedule",
    "astar_schedule",
    "greedy_schedule",
]