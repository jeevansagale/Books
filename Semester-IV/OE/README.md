# BSH24OE07 — Computational Techniques

**Edition 3.0 · 21 December 2026**

## Deliverables

- `OE_Computational_Techniques_Guide.pdf` — exam-ready A4 field guide with typeset mathematics, clickable contents/bookmarks, figures and worked examples.
- `OE_Computational_Techniques_Guide.md` — editable authored source.
- `OE_Computational_Techniques_Guide.html` — browser-readable companion source.
- `coverage-matrix.json` — one traceability record per syllabus/enrichment item, with final physical PDF page numbers and evidence.
- `examples/verify_worked_examples.py` — reproducible numerical verification and independent optimization checks.
- `diagrams/` — editable Graphviz sources and rendered vector PDF/SVG figures, including the cover motif.
- `build/` — LaTeX header, figure generation, PDF build source and generated TeX.
- `scripts/audit_pdf.py`, `scripts/validate_coverage.py` — the PDF skill's automated QA and coverage validators.
- `qa/` — final rendered pages, contact sheet, audit outputs and coverage-validation report.

## Selected production workflow

This is a mathematics-heavy guide, so the PDF is produced with **Pandoc → XeLaTeX** rather than HTML/WeasyPrint. The Markdown remains the editable source; Pandoc creates TeX; XeLaTeX runs twice to settle the TOC, links and bookmarks. Vector PDF figures are embedded into the PDF. The two tall transportation/assignment process diagrams are inserted inline rather than floated, so they do not consume nearly empty pages.

```bash
python -m pip install -r requirements-build.txt
python build/make_figures.py
python build/build_pdf.py
python examples/verify_worked_examples.py
python scripts/validate_coverage.py coverage-matrix.json --report qa/coverage-validation.md
python scripts/audit_pdf.py OE_Computational_Techniques_Guide.pdf --out-dir qa/final-skill-audit --dpi 160 --columns 4
```

System prerequisites: Pandoc 3.1.11.1, XeLaTeX/TeX Live with `fontspec`, `unicode-math`, `tcolorbox`, `pagecolor`, `fancyhdr`, `lastpage`, `titlesec`, `caption`, `enumitem`, `booktabs`, `longtable`, `array`, `colortbl`, `graphicx`, `float`, `microtype`, `bookmark`, `xurl` and `needspace`; Graphviz `dot`; DejaVu and Noto fonts; Libertinus Math font. The LaTeX header uses installed fonts checked in the build environment.

## Tested environment

| Tool | Version |
|---|---:|
| Python | 3.13.5 |
| NumPy | 2.3.5 |
| SciPy | 1.17.0 |
| Matplotlib | 3.10.8 |
| Pillow | 12.3.0 |
| PyMuPDF | 1.26.7 |
| Pandoc | 3.1.11.1 |
| XeLaTeX | TeX Live 2025/dev |
| Graphviz | 2.42.4 |

## Coverage and QA

The traceability matrix includes 29 required syllabus subtopics and one clearly labelled programming/ML enrichment item. All 29 required topics are marked covered. There is no practical/lab list for this OE in the supplied syllabus; no lab list is invented. The coverage validator checks structure and page evidence; human review confirms that headings are accompanied by explanations, derivations, worked calculations or practice.

The final PDF is rendered page-by-page at 160 DPI. The contact sheet and individual pages are inspected. The automated overlap detector can flag overlapping PDF text extraction boxes for mathematical formula/table content; each flagged page is checked visually. The QA report retains the automated warnings and records which are visual false positives rather than hiding them. The `tiny_text` warning on the test-selection chart is reviewed at full resolution; labels remain legible, but the chart is denser than body text.

The numerical verifier executes on the pinned Python/NumPy/SciPy versions and asserts independently derived results. It checks transportation optimality with `scipy.optimize.linprog` and assignment cost with `scipy.optimize.linear_sum_assignment`; these are independent checks, not claims that SciPy implements the classroom MODI or Hungarian hand procedures.

## Scope limits

- The original university syllabus PDF was not uploaded. This guide uses the full OE prompt and the supplied Semester IV syllabus transcription.
- The syllabus phrase “p-test” is not a standardized named test. The guide explains p-value decisions and includes a one-proportion Z-test example as a possible interpretation, explicitly flagged for lecturer confirmation.
- No practical/lab list, official unit-wise marks allocation, or official exam duration was supplied. No such details are invented; the practice paper's 60-minute time is suggested only.

## Source-skill provenance

The production and QA requirements were taken from the user's `create_pdf.zip` (`create-educational-pdfs` skill). The two QA scripts included here are the scripts from that archive.
