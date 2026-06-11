"""OneNote ingestion via COM (pywin32) — READ-ONLY. [STUB]

Future contract
---------------
- Enumerate notebooks -> sections -> pages through the OneNote 2016
  desktop COM interface (``win32com.client.Dispatch("OneNote.Application")``).
- Fetch page content as XML (``GetPageContent``), parse out:
  plain text, paragraph structure, highlight colors, font colors.
- Map colors -> markers via user config (e.g. yellow -> ``!!``,
  red -> ``#exam``).
- NEVER call any update/write method — originals are sacred.

Gotchas (from the brief)
------------------------
- OneNote desktop must be running; detect failure and degrade
  gracefully to the paste field in the UI.
- Real pages (tables, indents, mixed colors) produce far messier XML
  than clean test pages — test against real notes early.
"""


def is_onenote_available() -> bool:
    """Return True if the OneNote COM interface can be reached."""
    raise NotImplementedError("Dummy prototype — OneNote COM not wired up yet.")


def list_notebook_tree() -> dict:
    """Return {notebook: {section: [page_title, ...]}}."""
    raise NotImplementedError("Dummy prototype — OneNote COM not wired up yet.")


def read_page(page_id: str) -> dict:
    """Return {'text': str, 'paragraphs': [...], 'color_markers': [...]}."""
    raise NotImplementedError("Dummy prototype — OneNote COM not wired up yet.")
