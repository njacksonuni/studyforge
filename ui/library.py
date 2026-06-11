"""Page 3 — Library: browse finals by course/date, search, filter by marker, download."""

import streamlit as st

from studyforge import mock_data, state

st.title("📖 Library")
st.caption("All finalized session documents. Search is full-text (FTS5 in the full version — simple matching in this demo).")

# --- filters ---------------------------------------------------------------
f1, f2 = st.columns([1, 2])
with f1:
    course_filter = st.selectbox(
        "Course",
        [{"id": 0, "name": "All courses"}] + st.session_state.courses,
        format_func=lambda c: c["name"],
    )
with f2:
    query = st.text_input("🔎 Full-text search", placeholder="e.g. coherence, TEI, JOIN, fonema …")

marker_filter = st.segmented_control(
    "Only sessions containing markers:",
    options=["⭐ important", "❓ question", "🎯 exam"],
    selection_mode="multi",
)
wanted_markers = {m.split(" ")[1] for m in (marker_filter or [])}

# --- result list -----------------------------------------------------------


def final_doc_for(session_id: int) -> str | None:
    if session_id in mock_data.FINAL_DOCS:
        return mock_data.FINAL_DOCS[session_id]
    if session_id == st.session_state.active_session_id and st.session_state.finalized:
        return state.build_final_doc(state.build_merged_text())
    return None


results = []
for sess in mock_data.SESSIONS:
    if course_filter["id"] and sess["course_id"] != course_filter["id"]:
        continue
    doc = final_doc_for(sess["id"])
    if doc is None:
        continue
    if query and query.lower() not in doc.lower():
        continue
    if wanted_markers and not wanted_markers.issubset(set(mock_data.SESSION_MARKERS.get(sess["id"], []))):
        continue
    results.append((sess, doc))

st.caption(f"**{len(results)}** session document(s) found")

for sess, doc in sorted(results, key=lambda r: r[0]["date"], reverse=True):
    cname = mock_data.course_name(sess["course_id"], st.session_state.courses)
    with st.expander(f"📄 {sess['date']} · **{sess['title']}** — {cname}"):
        st.markdown(doc.replace("\n", "  \n"))
        st.download_button(
            "⬇️ Download Markdown",
            doc,
            file_name=f"{sess['date']}_{sess['title'][:30].strip()}.md",
            mime="text/markdown",
            key=f"dl{sess['id']}",
        )

if not results:
    st.info("No documents match your filters. The active session (05 — Topic Modeling) only appears here after you finalize it on the Review page.")
