"""Gap-filling from lecture PPTX/PDF based on references in the notes. [STUB]

Future contract
---------------
- Regex over the notes for trilingual references:
  ``slide|Folie|diapositiva N`` and ``p.|page|Seite|página N``.
- Target heuristic: default source = the session PPTX; if
  ``book|Buch|libro`` appears nearby, target the uploaded PDF instead.
- Pull the referenced content (python-pptx / pymupdf) and emit
  insertion suggestions, always visibly tagged ``[from slide N: ...]``
  so auto-added content is distinguishable from the user's own notes.
"""


def find_references(text: str) -> list[dict]:
    """Return [{'kind': 'slide'|'page', 'number': int, 'target': 'pptx'|'pdf', 'pos': int}]."""
    raise NotImplementedError("Dummy prototype — reference scanner not wired up yet.")


def extract_content(reference: dict, pptx_path: str | None, pdf_path: str | None) -> str:
    """Return the text content of the referenced slide/page."""
    raise NotImplementedError("Dummy prototype — PPTX/PDF readers not wired up yet.")
