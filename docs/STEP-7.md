# SC05 - University Timetable Optimization Engine
## Final Project Report

## 1. Project and team
Soft Computing capstone, Galgotias University. Team: Varun Bhargava, Shivam Upadhyay, Rahul Deopa [add any other member]. Faculty guide: Bipul Shahi.

## 2. Problem and intended user
A university timetable officer has courses, rooms and timeslots and must build a weekly timetable without clashes. The app builds a draft timetable and reports unplaced events and clashes. The decision it supports: which course sits in which room and slot. The output is a draft that the officer reviews.

## 3. Data and assumptions
- Inputs: `courses.csv`, `rooms.csv`, `timeslots.csv` (columns checked by `validate_data.py`).
- Size of the tested data set: [N] courses, [N] rooms, [N] timeslots (use the real counts).
- Data source: [synthetic / sample from the team; state which].
- Assumption: a 2-slot course uses its start slot and the next slot on the same day.

## 4. Method and baseline
- Method: Genetic Algorithm in `src/ga_timetable.py`, fixed seed 42. [Add population size, generations, crossover and mutation settings from the code.]
- Hard constraints: [list, e.g. no room double-booking, room capacity >= students].
- Soft penalty: [describe].
- Baseline: [random / greedy, as in `baseline-pseudocode.md`], run on the same inputs.

## 5. Results
Use saved results only (files under `results/` or `data/reports/`).

| Method | Hard violations | Soft penalty | Unplaced events |
| --- | --- | --- | --- |
| Baseline | [value] | [value] | [value] |
| GA (seed 42) | [value] | [value] | [value] |

Interpretation: [one improvement, one weakness, using the numbers above].

## 6. App and tests
- Flow: input -> validation -> GA -> readable timetable (event, room, day, time), CSV download.
- Launch: `python -m streamlit run app.py`, address `http://localhost:8501` (local only).
- Tests: `python -m unittest -v test_product_schedule` -> [result]. Browser cases and results: `docs/STEP-6.md`.
- Invalid input (negative capacity, missing column) gives a clear error and no timetable: [confirm from your runs].

## 7. Limits and conclusion
- The GA is a heuristic and does not guarantee an optimal timetable.
- Tested only on a small data set; larger data, other devices and real university data not tested.
- [Anything that failed or was not run.]
- Next work: [e.g. larger data, more soft constraints, hosted version].

## 8. Contributions and references
- Each member's actual work: see `docs/STEP-7.md`.
- References: [course material, SC11 reference guide, libraries used].
