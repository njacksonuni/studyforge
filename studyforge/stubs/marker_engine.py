"""Importance-marker extraction. [STUB — a working demo version lives in
``studyforge.state`` for the prototype; this module will replace it.]

Future contract
---------------
- Runs AFTER the user has accepted/rejected suggestions, over the
  merged text.
- Detects ``!!`` (important), ``??`` (didn't understand), ``#exam``
  (exam-relevant), plus markers derived from OneNote highlight colors.
- Appends three sections to the final document: IMPORTANT,
  DIDN'T UNDERSTAND, EXAM-RELEVANT.
- Stores markers in SQLite with their positions for FTS filtering.
"""


def scan(merged_text: str, color_markers: list[dict]) -> list[dict]:
    """Return [{'type': 'important'|'question'|'exam', 'text': str, 'pos': int}]."""
    raise NotImplementedError("Dummy prototype — see studyforge.state for the demo version.")
