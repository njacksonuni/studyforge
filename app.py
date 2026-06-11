"""StudyForge — dummy prototype entry point.

Run with:  streamlit run app.py
"""

import streamlit as st

from studyforge import state

st.set_page_config(
    page_title="StudyForge",
    page_icon="📚",
    layout="wide",
)

state.init()

nav = st.navigation(
    [
        st.Page("ui/new_session.py", title="New Session", icon="📝", default=True),
        st.Page("ui/review.py", title="Review", icon="✅"),
        st.Page("ui/library.py", title="Library", icon="📖"),
        st.Page("ui/study_papers.py", title="Study Papers", icon="🎓"),
    ]
)

state.sidebar()
nav.run()
