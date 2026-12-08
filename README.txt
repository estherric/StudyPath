STUDYPATH - CPSC 481 PROJECT

TEAM
Esther Anne Ricardo
Robert Sanchez
Kayla Witecki

COURSE
CPSC 481 - 18408
Meeting: 11:30 am - 12:45 pm, CS 104

SYSTEM REQUIREMENTS
- macOS, Windows, or Linux
- Python 3.11 or newer (tested with Python 3.12.6 on macOS)
- Streamlit, pandas, and pytest
- Modern web browser
- No database, API key, environment variable, login, or credential is required

INSTALLATION
From the project root, macOS/Linux:

1. python3 -m venv .venv
2. source .venv/bin/activate
3. python3 -m pip install --upgrade pip
4. python3 -m pip install -r requirements.txt

Windows Command Prompt:

1. python -m venv .venv
2. .venv\Scripts\activate.bat
3. python -m pip install --upgrade pip
4. python -m pip install -r requirements.txt

Windows PowerShell:

1. python -m venv .venv
2. .venv\Scripts\Activate.ps1
3. python -m pip install --upgrade pip
4. python -m pip install -r requirements.txt

RUN THE APPLICATION
macOS/Linux:

source .venv/bin/activate
python3 -m streamlit run app.py

Windows:

.venv\Scripts\activate.bat
python -m streamlit run app.py

Open the URL printed by Streamlit (normally http://localhost:8501).

RUN THE EVALUATION
python3 run_evaluation.py

On Windows, use python run_evaluation.py.
The command writes evaluation_output.csv. 
It always starts the plan on the Monday of the current week, so the results
are the same no matter which day you run it.

RUN TESTS
python3 -m pytest -q

QUICK DEMO
1. Add a task with name, due date, hours, priority, and difficulty.
2. Set Monday-through-Sunday availability.
3. Select Generate plan.
4. Review the generated schedule and cost metrics.

DOCUMENTATION
- README.md: detailed setup and project documentation
