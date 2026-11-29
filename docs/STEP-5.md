# Step 5 - Product V1

## Team and project
- Team: Varun Bhargava, Shivam Upadhyay, Rahul Deopa
- Project: SC05 University Timetable Optimization Engine
- Branch and commit: step-5-product-v1, [commit message]

## User task
The user is a university timetable officer. They provide courses, rooms and
timeslots, and the app builds a weekly timetable. The output shows the
timetable, any unplaced events and any clashes.

## Interface and method
- Interface: [Streamlit]
- Entry file: app.py
- Method: Genetic Algorithm in src/ga_timetable.py (fixed seed 42)
- Inputs: courses.csv, rooms.csv, timeslots.csv (columns as in validate_data.py)
- Output: timetable table (event, room, day, time), hard violations,
  soft penalty, unplaced events, CSV download
- Flow: input -> validation -> GA -> readable timetable

## Run instructions
- Python version: [python --version]
- Install: python -m pip install -r requirements-product-v1.txt
- Start: python -m streamlit run app.py
- Address: http://localhost:8501 (local demonstration only)

## Actual test evidence
| Case | Input | Expected | Observed | Pass/Fail |
|---|---|---|---|---|
| Normal | [default CSVs] | Timetable, 0 hard violations | [fill after running] | [fill] |
| Boundary | [e.g. one room with capacity exactly equal to students] | [fill] | [fill] | [fill] |
| Invalid input | [e.g. negative capacity] | Clear error, no timetable | [fill] | [fill] |
| Missing input | [e.g. missing column] | Clear error message | [fill] | [fill] |
| App vs script | [same CSVs] | Same result both ways | [fill] | [fill] |

Automated checks: python -m unittest test_product_schedule -v
Result: [Ran N tests, OK / paste the actual result]

## Screenshots and evidence
Saved in docs/evidence/step5/: the input form, a successful timetable, and a validation error.

## Earlier feedback addressed
[List any feedback on Steps 1-4 and what you changed. Write "None received" if none.]

## Limitations and responsible use
- The GA is heuristic and doesn't guarantee an optimal timetable.
- It was tested on a small data set ([5] courses, [3] rooms, [10] timeslots).
- Assumption: a 2-slot course uses its start slot and the next slot on the same day.
- The output is a draft that a timetable officer should review.

## Team contributions
- Varun Bhargava: [what you did]
- Shivam Upadhyay: [what they did]
- Rahul Deopa: [what they did]