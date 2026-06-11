"""Session-state helpers for the dummy prototype.

Everything the UI 'does' lives in st.session_state so the app feels
alive across pages without any real backend. The merge and marker
logic below is real (it genuinely transforms the text) — only the
*inputs* are mocked.
"""

import re
import copy

import streamlit as st

from studyforge import mock_data


def init() -> None:
    """Initialize session state once. Pre-loads a processed demo session
    so every page looks alive on first visit."""
    if "initialized" in st.session_state:
        return
    st.session_state.initialized = True

    st.session_state.courses = copy.deepcopy(mock_data.COURSES)

    # The "active" session being worked on (demo session 05 — Topic Modeling)
    st.session_state.active_session_id = 3
    st.session_state.active_course_id = 1
    st.session_state.raw_note = mock_data.RAW_NOTE
    st.session_state.processed = True  # pre-processed so Review works immediately
    st.session_state.finalized = False

    # suggestion id -> "pending" | "accepted" | "rejected"
    st.session_state.sugg_status = {s["id"]: "pending" for s in mock_data.SUGGESTIONS}

    # course id -> compiled study paper text (filled by Study Papers page)
    st.session_state.compiled = {}


def reset_pipeline(raw_note: str, course_id: int) -> None:
    """Called by the New Session 'Process' button: start a fresh review round."""
    st.session_state.raw_note = raw_note
    st.session_state.active_course_id = course_id
    st.session_state.processed = True
    st.session_state.finalized = False
    st.session_state.sugg_status = {s["id"]: "pending" for s in mock_data.SUGGESTIONS}


def build_merged_text() -> str:
    """Apply all *accepted* suggestions to the raw note.

    Corrections are exact-substring replacements; insertions add a
    source-tagged blockquote after their anchor line.
    """
    text = st.session_state.raw_note
    statuses = st.session_state.sugg_status

    for s in mock_data.SUGGESTIONS:
        if statuses.get(s["id"]) != "accepted":
            continue
        if s["type"] == "correction":
            text = text.replace(s["original"], s["proposed"])

    lines = text.split("\n")
    for s in mock_data.SUGGESTIONS:
        if statuses.get(s["id"]) != "accepted" or s["type"] != "insertion":
            continue
        for i, line in enumerate(lines):
            if s["anchor"] in line:
                lines.insert(i + 1, f"> 🧩 {s['proposed']}")
                break
    return "\n".join(lines)


# --- marker engine (working demo implementation over plain text) ----------

_MARKER_SECTIONS = [
    ("important", "⭐ IMPORTANT", r"!!"),
    ("question", "❓ DIDN'T UNDERSTAND", r"\?\?"),
    ("exam", "🎯 EXAM-RELEVANT", r"#exam"),
]


def extract_markers(text: str) -> dict[str, list[str]]:
    """Scan merged text for !! / ?? / #exam lines (run AFTER acceptance)."""
    found: dict[str, list[str]] = {"important": [], "question": [], "exam": []}
    for line in text.split("\n"):
        for key, _title, pattern in _MARKER_SECTIONS:
            if re.search(pattern, line):
                clean = re.sub(r"(!!|\?\?|#exam)", "", line).strip()
                if clean:
                    found[key].append(clean)
    return found


def build_final_doc(merged_text: str) -> str:
    """Final document = merged text (markers stripped) + three marker sections."""
    markers = extract_markers(merged_text)
    body = "\n".join(
        re.sub(r"\s*(!!|\?\?(?!\w)|#exam)\s*", " ", line).rstrip()
        for line in merged_text.split("\n")
    )
    parts = [body, "\n---"]
    for key, title, _pattern in _MARKER_SECTIONS:
        parts.append(f"## {title}")
        items = markers[key] or ["(none)"]
        parts.extend(f"- {item}" for item in items)
        parts.append("")
    return "\n".join(parts)


def sidebar() -> None:
    """Shared sidebar: demo badge + simulated service health checks."""
    with st.sidebar:
        st.markdown("### 📚 StudyForge")
        st.caption(f"v{__import__('studyforge').__version__}")
        st.warning("🧪 **DEMO MODE** — all data is simulated, no real connections.")
        st.markdown("**Service status** *(simulated)*")
        st.markdown(
            "- 🔴 OneNote COM — not connected\n"
            "- 🔴 LanguageTool (Java) — not running\n"
            "- 🔴 Ollama (llama3.1:8b) — not running\n"
            "- 🔴 SQLite + FTS5 — no database"
        )
        st.caption("In the full version these turn green when each local service is detected.")
