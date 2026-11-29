import unittest
from pathlib import Path

import pandas as pd

from src.product_schedule import generate_timetable, validate_inputs

DATA = Path(__file__).resolve().parent / "data"


def load():
    return (pd.read_csv(DATA / "courses.csv"), pd.read_csv(DATA / "rooms.csv"),
            pd.read_csv(DATA / "timeslots.csv"))


class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.courses, self.rooms, self.slots = load()

    def test_normal(self):
        validate_inputs(self.courses, self.rooms, self.slots)

    def test_boundaries(self):
        self.courses.loc[0, "weekly_sessions"] = 1
        self.courses.loc[1, "weekly_sessions"] = 4
        self.courses.loc[0, "duration_slots"] = 2
        validate_inputs(self.courses, self.rooms, self.slots)

    def test_invalid_values(self):
        self.rooms.loc[0, "capacity"] = -5
        with self.assertRaises(ValueError):
            validate_inputs(self.courses, self.rooms, self.slots)
        self.courses.loc[0, "weekly_sessions"] = 9
        with self.assertRaises(ValueError):
            validate_inputs(self.courses, self.rooms, self.slots)

    def test_missing_column(self):
        with self.assertRaises(ValueError):
            validate_inputs(self.courses.drop(columns=["students"]),
                            self.rooms, self.slots)

    def test_generate_sample_data(self):
        result = generate_timetable(self.courses, self.rooms, self.slots)
        self.assertEqual(result["hard_violations"], 0)
        self.assertEqual(result["unplaced"], 0)
        self.assertEqual(len(result["timetable"]), 8)


if __name__ == "__main__":
    unittest.main()
