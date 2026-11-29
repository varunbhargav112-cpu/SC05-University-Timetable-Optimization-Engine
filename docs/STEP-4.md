# Step 4 - Fair comparison report

## Team and project
- Project: SC05 University Timetable Optimization Engine
- Team: [VARUN BHARGAVA], [SHIVAM UPADHYAY], [RAHUL DEOPA]
- Method (Step 3): Genetic Algorithm (GA) timetable

## Question
Does the GA produce better timetables than a random baseline on the same scenarios, using the same fitness score and the same number of timetable evaluations?

## Data and scenarios
- Input data: courses, rooms and timeslots CSV files in data/
- Scenarios: [number] scenarios, including the 5 fixtures in test_cases.md
- All scenarios are fixed before running the comparison.
- Rows or scenarios used for tuning GA settings: [which ones]
- Scenarios used only for the final comparison: [which ones]

## Baseline rule
The baseline builds a timetable by assigning each session to a random room and timeslot, keeping only valid choices, and repeats this for the same number of evaluations the GA uses. It keeps the best result.
- Fitness score: [name of the score, and whether lower or higher is better]
- This rule was written before looking at the Step 4 comparison results.
- The rule will not change after results are seen.

## Fair-comparison checks
- [ ] Same scenarios for GA and baseline
- [ ] Same fitness function
- [ ] Same evaluation budget (number of timetables scored)
- [ ] Same random seeds list: [seeds]
- [ ] GA settings were not tuned on the final comparison scenarios
- [ ] Results reported for every seed, not only the best one

## Results
| Method | Seeds run | Mean fitness | Best fitness | Hard-constraint violations |
|---|---|---|---|---|
| Random baseline | | | | |
| GA | | | | |

(Left blank until actual output exists.)

## Interpretation
[Write after the results are filled in. State whether the GA beat the baseline, by how much, and on which scenarios.]

## Limitations and responsible use
- Results apply only to the scenarios and data tested.
- The fitness score is a model of what makes a good timetable. It does not cover every real preference.
- A timetable from this tool needs to be checked by university staff before use.
- The ANN in src/train_ann.py is a separate learning demo on a public dataset. It is not part of this comparison.

## Reproducibility and evidence
- Notebook: notebooks/02_ann_model.ipynb
- Step 3 GA evidence: results/step3/
- Step 4 outputs: [files, added once they exist]
- Python version and packages: requirements.txt
- Seeds: [seeds]

## Team contributions
- [VARUN BHARGAVA]: WORK ON EACH AND EVERY DETAILS 
- [SHIVAM UPADHYAY]: CONTRIBUTE IN CODE ASSEMBLING
- [RAHUL DEOPA]: CONTRIBUTE IN CODE ASSEMBLING