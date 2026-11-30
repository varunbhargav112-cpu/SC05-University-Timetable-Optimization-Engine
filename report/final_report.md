# SC05 - University Timetable Optimization Engine
## Final Project Report

## 1. Project and team
Soft Computing capstone, Galgotias University. Team: Varun Bhargava, Shivam Upadhyay, Rahul Deopa . Faculty guide: Bipul Shahi.

## 2. Problem and intended user
A university timetable officer has courses, rooms and timeslots and must build a weekly timetable without clashes. The app builds a draft timetable and reports unplaced events and clashes. The decision it supports: which course sits in which room and slot. The output is a draft that the officer reviews.

## 3. Data and assumptions
- Default data set: 5 courses (8 weekly sessions, so 8 timetable events), 3 rooms and 10 timeslots (`data/courses.csv`, `data/rooms.csv`, `data/timeslots.csv`). Inputs are checked by `validate_data.py`.
- Step 6 tests also used purpose-made files in `data/test_cases/`.
- Assumption: a 2-slot course uses its start slot and the next slot on the same day.

## 4. Method and baseline
- Method: Genetic Algorithm in `src/ga_timetable.py`, fixed seed 42. Population 80, tournament selection (best of 3), single-point crossover, 5% mutation per gene, the best 2 timetables kept each generation, and an early stop once there are 0 hard violations after 30 generations. Generations: 120.
- Hard constraints (each violation adds 1): an event running past the last timeslot or across two days, an unsuitable room for the event, and a room, cohort, faculty or course used twice in the same timeslot. Events that cannot be placed are counted separately as unplaced.
- Soft penalty: 0.5 for each slot not marked as preferred, plus 0.01 for each spare seat in the chosen room.
- Fitness = hard violations x 1000 + soft penalty, which the GA minimises.
- line: - - Baseline: first-fit (`docs/baseline-pseudocode.md`). Events are taken in a fixed order and each is placed in the first timeslot and room that adds no hard violation. It uses no randomness. It is run on the same events and scored with the same `score()` function as the GA (`src/compare_ga_vs_baseline.py`).
## 5. Results
## 5. Results
Both methods were run on the default data (8 events, 3 rooms, 10 timeslots) and scored with the same `score()` function. Source: `data/reports/step7_ga_vs_baseline.csv`.

| Method | Hard violations | Soft penalty | Unplaced events |
| --- | --- | --- | --- |
| First-fit baseline | 0 | 2.7 | 0 |
| GA (seed 42) | 0 | 0.6 | 0 |

Interpretation: both methods placed every event with no hard violations, so on this small data set the GA's advantage is only in the soft penalty, which fell from 2.7 to 0.6. It did this by choosing preferred timeslots and rooms with less spare capacity. Larger or tighter data sets, where first-fit may fail to place events, were not tested, so this result does not show how the GA behaves in harder cases.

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
