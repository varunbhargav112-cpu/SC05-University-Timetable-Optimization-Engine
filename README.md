# SC05 - University Timetable Optimization Engine

A Streamlit app that builds a draft weekly university timetable from courses, rooms and timeslots using a Genetic Algorithm (`src/ga_timetable.py`, seed 42).

## Quick start (Windows)
```
git clone --branch step-7-final-documentation https://github.com/varunbhargav112-cpu/SC05-University-Timetable-Optimization-Engine.git
cd SC05-University-Timetable-Optimization-Engine
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements-product-v1.txt
python -m streamlit run app.py
```
Python version used: [python --version]. Open http://localhost:8501.

## Quick start (macOS)
Same, but activate with `source .venv/bin/activate`.

## First use
Use the default CSVs in `data/`, run the optimiser, and check the timetable, hard violations, soft penalty and unplaced events. Download the CSV if needed.

## Tests
`python -m unittest -v test_product_schedule`

## Where things are
- `docs/STEP-5.md`, `STEP-6.md`, `STEP-7.md`, `STEP-8.md`
- `report/final_report.md` / `.pdf`
- `presentation/project_presentation.pptx` / `.pdf`
- `src/` code, `data/` inputs, `results/` saved outputs

## Limits
Heuristic output, a draft for the timetable officer to review. Local demonstration only.
