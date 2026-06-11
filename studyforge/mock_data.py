"""All fake data that drives the dummy prototype.

Nothing in here touches OneNote, LanguageTool, Ollama or a database —
it is hand-written sample content shaped exactly like the objects the
real pipeline will produce, so the UI can be reviewed realistically.
"""

# ---------------------------------------------------------------------------
# Courses & sessions
# ---------------------------------------------------------------------------

COURSES = [
    {"id": 1, "name": "Digital Humanities Methoden"},
    {"id": 2, "name": "Spanish Linguistics"},
    {"id": 3, "name": "Data Management"},
]

SESSIONS = [
    # Digital Humanities Methoden
    {"id": 1, "course_id": 1, "date": "2026-04-14", "title": "01 — Was sind Digital Humanities?"},
    {"id": 2, "course_id": 1, "date": "2026-04-28", "title": "03 — Text encoding & TEI"},
    {"id": 3, "course_id": 1, "date": "2026-05-12", "title": "05 — Topic Modeling"},
    {"id": 4, "course_id": 1, "date": "2026-05-26", "title": "07 — Network analysis"},
    # Spanish Linguistics
    {"id": 5, "course_id": 2, "date": "2026-04-16", "title": "01 — Fonética y fonología"},
    {"id": 6, "course_id": 2, "date": "2026-05-07", "title": "04 — Morfología"},
    {"id": 7, "course_id": 2, "date": "2026-05-28", "title": "07 — Sociolingüística"},
    # Data Management
    {"id": 8, "course_id": 3, "date": "2026-04-15", "title": "01 — Relational model"},
    {"id": 9, "course_id": 3, "date": "2026-05-06", "title": "04 — SQL deep dive"},
    {"id": 10, "course_id": 3, "date": "2026-06-03", "title": "08 — Indexing & FTS"},
]

# ---------------------------------------------------------------------------
# Fake OneNote notebook tree (notebooks -> sections -> pages)
# ---------------------------------------------------------------------------

ONENOTE_TREE = {
    "Uni 2026 Sommersemester": {
        "Digital Humanities": [
            "Sitzung 01 - Einführung",
            "Sitzung 03 - TEI",
            "Sitzung 05 - Topic Modeling",
            "Sitzung 07 - Netzwerke",
        ],
        "Spanish Linguistics": [
            "Clase 01 - Fonética",
            "Clase 04 - Morfología",
            "Clase 07 - Sociolingüística",
        ],
        "Data Management": [
            "Week 01 - Relational model",
            "Week 04 - SQL",
            "Week 08 - Indexing",
        ],
    },
    "Privat": {
        "Rezepte": ["Pasta", "Curry"],
        "Reisen": ["Lissabon 2025"],
    },
}

# ---------------------------------------------------------------------------
# The "active" raw note used by the demo pipeline run.
# Realistically messy: mixed DE/EN/ES, typos, slide/page refs, markers.
# ---------------------------------------------------------------------------

RAW_NOTE = """Sitzung 05 — Topic Modeling (2026-05-12)

Heute haben wir über topic modeling gesprochen. LDA ist ein generatives Modell, dass Themen aus Dokumenten extrahiert. !!
The professor said the assumtion is that each document is a mixture of topics. #exam
La idea basica es que cada palabra pertenece a un tema con cierta probabildad.
Siehe Folie 6 für die Formel.
?? Wie genau funktioniert Gibbs sampling? No entendí la parte de la convergencia.
Preprocessing: stopwords enfernen, lemmatization, tokenization.
Para más detalles ver p. 12 libro.
Hyperparameter alpha und beta steuern die sparsity. !!
Evaluation: choerence score ist besser als perplexity for human interpretability. #exam"""

# Highlight colors the OneNote reader would have found on this page,
# already mapped to markers via the (future) config.
COLOR_MARKERS = [
    {"color": "yellow", "maps_to": "!!", "text": "Hyperparameter alpha und beta steuern die sparsity."},
    {"color": "red", "maps_to": "#exam", "text": "Evaluation: coherence score ist besser als perplexity"},
]

