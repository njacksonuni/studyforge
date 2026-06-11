"""Page 4 — Study Papers: compile all sessions of a course into one study paper."""

import time

import streamlit as st

from studyforge import mock_data, state

st.title("🎓 Study Papers")
st.caption(
    "Compiles every finalized session of a course into one study paper — "
    "hierarchical summarization via local Ollama in the full version (simulated here)."
)

course = st.selectbox(
    "Course",
    [c for c in st.session_state.courses if mock_data.sessions_for_course(c["id"])],
    format_func=lambda c: c["name"],
)
sessions = mock_data.sessions_for_course(course["id"])
st.markdown(f"**{len(sessions)} sessions** will be compiled:")
for s in sessions:
    st.markdown(f"- {s['date']} · {s['title']}")

st.info(
    "Hard rules: `#exam` and `!!` content is **never summarized away** · "
    "`??` items go into a *Review these concepts* section · "
    "compilation is always hierarchical (never the whole semester in one prompt).",
    icon="📐",
)

if st.button("🧠 Compile study paper", type="primary", use_container_width=True):
    progress = st.progress(0, text="Starting…")
    with st.status("Compiling (simulated Ollama, llama3.1:8b)…", expanded=True) as cs:
        for i, s in enumerate(sessions, start=1):
            st.write(f"Pass 1 — summarizing session {i}/{len(sessions)}: *{s['title']}* (marker-weighted)")
            progress.progress(int(i / (len(sessions) + 1) * 100), text=f"Session {i}/{len(sessions)}")
            time.sleep(0.6)
        st.write("Pass 2 — merging core points into the study paper…")
        progress.progress(95, text="Merging core points…")
        time.sleep(0.8)
        progress.progress(100, text="Done")
        cs.update(label="Study paper compiled (demo content)", state="complete")
    st.session_state.compiled[course["id"]] = mock_data.STUDY_PAPERS.get(
        course["id"], "_No demo study paper for this course yet._"
    )

paper = st.session_state.compiled.get(course["id"])
if paper:
    st.divider()
    st.markdown(paper)
    d1, d2 = st.columns(2)
    d1.download_button(
        "⬇️ Download Markdown",
        paper,
        file_name=f"study_paper_{course['name'].replace(' ', '_')}.md",
        mime="text/markdown",
        use_container_width=True,
    )
    d2.button(
        "⬇️ Download DOCX",
        disabled=True,
        help="Available in the full version (python-docx export).",
        use_container_width=True,
    )
