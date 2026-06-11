"""Page 1 — New Session: pick course, get notes in, upload slides, process."""

import time

import streamlit as st

from studyforge import mock_data, state

st.title("📝 New Session")
st.caption("Pick a course, pull in your OneNote notes (or paste them), add the lecture files, and process.")

# --- course picker ---------------------------------------------------------
col_course, col_add = st.columns([3, 1], vertical_alignment="bottom")
with col_course:
    course = st.selectbox(
        "Course",
        st.session_state.courses,
        format_func=lambda c: c["name"],
    )
with col_add:
    with st.popover("➕ Add course", use_container_width=True):
        new_name = st.text_input("Course name", key="new_course_name")
        if st.button("Add", key="add_course_btn") and new_name.strip():
            next_id = max(c["id"] for c in st.session_state.courses) + 1
            st.session_state.courses.append({"id": next_id, "name": new_name.strip()})
            st.rerun()

# --- note input ------------------------------------------------------------
tab_onenote, tab_paste = st.tabs(["🗒️ OneNote page", "📋 Paste text"])

with tab_onenote:
    st.warning(
        "⚠️ **OneNote is not running** (or COM access failed). Showing demo data — "
        "in the full version this tree comes live from your notebooks. "
        "You can always fall back to the *Paste text* tab.",
        icon="🔌",
    )
    c1, c2, c3 = st.columns(3)
    with c1:
        notebook = st.selectbox("Notebook", list(mock_data.ONENOTE_TREE.keys()))
    with c2:
        section = st.selectbox("Section", list(mock_data.ONENOTE_TREE[notebook].keys()))
    with c3:
        page = st.selectbox("Page", mock_data.ONENOTE_TREE[notebook][section])
    st.caption("Access is strictly **read-only** — StudyForge never writes to OneNote.")
    with st.expander("Preview of the selected page (demo content)"):
        st.text(mock_data.RAW_NOTE)
        st.markdown("**Detected highlight colors → markers:**")
        for cm in mock_data.COLOR_MARKERS:
            st.markdown(f"- 🖍️ *{cm['color']}* → `{cm['maps_to']}` — “{cm['text']}”")
    note_text = mock_data.RAW_NOTE

with tab_paste:
    pasted = st.text_area(
        "Paste your class notes here",
        value=mock_data.RAW_NOTE,
        height=280,
        help="Fallback when OneNote isn't available. Mixed DE/EN/ES is fine.",
    )
    note_text = pasted or mock_data.RAW_NOTE

# --- lecture files ---------------------------------------------------------
st.subheader("Lecture files")
c_pptx, c_pdf = st.columns(2)
with c_pptx:
    pptx_file = st.file_uploader("Lecture slides (PPTX)", type=["pptx"])
    if pptx_file:
        st.success(f"📊 {pptx_file.name} — will be used for `slide / Folie / diapositiva N` references")
    else:
        st.caption("Demo assumes: `topic_modeling_lecture05.pptx`")
with c_pdf:
    pdf_file = st.file_uploader("Course book / reader (PDF, optional)", type=["pdf"])
    if pdf_file:
        st.success(f"📕 {pdf_file.name} — will be used for `p. / Seite / página N` references near 'book/Buch/libro'")
    else:
        st.caption("Demo assumes: `blei_topic_models.pdf`")

st.divider()

# --- process ---------------------------------------------------------------
if st.button("🚀 Process session", type="primary", use_container_width=True):
    with st.status("Processing notes…", expanded=True) as status:
        st.write("🌍 Detecting languages (lingua) — found **DE / EN / ES**, incl. mid-sentence switches")
        time.sleep(0.8)
        st.write("✏️ Grammar & spell check (LanguageTool, local) — **6 corrections** suggested")
        time.sleep(0.8)
        st.write("🧩 Scanning for slide/page references — found **Folie 6** (PPTX) and **p. 12 libro** (PDF), **2 insertions** suggested")
        time.sleep(0.8)
        st.write("🖍️ Reading highlight colors — 2 color-derived markers queued")
        time.sleep(0.5)
        status.update(label="Processing complete — 8 suggestions waiting for your review", state="complete")
    state.reset_pipeline(note_text, course["id"])
    st.success("Done! Nothing was changed automatically — every suggestion needs your approval.")
    st.page_link("ui/review.py", label="➡️ Go to Review", icon="✅")