# ---------------------------------------------------------------------------
# Suggestions the pipeline "produced" for RAW_NOTE.
#   corrections: exact-substring replace (original is unique in RAW_NOTE)
#   insertions:  a tagged block inserted after the anchor line
# ---------------------------------------------------------------------------

SUGGESTIONS = [
    {
        "id": 1, "type": "correction", "lang": "DE",
        "original": "Modell, dass Themen",
        "proposed": "Modell, das Themen",
        "reason": "Relative pronoun: 'das' refers to 'Modell' (neuter), not the conjunction 'dass'.",
        "source": "LanguageTool (de-DE)",
    },
    {
        "id": 2, "type": "correction", "lang": "EN",
        "original": "assumtion",
        "proposed": "assumption",
        "reason": "Spelling.",
        "source": "LanguageTool (en-US)",
    },
    {
        "id": 3, "type": "correction", "lang": "ES",
        "original": "La idea basica",
        "proposed": "La idea básica",
        "reason": "Missing accent: 'básica'.",
        "source": "LanguageTool (es)",
    },
    {
        "id": 4, "type": "correction", "lang": "ES",
        "original": "probabildad",
        "proposed": "probabilidad",
        "reason": "Spelling: 'probabilidad'.",
        "source": "LanguageTool (es)",
    },
    {
        "id": 5, "type": "correction", "lang": "DE",
        "original": "stopwords enfernen",
        "proposed": "Stopwords entfernen",
        "reason": "Spelling: 'entfernen'; nouns are capitalized in German.",
        "source": "LanguageTool (de-DE)",
    },
    {
        "id": 6, "type": "correction", "lang": "EN",
        "original": "choerence score",
        "proposed": "coherence score",
        "reason": "Spelling: 'coherence'.",
        "source": "LanguageTool (en-US)",
    },
    {
        "id": 7, "type": "insertion", "lang": "—",
        "anchor": "Siehe Folie 6 für die Formel.",
        "proposed": "[from slide 6: P(w|d) = Σ_t P(w|t) · P(t|d) — each word's probability is the sum over "
                    "topics of (word given topic) times (topic given document).]",
        "reason": "Note references 'Folie 6'; content pulled from session PPTX.",
        "source": "topic_modeling_lecture05.pptx, slide 6",
    },
    {
        "id": 8, "type": "insertion", "lang": "—",
        "anchor": "Para más detalles ver p. 12 libro.",
        "proposed": "[from book p. 12: Convergence of Gibbs sampling is typically assessed by monitoring "
                    "the log-likelihood across iterations; in practice 1000–2000 iterations suffice for LDA.]",
        "reason": "Note references 'p. 12 libro'; 'libro' nearby → target = course PDF.",
        "source": "blei_topic_models.pdf, page 12",
    },
]

# ---------------------------------------------------------------------------
# Pre-written FINAL documents (v3) for the library — keyed by session id.
# The active demo session (id 3) gets its final doc generated live in the
# Review page instead.
# ---------------------------------------------------------------------------

