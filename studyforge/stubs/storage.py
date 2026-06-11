"""SQLite persistence with FTS5. [STUB]

Future schema (from the brief)
------------------------------
- courses(id, name)
- sessions(id, course_id, date, title)
- documents(id, session_id, version IN {original, suggestions, final},
  content, created_at) — three immutable versions per session:
  v1 original, v2 suggestions, v3 final. v1 is NEVER modified.
- suggestions(id, session_id, type IN {correction, insertion}, pos,
  original, proposed, source_ref, status IN {pending, accepted, rejected})
- markers(id, session_id, type IN {important, question, exam}, text, pos)
- FTS5 virtual table over final documents + markers.

The final document is additionally written as Markdown into a
per-course folder. All text UTF-8.
"""


def save_session(session: dict, versions: dict, suggestions: list, markers: list) -> int:
    raise NotImplementedError("Dummy prototype — SQLite not wired up yet.")


def search(query: str, marker_types: list[str] | None = None) -> list[dict]:
    """Full-text search over finals + markers via FTS5."""
    raise NotImplementedError("Dummy prototype — FTS5 not wired up yet.")
