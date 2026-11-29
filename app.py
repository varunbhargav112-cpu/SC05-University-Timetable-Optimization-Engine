"""SC05 Product V1. Run with: python -m streamlit run app.py"""
from pathlib import Path

import pandas as pd
import streamlit as st

from src.product_schedule import generate_timetable

DATA = Path(__file__).resolve().parent / "data"

st.set_page_config(page_title="SC05 Timetable Optimizer - Product V1")
st.title("University Timetable Optimization Engine: Product V1")
st.write("Provide courses, rooms and timeslots. The saved Genetic Algorithm "
         "builds a weekly timetable.")
st.warning("Draft output. A timetable officer should review it before use.")

use_sample = st.checkbox("Use the sample CSV files from the data folder", True)
frames = {}
if use_sample:
    try:
        for name in ("courses", "rooms", "timeslots"):
            frames[name] = pd.read_csv(DATA / f"{name}.csv")
    except Exception as error:
        st.error(f"Sample files could not be loaded: {error}")
        st.stop()
else:
    for name in ("courses", "rooms", "timeslots"):
        uploaded = st.file_uploader(f"Upload {name}.csv", type="csv", key=name)
        if uploaded is not None:
            try:
                frames[name] = pd.read_csv(uploaded)
            except Exception as error:
                st.error(f"{name}.csv could not be read: {error}")
                st.stop()

for name, frame in frames.items():
    with st.expander(f"Preview {name}"):
        st.dataframe(frame)

if st.button("Generate timetable"):
    if len(frames) < 3:
        st.error("Upload all three files first: courses, rooms and timeslots.")
    else:
        try:
            result = generate_timetable(frames["courses"], frames["rooms"],
                                        frames["timeslots"])
        except ValueError as error:
            st.error(str(error))
        except Exception as error:
            st.error(f"The timetable could not be generated: {error}")
        else:
            st.subheader("Timetable")
            st.dataframe(result["timetable"])
            col1, col2, col3 = st.columns(3)
            col1.metric("Hard violations (clashes)", result["hard_violations"])
            col2.metric("Soft penalty", result["soft_penalty"])
            col3.metric("Unplaced events", result["unplaced"])
            if result["hard_violations"] == 0:
                st.success("No clashes: every event has a valid room and slot.")
            else:
                st.error("Some constraints are still violated. Review the "
                         "timetable and the input data.")
            st.caption(result["notice"])
            st.download_button("Download timetable as CSV",
                               result["timetable"].to_csv(index=False)
                               .encode("utf-8"),
                               file_name="step5_timetable.csv",
                               mime="text/csv")

with st.expander("How this works"):
    st.write("Inputs are validated, then the saved GA (fixed seed 42) builds "
             "the timetable. No training or tuning runs in this app.")