FINAL_DOCS = {
    1: """# 01 — Was sind Digital Humanities? (2026-04-14)

Digital Humanities verbinden geisteswissenschaftliche Fragestellungen mit computergestützten Methoden.
Key fields: distant reading, text mining, digital editions, GIS for history.
La disciplina es inherentemente interdisciplinaria.

---
## ⭐ IMPORTANT
- DH ist keine eigene Disziplin, sondern ein Methodenset.

## ❓ DIDN'T UNDERSTAND
- Unterschied zwischen "digitized" und "born-digital" Quellen?

## 🎯 EXAM-RELEVANT
- Definition nach Burdick et al. (2012).
""",
    2: """# 03 — Text encoding & TEI (2026-04-28)

TEI = Text Encoding Initiative, XML-basierter Standard für digitale Editionen.
[from slide 9: minimal TEI header requires <fileDesc> with title, publication and source statements.]
Elements: <persName>, <placeName>, <date> für Named Entities.

---
## ⭐ IMPORTANT
- TEI-Header ist verpflichtend für valide Dokumente.

## ❓ DIDN'T UNDERSTAND
- (none)

## 🎯 EXAM-RELEVANT
- Struktur des TEI-Headers.
""",
    4: """# 07 — Network analysis (2026-05-26)

Graphen: Knoten (nodes) und Kanten (edges). Gerichtet vs. ungerichtet.
Centrality measures: degree, betweenness, closeness, eigenvector.
[from slide 14: betweenness centrality counts how often a node lies on shortest paths between other nodes.]

---
## ⭐ IMPORTANT
- Wahl des Centrality-Maßes hängt von der Forschungsfrage ab.

## ❓ DIDN'T UNDERSTAND
- Warum eigenvector centrality bei gerichteten Graphen problematisch ist.

## 🎯 EXAM-RELEVANT
- Alle vier Centrality-Maße definieren und unterscheiden können.
""",
    5: """# 01 — Fonética y fonología (2026-04-16)

Fonética estudia los sonidos físicos; fonología, el sistema abstracto.
El español tiene 5 vocales fonológicas, frente a las ~15 del inglés.

---
## ⭐ IMPORTANT
- Distinción fonema vs. alófono.

## ❓ DIDN'T UNDERSTAND
- Transcripción del alófono [β].

## 🎯 EXAM-RELEVANT
- Inventario vocálico del español.
""",
    6: """# 04 — Morfología (2026-05-07)

Morfemas: raíz, afijos (prefijos, sufijos). Flexión vs. derivación.
[from slide 11: la flexión no cambia la categoría gramatical; la derivación sí puede hacerlo.]

---
## ⭐ IMPORTANT
- Flexión vs. derivación.

## ❓ DIDN'T UNDERSTAND
- (none)

## 🎯 EXAM-RELEVANT
- Análisis morfológico completo de una palabra compleja.
""",
    7: """# 07 — Sociolingüística (2026-05-28)

Variación lingüística: diatópica, diastrática, diafásica.
Code-switching ist in bilingualen Communities die Norm, nicht die Ausnahme.

---
## ⭐ IMPORTANT
- Las tres dimensiones de variación.

## ❓ DIDN'T UNDERSTAND
- Diferencia exacta entre diglosia y bilingüismo social.

## 🎯 EXAM-RELEVANT
- Definir code-switching con ejemplos.
""",
    8: """# 01 — Relational model (2026-04-15)

Relations = tables; tuples = rows; attributes = columns.
Keys: primary, foreign, candidate. Integrity constraints enforce consistency.

---
## ⭐ IMPORTANT
- A relation is a *set* — no duplicate tuples, no inherent order.

## ❓ DIDN'T UNDERSTAND
- (none)

## 🎯 EXAM-RELEVANT
- Normal forms 1NF–3NF.
""",
    9: """# 04 — SQL deep dive (2026-05-06)

JOIN types: INNER, LEFT/RIGHT OUTER, FULL, CROSS.
[from slide 7: a LEFT JOIN keeps all rows of the left table and fills missing right-side values with NULL.]
Aggregation with GROUP BY + HAVING; window functions for running totals.

---
## ⭐ IMPORTANT
- HAVING filters groups, WHERE filters rows.

## ❓ DIDN'T UNDERSTAND
- Frame clauses in window functions (ROWS BETWEEN ...).

## 🎯 EXAM-RELEVANT
- Write all JOIN types from memory.
""",
    10: """# 08 — Indexing & FTS (2026-06-03)

B-tree indexes speed up range queries; hash indexes only equality.
SQLite FTS5: virtual table, supports prefix queries and BM25 ranking.

---
## ⭐ IMPORTANT
- Indexes trade write speed for read speed.

## ❓ DIDN'T UNDERSTAND
- How BM25 weighting parameters work.

## 🎯 EXAM-RELEVANT
- When an index is NOT used by the query planner.
""",
}

# Markers per session (for the library filter). The active session's
# markers are extracted live from the merged text.
SESSION_MARKERS = {
    1: ["important", "question", "exam"],
    2: ["important", "exam"],
    3: ["important", "question", "exam"],
    4: ["important", "question", "exam"],
    5: ["important", "question", "exam"],
    6: ["important", "exam"],
    7: ["important", "question", "exam"],
    8: ["important", "exam"],
    9: ["important", "question", "exam"],
    10: ["important", "question", "exam"],
}

