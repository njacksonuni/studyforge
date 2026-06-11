"""Semester study-paper compiler via local Ollama. [STUB]

Future contract
---------------
- Hierarchical summarization against Ollama at localhost:11434
  (llama3.1:8b, fallback mistral-nemo):
  pass 1 — each session's final doc -> core points (marker-weighted);
  pass 2 — merge all core points -> one study paper per course.
- Never compile a whole semester in one prompt (context limits);
  always hierarchical.
- Hard rules: ``#exam`` / ``!!`` content is never summarized away;
  ``??`` items are collected into a "Review these concepts" section.
- Export as Markdown and DOCX (python-docx).
"""


def summarize_session(final_doc: str, markers: list[dict]) -> str:
    """Pass 1: one session -> marker-weighted core points."""
    raise NotImplementedError("Dummy prototype — Ollama not wired up yet.")


def compile_course(core_points: list[str], course_name: str) -> str:
    """Pass 2: merge core points -> study paper (Markdown)."""
    raise NotImplementedError("Dummy prototype — Ollama not wired up yet.")


def export_docx(markdown_text: str, out_path: str) -> None:
    raise NotImplementedError("Dummy prototype — python-docx export not wired up yet.")
