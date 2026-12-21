# DBMS educational guide — BCE24PC08

**Version:** 2.0 · **Date:** 21 December 2026 · **Audience:** S.Y. B.Tech Computer Engineering  
**Guide:** `DBMS_Study_Guide.pdf` (45 A4 pages)

## What's included

- All five DBMS syllabus units, each listed self-study theme and all ten practical assignments.
- Coverage matrix mapping 62 syllabus requirements to guide sections and PDF pages.
- College-registration running example across ER design, SQL, relational theory, normalization, transactions and MongoDB.
- Eight structured long-answer responses, worked schedules, normalization decomposition and query examples.
- Ten step-by-step practical sheets with aim, procedure, expected evidence, common errors and viva questions.
- Nine diagrams / figure sources, including three-schema architecture, ERD, normalization, query processing, transaction states, conflict graph, wait-for graph, CAP and aggregation pipeline.
- MySQL SQL files, MongoDB JavaScript files, independent Python verification and portable SQLite cross-check.

## Version targets

- **MySQL Community Server 8.4.13.1** — target SQL version for examples.
- **MongoDB 8.0.41** — target version for MongoDB examples.
- MongoDB MapReduce is included for syllabus coverage but identified as deprecated since MongoDB 5.0; an aggregation-pipeline alternative is shown.

Versions are recorded as targets, not locally executed server versions.

## Verify the examples

```bash
cd examples
python3 verify_reference.py
python3 verify_sqlite_portable.py
node --check 02_mongodb_setup.js
node --check 03_mongodb_lab_queries.js
```

Python fixture/FD/schedule/transfer checks and portable SQLite query semantics passed. `node --check` validates JavaScript syntax only.

**Important:** MySQL and MongoDB servers/clients were unavailable in the build environment. The `.sql` and `.js` scripts were **NOT EXECUTED** against MySQL or MongoDB. SQLite checks validate a portable SQL subset only; they are not a substitute for MySQL engine testing.

Captured Python outputs are included as `build_reference_output.txt` and `build_sqlite_output.txt`; JavaScript syntax-check output is `build_mongodb_syntax_check.txt`.

## Rebuild the PDF

Build path used: Pandoc → HTML/CSS → WeasyPrint → PyMuPDF bookmarks/metadata.

```bash
python3 build_guide.py
```

Build requirements: Pandoc, WeasyPrint, PyMuPDF (`fitz`), BeautifulSoup 4 and the Inter / DejaVu fonts. The generated HTML is included for reading without rebuilding.

## Coverage and QA

- Coverage matrix: **62/62 syllabus requirements mapped**; no omitted items.
- PDF: 45 pages, A4, searchable text and 46 bookmarks.
- All pages rendered to PNG at 160 DPI and inspected via a contact sheet; all pages with small-text warnings were inspected individually.
- Three automated small-text warnings remain on pages 7, 19 and 27. These are labels within vector diagrams (three-schema, normalization and CAP), not body text. The full-page render was inspected; labels are present, not clipped, and can be enlarged in the vector PDF.
- No blank pages, materially overlapping blocks, clipped tables or truncated code blocks remain.

## Discrepancies and assumptions

- The original PCCOE syllabus PDF was not uploaded. The guide uses the supplied DBMS prompt and user-provided Semester IV syllabus transcription.
- The course summary says DBMS practical component `PR 50`, whereas the detailed prompt says `OR 50`. The guide follows `OR 50` and marks this for confirmation against the original university document.
- Aadhaar, WhatsApp and Instagram self-study items are conceptual design/case-study exercises; no private production database schema is claimed.
- Some database behavior is version- or engine-specific; the guide calls out MySQL and MongoDB compatibility notes where relevant.

## Main files

- `DBMS_Study_Guide.pdf` — final reference guide
- `DBMS_Study_Guide.md` — editable Markdown source
- `DBMS_Study_Guide.html` — rendered HTML source
- `coverage-matrix.json` / `coverage-validation.md` — requirement-to-section evidence
- `examples/` — SQL, MongoDB JS and verification scripts
- `diagrams/` — SVG / DOT figure sources
- `theme.css` / `build_guide.py` — document theme and build script
- `QA_REPORT.md` — final production QA summary
