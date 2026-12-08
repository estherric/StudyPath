"""
Runs the saved evaluation scenarios and compares A* against Greedy.

The results are written to evaluation_output.csv so they can be
used later in the final report and presentation.
"""

import json
from datetime import date, timedelta
from pathlib import Path

import pandas as pd

# import the benchmark runner and data core models
from studypath.evaluation import compare_algorithms
from studypath.models import SchedulingProblem, Task


def load_problem(raw_scenario):
    """
    Converts one JSON scenario into Task objects and a SchedulingProblem.
    """

    # start the plan on a Monday (this week's) so weekday availability lines up
    # the same way on every run; results depend only on the weekday, not the date
    today = date.today()
    start = today - timedelta(days=today.weekday())

    tasks = []

    # instantiate a Task obj for each raw task entry in scenario
    for raw_task in raw_scenario["tasks"]:

        task = Task(
            name=raw_task["name"],

            # convert deadline offsets (days) into calendar date
            due=start + timedelta(
                days=raw_task["due_in_days"]
            ),
            hours=raw_task["hours"],
            priority=raw_task["priority"],
            difficulty=raw_task["difficulty"],
        )

        tasks.append(task)

    # bundle tasks and availability into SchedulingProblem
    return SchedulingProblem(
        tasks=tasks,
        start=start,
        availability=raw_scenario["availability"],
    )


def main():
    """
    Loads all saved scenarios, evaluates both algorithms,
    and saves everything into a CSV file.
    """

    # locate the benchmark dataset on disk
    scenario_path = Path(
        "data/scenarios/sample_scenarios.json"
    )

    # read and deserealize JSON file => test scenarios
    with scenario_path.open("r", encoding="utf-8") as file:
        scenarios = json.load(file)

    rows = []

    # iterate thru ea scenario, run both scheds (algos), and collect the metrics
    for raw_scenario in scenarios:

        problem = load_problem(raw_scenario)

        # execute both A* and greedy algo on same prob and gather metrics
        results = compare_algorithms(problem)

        # flatten nested metrics dictionary into own CSV row
        for algorithm_name, metrics in results.items():

            rows.append(
                {
                    "scenario": raw_scenario["name"],
                    "algorithm": algorithm_name,
                    "schedule_cost": metrics["total"],
                    "late_hours": metrics["late_hours"],
                    "missed_hours": metrics["missed_hours"],
                    "tasks_on_time": metrics["tasks_on_time"],
                    "tasks": metrics["tasks"],
                    "runtime_s": metrics["runtime_s"],
                    "states_expanded": metrics["expanded"],
                    "optimal": metrics["optimal"],
                }
            )

    # convert collected records into table and export into a CSV
    dataframe = pd.DataFrame(rows)

    dataframe.to_csv(
        "evaluation_output.csv",
        index=False,
    )

    # display formatted summary table in console log
    print("\nStudyPath evaluation complete.\n")
    print(dataframe.to_string(index=False))
    print("\nSaved results to evaluation_output.csv")


if __name__ == "__main__":
    main()