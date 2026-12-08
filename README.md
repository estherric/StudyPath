# StudyPath

> An intelligent study-scheduling application that uses A* search to allocate study time across assignments, exams, and projects.

**StudyPath** is a CPSC 481 Artificial Intelligence project designed to help students create better study schedules based on their deadlines, workload, priorities, and weekly availability.

Rather than simply sorting assignments by due date, StudyPath models scheduling as a **state-space search problem** and uses **A* search with a custom heuristic** to explore possible schedules and recommend one that minimizes scheduling conflicts and unfinished work.

---

## Project Status

**Currently in development**

## Project Information

- Course: CPSC 481 - Artificial Intelligence
- Section: CPSC 481 - 18408
- Team: Esther Anne Ricardo, Robert Sanchez, Kayla Witecki
- Meeting time/location: 11:30 am - 12:45 pm, CS 104

Current focus:

- [ ] Assignment input
- [ ] Weekly availability input
- [ ] Greedy scheduling baseline
- [ ] A* scheduling algorithm
- [ ] Custom heuristic
- [ ] Study schedule visualization
- [ ] Performance evaluation
- [ ] Final Streamlit application

---

## The Problem

Students often manage several courses at the same time, each with different:

- deadlines
- workloads
- priorities
- difficulty levels
- available study periods

A simple "do the closest assignment first" strategy does not always produce the best schedule.

For example, a small assignment due tomorrow may be less important than a major project due three days later that requires several hours of work.

StudyPath attempts to account for these competing factors when generating a study plan.

---

## Our Solution

Students provide:

- assignment or exam name
- due date
- estimated hours required
- priority
- difficulty
- weekly study availability

StudyPath then generates a recommended study schedule using two approaches:


### Greedy Scheduler

The baseline algorithm prioritizes tasks primarily by the nearest deadline.

### A* Scheduler

The primary AI algorithm explores possible schedules using:

```text
f(n) = g(n) + h(n)
```
where:
- g(n) = cost of the schedule created so far
- h(n) = estimated cost of the remaining unscheduled workload

In that case, the goal is to find a schedule with a lower overall scheduling cost.

## Cost Model

Each scheduled hour receives a cost based on its timing:

- Late: `10 * priority * days_late`
- Missed: `50 * priority` per unscheduled hour
- Cramming on the due date: `difficulty`
- Early work: `0.2 * difficulty / (1 + days_early)`

The weights and missed-work penalty strongly discourage unfinished work.



## System Requirements

- macOS, Windows, or Linux
- Python 3.11 or newer
- Internet access only to install packages
- A modern browser
- At least 100 MB of free disk space

The project was tested with Python 3.12.6 on macOS.

### Python Packages

- Streamlit
- pandas
- pytest

## Installation

Run these commands from a terminal in the project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt
```

On Windows Command Prompt:

```bat
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

On Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Run the Application

```bash
source .venv/bin/activate
python3 -m streamlit run app.py
```

Then open the local URL printed by Streamlit, usually
`http://localhost:8501`. No environment variables, databases, API keys, or
login credentials are required.

On Windows, activate with `.venv\Scripts\activate.bat` or
`.venv\Scripts\Activate.ps1`, then run:

```bat
python -m streamlit run app.py
```

## Quick Demo

1. Add at least one task by entering its name, due date, estimated hours,
   priority, and difficulty.
2. Adjust the Monday-through-Sunday study availability.
3. Select **Generate plan**.
4. Review the daily schedule, cost breakdown, on-time completion count,
   and missed or late work indicators.

## Run Evaluation

The saved benchmark scenarios are in `data/scenarios/sample_scenarios.json`.

```bash
python3 run_evaluation.py
```

This evaluates both algorithms and overwrites `evaluation_output.csv` with
the total cost, late hours, missed hours, tasks on time, runtime, and A*
states expanded.

Scenario due dates are given in days from the start date, and availability
is set per weekday, so the evaluation always starts on the Monday of the
current week. That keeps the results the same no matter which day you run it.

## Run Tests

```bash
python3 -m pytest -q
```

## Code Layout

- `app.py` - Streamlit interface, task entry, availability controls, and results.
- `run_evaluation.py` - Loads benchmark scenarios and writes evaluation results.
- `data/scenarios/sample_scenarios.json` - Saved light-workload, deadline-conflict, and priority-conflict cases.
- `studypath/models.py` - Task, scheduling problem, and schedule data structures.
- `studypath/astar.py` - A* search and admissible heuristic.
- `studypath/greedy.py` - Earliest-deadline greedy baseline.
- `studypath/cost.py` - Shared schedule cost function and metrics.
- `studypath/evaluation.py` - Fair comparison helper for both algorithms.
- `tests/test_models.py` - Task validation and schedule-slot tests.
- `tests/test_schedulers.py` - Greedy and A* scheduler tests.
- `tests/test_astar_optimality.py` - A* optimality checks against brute force.

