from pathlib import Path
import runpy
import streamlit as st

st.session_state["course"] = "ROBO"
st.session_state["selected_course_tab"] = "ROBO"
st.session_state["_course_page"] = "ROBO"
runpy.run_path(str(Path(__file__).with_name("01_coding_companion.py")), run_name="__main__")