# ---------------------------------------------------------------------------
# Pre-written compiled study papers — keyed by course id.
# ---------------------------------------------------------------------------

STUDY_PAPERS = {
    1: """# Study Paper — Digital Humanities Methoden
*Compiled from 4 sessions · 2026-06-11 · StudyForge (demo output)*

## 1. Foundations
Digital Humanities verbinden geisteswissenschaftliche Fragestellungen mit computergestützten
Methoden — kein eigenes Fach, sondern ein Methodenset (Burdick et al. 2012).

## 2. Text encoding (TEI)
XML-basierter Standard für digitale Editionen. Der TEI-Header (<fileDesc> mit title,
publication, source) ist verpflichtend. Named-Entity-Elemente: <persName>, <placeName>, <date>.

## 3. Topic Modeling
LDA ist ein generatives Modell: jedes Dokument ist eine Mischung von Themen, jedes Wort gehört
mit einer Wahrscheinlichkeit zu einem Thema. P(w|d) = Σ_t P(w|t) · P(t|d).
Preprocessing: Stopwords entfernen, lemmatization, tokenization.
Hyperparameter α und β steuern die sparsity.

## 4. Network analysis
Graphen aus Knoten und Kanten; Centrality-Maße: degree, betweenness, closeness, eigenvector.
Die Wahl des Maßes hängt von der Forschungsfrage ab.

---
## 🎯 EXAM-RELEVANT (preserved verbatim, never summarized away)
- Definition DH nach Burdick et al. (2012).
- Struktur des TEI-Headers.
- "Each document is a mixture of topics" — LDA-Grundannahme.
- Coherence score ist besser als perplexity for human interpretability.
- Alle vier Centrality-Maße definieren und unterscheiden können.

## 📌 Review these concepts (your ?? items)
- Unterschied "digitized" vs. "born-digital".
- Wie genau funktioniert Gibbs sampling? (convergencia)
- Eigenvector centrality bei gerichteten Graphen.
""",
    2: """# Study Paper — Spanish Linguistics
*Compiled from 3 sessions · 2026-06-11 · StudyForge (demo output)*

## 1. Fonética y fonología
Fonética = sonidos físicos; fonología = sistema abstracto. 5 vocales fonológicas.
Distinción clave: fonema vs. alófono.

## 2. Morfología
Raíz + afijos. Flexión (no cambia categoría) vs. derivación (puede cambiarla).

## 3. Sociolingüística
Variación diatópica, diastrática, diafásica. Code-switching es la norma en comunidades bilingües.

---
## 🎯 EXAM-RELEVANT (preserved verbatim, never summarized away)
- Inventario vocálico del español.
- Análisis morfológico completo de una palabra compleja.
- Definir code-switching con ejemplos.

## 📌 Review these concepts (your ?? items)
- Transcripción del alófono [β].
- Diglosia vs. bilingüismo social.
""",
    3: """# Study Paper — Data Management
*Compiled from 3 sessions · 2026-06-11 · StudyForge (demo output)*

## 1. Relational model
Tables/rows/columns; primary, foreign and candidate keys; integrity constraints.
A relation is a set: no duplicates, no order.

## 2. SQL
JOIN family (INNER, OUTER, CROSS); GROUP BY + HAVING; window functions.
HAVING filters groups, WHERE filters rows.

## 3. Indexing & full-text search
B-tree for ranges, hash for equality. SQLite FTS5 with BM25 ranking.
Indexes trade write speed for read speed.

---
## 🎯 EXAM-RELEVANT (preserved verbatim, never summarized away)
- Normal forms 1NF–3NF.
- Write all JOIN types from memory.
- When an index is NOT used by the query planner.

## 📌 Review these concepts (your ?? items)
- Frame clauses in window functions.
- BM25 weighting parameters.
""",
}

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def sessions_for_course(course_id: int) -> list[dict]:
    return [s for s in SESSIONS if s["course_id"] == course_id]


def course_name(course_id: int, courses: list[dict] | None = None) -> str:
    for c in courses or COURSES:
        if c["id"] == course_id:
            return c["name"]
    return "?"
