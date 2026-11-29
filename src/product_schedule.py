"""SC05 Product V1: input validation and timetable generation for the app.

The app calls generate_timetable(); it runs the saved GA method from
src/ga_timetable.py with a fixed seed. Nothing is trained or tuned here.
"""
import pandas as pd

from src.ga_timetable import (SEED, make_events, run_ga, score,
                              timetable_to_frame)

REQUIRED = {
    "courses": ["course_id", "cohort_id", "faculty_id", "weekly_sessions",
                "duration_slots", "required_room_type", "students"],
    "rooms": ["room_id", "capacity", "room_type"],
    "timeslots": ["slot_id", "day", "time", "preferred"],
}
ROOM_TYPES = ["classroom", "lab"]
NOTICE = ("Draft timetable from a heuristic Genetic Algorithm. "
          "A timetable officer should review it before use.")


def _need_columns(df, name):
    if df is None or len(df) == 0:
        raise ValueError(f"{name}: the file is empty.")
    missing = [c for c in REQUIRED[name] if c not in df.columns]
    if missing:
        raise ValueError(f"{name}: missing column(s) {missing}.")


def _need_numbers(df, name, column, minimum, maximum=None):
    values = pd.to_numeric(df[column], errors="coerce")
    if values.isna().any():
        raise ValueError(f"{name}.{column}: every value must be a number.")
    if (values < minimum).any() or (maximum is not None
                                    and (values > maximum).any()):
        limit = f"{minimum} to {maximum}" if maximum else f"at least {minimum}"
        raise ValueError(f"{name}.{column}: values must be {limit}.")


def validate_inputs(courses, rooms, slots):
    """Raise ValueError with a clear message if the inputs are unusable."""
    for df, name in ((courses, "courses"), (rooms, "rooms"),
                     (slots, "timeslots")):
        _need_columns(df, name)
    if not courses["course_id"].is_unique:
        raise ValueError("courses.course_id: values must be unique.")
    if not rooms["room_id"].is_unique:
        raise ValueError("rooms.room_id: values must be unique.")
    if not slots["slot_id"].is_unique:
        raise ValueError("timeslots.slot_id: values must be unique.")
    _need_numbers(courses, "courses", "weekly_sessions", 1, 4)
    _need_numbers(courses, "courses", "duration_slots", 1, 2)
    _need_numbers(courses, "courses", "students", 1)
    _need_numbers(rooms, "rooms", "capacity", 1)
    if not courses["required_room_type"].isin(ROOM_TYPES).all():
        raise ValueError("courses.required_room_type: use classroom or lab.")
    if not rooms["room_type"].isin(ROOM_TYPES).all():
        raise ValueError("rooms.room_type: use classroom or lab.")
    if not slots["preferred"].isin(["yes", "no"]).all():
        raise ValueError("timeslots.preferred: use yes or no.")
    if not set(courses["required_room_type"]).issubset(set(rooms["room_type"])):
        raise ValueError("A course needs a room type that no room provides.")


def generate_timetable(courses, rooms, slots):
    """Validate, run the saved GA method and return a readable result."""
    validate_inputs(courses, rooms, slots)
    courses = courses.copy()
    for col in ("weekly_sessions", "duration_slots", "students"):
        courses[col] = pd.to_numeric(courses[col]).astype(int)
    rooms = rooms.copy()
    rooms["capacity"] = pd.to_numeric(rooms["capacity"]).astype(int)
    events = make_events(courses)
    timetable, history = run_ga(events, rooms, slots, seed=SEED)
    hard, soft, unplaced = score(timetable, events, rooms, slots)
    return {"timetable": timetable_to_frame(timetable, events, rooms, slots),
            "hard_violations": hard, "soft_penalty": soft,
            "unplaced": unplaced, "history": history, "notice": NOTICE}