"""SC05 Step 4: compare a first-fit baseline with the Step 3 method.

Run with VS Code's "Run Python File" button. The comparison uses the same
scenarios and the same scoring function for both methods.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"          # TODO: your courses/rooms/timeslots folder
REPORT_DIR = PROJECT_ROOT / "data" / "reports"
RESULTS_DIR = PROJECT_ROOT / "results"


def load_scenario(name):
    """TODO: load courses, rooms and timeslots for one scenario."""
    raise NotImplementedError


def first_fit_timetable(courses, rooms, timeslots):
    """Baseline: events in a fixed order, each placed in the first
    room/timeslot with no clash and enough capacity. No randomness."""
    # TODO: return a list of (event_id, room_id, timeslot_id); None if unplaced
    raise NotImplementedError


def load_step3_timetable(scenario_name):
    """TODO: load the timetable your Step 3 method saved for this scenario."""
    raise NotImplementedError


def score(timetable, courses, rooms, timeslots):
    """TODO: use the SAME scoring function as Step 3.
    Return hard_violations, soft_penalty, unplaced_events."""
    raise NotImplementedError


def check_same_events(baseline, step3, scenario_name):
    """Fairness check: both timetables must cover the same events."""
    if {e[0] for e in baseline} != {e[0] for e in step3}:
        raise ValueError(f"{scenario_name}: methods scheduled different events.")


def main():
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    rows = []
    for name in ["fixture_1", "fixture_2", "fixture_3", "fixture_4", "fixture_5"]:  # TODO
        courses, rooms, timeslots = load_scenario(name)
        base = first_fit_timetable(courses, rooms, timeslots)
        step3 = load_step3_timetable(name)
        check_same_events(base, step3, name)
        for method, tt in (("First-fit baseline", base), ("Step 3 method", step3)):
            hard, soft, unplaced = score(tt, courses, rooms, timeslots)
            rows.append({"scenario": name, "method": method,
                         "hard_violations": hard, "soft_penalty": soft,
                         "unplaced": unplaced})
    metrics = pd.DataFrame(rows)
    metrics.to_csv(REPORT_DIR / "step4_baseline_metrics.csv", index=False)
    print(metrics.to_string(index=False))
    print("STEP 4 COMPLETED")
    return metrics


if __name__ == "__main__":
    main()