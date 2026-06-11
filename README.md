# 📚 StudyForge

**Local-only Windows app that turns messy multilingual class notes into clean, exam-ready study documents.**

StudyForge extracts typed notes from OneNote (strictly read-only), spell/grammar-checks them in
German, English and Spanish — including mid-sentence language switches — fills gaps referenced in
the notes ("slide 6", "p. 12") from the lecture PPTX/PDF, extracts importance markers
(`!!` / `??` / `#exam` + highlight colors), and, after the user approves **every single change**,
produces a clean per-session document. At semester end it compiles all sessions of a course into
one study paper. **No cloud calls — no data ever leaves the machine.**

---

## 🧪 Current status: clickable dummy prototype

This repository currently contains a **UI prototype only**. Everything you see runs on
hand-written mock data so the complete user experience can be reviewed before the real
integrations are built:

| Looks like | Actually is |
|---|---|
| OneNote notebook picker | Fake notebook tree (`studyforge/mock_data.py`) |
| Language detection + LanguageTool corrections | 6 pre-written suggestion objects |
| Gap-filling from PPTX/PDF | 2 pre-written insertion suggestions |
| Accept/Reject + live merged preview | **Real** — genuinely applies your decisions to the text |
| Marker extraction (`!!` `??` `#exam`) | **Real** (simple regex demo in `studyforge/state.py`) |
| Saving v1/v2/v3, FTS5 search | Simulated (in-memory / substring search) |
| Ollama study-paper compilation | Staged fake progress + pre-written papers |

The planned real modules are documented as stubs in [`studyforge/stubs/`](studyforge/stubs/) —
each file describes its future contract from the technical brief.

## ▶️ Running the prototype

Requires Python 3.11+ (Windows).

```
pip install -r requirements.txt
streamlit run app.py
```

Streamlit opens the app at `http://localhost:8501` (single user, localhost only — no auth).

**Suggested demo walk-through:**
1. **New Session** — browse the (fake) OneNote tree or the paste field, note the messy mixed
   DE/EN/ES sample with typos and `Folie 6` / `p. 12 libro` references, hit **Process**.
2. **Review** — accept/reject the corrections and insertions, watch the merged preview update
   live, then **Finalize** to see the marker sections (IMPORTANT / DIDN'T UNDERSTAND /
   EXAM-RELEVANT) appended.
3. **Library** — search the finals, filter by marker type, download Markdown.
4. **Study Papers** — compile a course and download the study paper.

## 🏗️ Planned full-version stack

Python 3.11+ · Windows only · Streamlit (localhost) · pywin32 (OneNote COM, read-only) ·
python-pptx · pymupdf · lingua-language-detector · LanguageTool local server (Java required) ·
Ollama @ localhost:11434 (llama3.1:8b, fallback mistral-nemo) · SQLite + FTS5 · python-docx

## 🗺️ Roadmap (build order)

- [x] Clickable UI prototype with mock data *(this repo)*
- [ ] Readers: PPTX / PDF / paste field
- [ ] OneNote COM reader incl. highlight/font colors (read-only, graceful degradation)
- [ ] Correction pipeline: lingua segmentation → local LanguageTool per language
- [ ] Gap-filler: trilingual reference regex + target heuristic (PPTX vs. PDF)
- [ ] Marker engine incl. color-derived markers
- [ ] Storage: SQLite, immutable v1/v2/v3 versions, FTS5 index, Markdown export
- [ ] Study-paper compiler: hierarchical Ollama summarization + DOCX export

## ⚖️ Principles

- **Originals are sacred** — never write to OneNote; v1 of every session is immutable.
- **Nothing is auto-applied** — every correction and insertion needs explicit user approval.
- **Auto-added content is always visibly tagged** with its source (`[from slide 6: …]`).
- **Exam content survives** — `#exam` / `!!` items are never summarized away.
- **Local only** — no cloud calls, Streamlit bound to localhost.
