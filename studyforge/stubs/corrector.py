"""Spell/grammar correction across DE/EN/ES with code-switching. [STUB]

Future contract
---------------
- lingua-language-detector segments the text by language, including
  mid-sentence DE/EN/ES switches; segments shorter than ~3 words
  inherit the sentence's dominant language.
- Each segment goes to a *local* LanguageTool server (separate Java
  process, auto-started with the app) with the matching language code.
- Output: suggestion objects {pos, original, fix, reason} — nothing
  is ever auto-applied; the user approves each change in the Review UI.
"""


def segment_by_language(text: str) -> list[dict]:
    """Return [{'text': str, 'lang': 'de'|'en'|'es', 'start': int}]."""
    raise NotImplementedError("Dummy prototype — lingua not wired up yet.")


def check_segment(text: str, lang: str) -> list[dict]:
    """Return LanguageTool suggestions for one language segment."""
    raise NotImplementedError("Dummy prototype — LanguageTool not wired up yet.")
