"""Compare a first-fit baseline with the GA on the default data, using the same events and the same score()."""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ga_timetable import SEED, make_events, run_ga, score

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
REPORTS = DATA / "reports"


def first_fit(events, rooms, slots):
    """Baseline: events in a fixed order, each placed in the first (slot, room) that adds no hard violation."""
    timetable = [None] * len(events)
    for i in range(len(events)):
        base_hard = score(timetable, events, rooms, slots)[0]
        placed = False
        for start in range(len(slots)):
            for room in range(len(rooms)):
                timetable[i] = (start, room)
                if score(timetable, events, rooms, slots)[0] == base_hard:
                    placed = True
                    break
            if placed:
                break
        if not placed:
            timetable[i] = None
    return timetable


def main():
    courses = pd.read_csv(DATA / "courses.csv")
    rooms = pd.read_csv(DATA / "rooms.csv")
    slots = pd.read_csv(DATA / "timeslots.csv")
    events = make_events(courses)

    baseline = first_fit(events, rooms, slots)
    result = run_ga(events, rooms, slots, seed=SEED)
    best = result[0] if isinstance(result, tuple) else result

    rows = []
    for name, timetable in (("First-fit baseline", baseline), (f"GA (seed {SEED})", best)):
        hard, soft, unplaced = score(timetable, events, rooms, slots)
        rows.append({"method": name, "hard_violations": hard,
                     "soft_penalty": soft, "unplaced_events": unplaced})
    table = pd.DataFrame(rows)
    print(f"Events: {len(events)}, rooms: {len(rooms)}, timeslots: {len(slots)}")
    print(table.to_string(index=False))
    REPORTS.mkdir(parents=True, exist_ok=True)
    table.to_csv(REPORTS / "step7_ga_vs_baseline.csv", index=False)
    print("Saved: data/reports/step7_ga_vs_baseline.csv")


if __name__ == "__main__":
    main()
