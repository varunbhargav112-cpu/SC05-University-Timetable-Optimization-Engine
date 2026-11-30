import sys
import pandas as pd

REF = "data/reports/step5_ui_reference_timetable.csv"
APP = "data/reports/step6_ui_timetable.csv"
COLS = ["course", "session", "status", "room", "start_slot", "end_slot"]

ref = pd.read_csv(REF)
app = pd.read_csv(APP)
missing = [c for c in COLS if c not in ref.columns or c not in app.columns]
if missing:
    sys.exit(f"FAIL: missing columns {missing}")
ref = ref[COLS].reset_index(drop=True).astype(str)
app = app[COLS].reset_index(drop=True).astype(str)
if ref.shape != app.shape:
    sys.exit(f"FAIL: shapes differ {ref.shape} vs {app.shape}")
bad = (ref != app).any(axis=1)
if bad.any():
    sys.exit(f"FAIL: rows differ at {list(ref.index[bad])}")
print("PASS: all", len(ref), "rows (course, room, slots) match.")