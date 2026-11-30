import pandas as pd
from src.product_schedule import generate_timetable

c = pd.read_csv("data/courses.csv")
r = pd.read_csv("data/rooms.csv")
s = pd.read_csv("data/timeslots.csv")
res = generate_timetable(c, r, s)
res["timetable"].to_csv("data/reports/step5_ui_reference_timetable.csv", index=False)
print("hard", res["hard_violations"], "soft", res["soft_penalty"], "unplaced", res["unplaced"])
print("Saved data/reports/step5_ui_reference_timetable.csv")