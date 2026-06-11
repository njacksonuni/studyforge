"""Page 2 — Review: accept/reject every suggestion, live merged preview, finalize."""

import time

import streamlit as st

from studyforge import mock_data, state

st.title("✅ Review")
session = next(s for s in mock_data.SESSIONS if s["id"] == st.session_state.active_session_id)
course = mock_data.course_name(st.session_state.active_course_id, st.session_state.courses)
st.caption(f"**{course}** · {session['title']} · {session['date']}")

if not st.session_state.processed:
    st.info("No processed session yet — go to **New Session** and hit *Process*.")
    st.page_link("ui/new_session.py", label="➡️ New Session", icon="📝")
    st.stop()

statuses = st.session_state.sugg_status
pending = sum(1 for v in statuses.values() if v == "pending")
accepted = sum(1 for v in statuses.values() if v == "accepted")
rejected = sum(1 for v in statuses.values() if v == "rejected")

m1, m2, m3 = st.columns(3)
m1.metric("Pending", pending)
m2.metric("Accepted", accepted)
m3.metric("Rejected", rejected)

b1, b2, b3 = st.columns(3)
if b1.button("✅ Accept all", use_container_width=True):
    for k in statuses:
        statuses[k] = "accepted"
    st.rerun()
if b2.button("❌ Reject all", use_container_width=True):
    for k in statuses:
        statuses[k] = "rejected"
    st.rerun()
if b3.button("↩️ Reset", use_container_width=True):
    for k in statuses:
        statuses[k] = "pending"
    st.session_state.finalized = False
    st.rerun()

col_sugg, col_preview = st.columns([1, 1])

# --- suggestion list -------------------------------------------------------
with col_sugg:
    st.subheader("Suggestions")
    for s in mock_data.SUGGESTIONS:
        status = statuses[s["id"]]
        icon = {"pending": "🟡", "accepted": "🟢", "rejected": "🔴"}[status]
        if s["type"] == "correction":
            badge = f":blue-badge[✏️ correction · {s['lang']}]"
            header = f"{icon} {s['original']} → {s['proposed']}"
        else:
            badge = ":orange-badge[🧩 insertion]"
            header = f"{icon} Insert content from {s['source']}"
        with st.container(border=True):
            st.markdown(badge)
            st.markdown(f"**{header}**")
            if s["type"] == "correction":
                st.caption(f"{s['reason']} · _{s['source']}_")
            else:
                st.caption(f"{s['reason']}")
                st.markdown(f"> {s['proposed']}")
            a, r = st.columns(2)
            if a.button("Accept", key=f"acc{s['id']}", use_container_width=True,
                        disabled=status == "accepted"):
                statuses[s["id"]] = "accepted"
                st.rerun()
            if r.button("Reject", key=f"rej{s['id']}", use_container_width=True,
                        disabled=status == "rejected"):
                statuses[s["id"]] = "rejected"
                st.rerun()

# --- live preview ----------------------------------------------------------
with col_preview:
    st.subheader("Merged preview")
    st.caption("Updates live as you accept/reject. Inserted content stays visibly tagged with its source.")
    merged = state.build_merged_text()
    with st.container(border=True, height=420):
        st.markdown(merged.replace("\n", "  \n"))

    st.divider()
    if st.button("🏁 Finalize session", type="primary", use_container_width=True,
                 disabled=pending > 0,
                 help="Enabled once every suggestion is accepted or rejected."):
        with st.status("Finalizing…", expanded=True) as fs:
            st.write("🖍️ Scanning merged text for markers (!! / ?? / #exam + colors)…")
            time.sleep(0.7)
            st.write("💾 Saving v1 (original), v2 (suggestions), v3 (final) — v1 is immutable")
            time.sleep(0.7)
            st.write("🔎 Updating FTS5 index · 📄 writing Markdown to course folder")
            time.sleep(0.5)
            fs.update(label="Session finalized (simulated)", state="complete")
        st.session_state.finalized = True
    if pending > 0:
        st.caption(f"⏳ {pending} suggestion(s) still pending — decide on all of them to finalize.")

# --- final document --------------------------------------------------------
if st.session_state.finalized:
    st.divider()
    st.subheader("📄 Final document (v3)")
    final_doc = state.build_final_doc(state.build_merged_text())
    st.markdown(final_doc.replace("\n", "  \n"))
    st.download_button(
        "⬇️ Download as Markdown",
        final_doc,
        file_name="2026-05-12_topic-modeling_final.md",
        mime="text/markdown",
    )
