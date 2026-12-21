# Interactive Science Exam Platform (Prep 1)

An interactive, modular web application built with **Python** and **Streamlit** designed for Preparatory 1 Science students and educators.

## Features
- **Modular Question Bank:** Curriculum-aligned questions separated cleanly into unit modules (`science_data.py`, `unit2_data.py`, `unit3_data.py`, `unit4_data.py`).
- **Dynamic Quiz Generation:** Randomized question selection using `random.sample` and state management via `st.session_state`.
- **Instant Grading & Feedback:** Automated scoring with detailed correct-answer explanations and student name tracking.