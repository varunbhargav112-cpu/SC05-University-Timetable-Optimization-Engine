# Step 6: Testing and Validation (SC05)

## Test plan and results
| ID | Test | Expected | Actual | Result |
|----|------|----------|--------|--------|
| T01 | UI vs script on sample data (8 rows) | Same course, room, slots | compare script: all rows match | PASS |
| T02 | Boundary: course with 60 students (C99) | Placed in a room | C99 placed in R01, slot 1 | PASS |
| T03 | Over capacity: 61 students | Reported UNPLACED, no crash | C99 UNPLACED, no room or slot | PASS |
| T04 | Missing `students` column | Clear error | "courses: missing column(s) ['students']." | PASS |
| T05 | Text in `students` | Clear error | "courses.students: every value must be a number." | PASS |
| T06 | `weekly_sessions` = 9 | Clear error | "courses.weekly_sessions: values must be 1 to 4." | PASS |
| T07 | Missing courses.csv (script) | Clear failure | FileNotFoundError: 'data/courses.csv' | PASS |
| T08 | File restored after T07 | No git changes | `git status` printed nothing | PASS |
| T09 | Repeat run with same seed (SEED=42) | Same result | Matches reference CSV | PASS |
| T10 | Unit tests | All pass | Ran 5 tests, OK | PASS |

## Evidence
- data/reports/step5_ui_reference_timetable.csv
- data/reports/step6_ui_timetable.csv
- data/reports/step6_t02_boundary.csv
- data/reports/step6_t03_over_capacity.csv
- data/test_cases/ (t02 to t06 input files)
- src/check_product_timetable.py, src/compare_step6_timetables.py
- test_product_schedule.py (5 unit tests)

## Failures, fixes and retests
- Wrong CSV was copied for T02 (old sample, not C99). Re-copied the correct file, checked it with `cat`, and the test passed.
- Wrong courses file uploaded in the UI (file size 219B instead of 117B). Caught by the size, re-uploaded, and T02 passed.
- Streamlit stopped several times. Restarted it and re-uploaded the files each time; this did not affect the results.

## Known limits
- The green "No clashes" banner means no clashes among placed classes, not that every course was placed. Check the unplaced count.
- The genetic algorithm is seeded, so results are repeatable but not guaranteed optimal.
- Tests used small sample data (8 courses). Larger datasets were not tested.

## Contributions
Varun Bhargava: wrote and ran all tests, collected evidence and documented results.