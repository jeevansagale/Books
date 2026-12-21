# Final production and QA summary — BSH24OE07

**Edition:** 3.0 · **Date:** 21 December 2026  
**PDF:** `OE_Computational_Techniques_Guide.pdf`

## Build

- Applied the production and QA workflow from `create_pdf.zip` (`create-educational-pdfs`).
- Mathematics-first build: Pandoc 3.1.11.1 → XeLaTeX, two passes.
- 30 physical A4 pages: cover + contents + 28 numbered content pages.
- 32 PDF outline/bookmark entries; 73 PDF link annotations.
- Vector PDF figures embedded; editable SVG and Graphviz source files retained.

## Coverage

- 29 required syllabus subtopics + 1 clearly labelled Python/data-science enrichment item.
- Coverage validator: **30/30 structurally covered**; every row has a section, page numbers, learning objective, evidence and source.
- Page numbers in `coverage-matrix.json` are 1-based physical PDF pages, including the cover and contents.
- The supplied syllabus contains no practical/lab list for this OE; none has been invented.

## Numerical and code verification

- `examples/verify_worked_examples.py` executed with Python 3.13.5, NumPy 2.3.5 and SciPy 1.17.0.
- All numerical assertions passed.
- Transportation MODI result independently cross-checked with `scipy.optimize.linprog`.
- Hungarian assignment cost independently cross-checked with `scipy.optimize.linear_sum_assignment`; this check does not claim SciPy executed the classroom Hungarian steps.
- Build scripts and numerical verifier passed `py_compile`.

## Visual and structural QA

- All 30 pages rendered at 160 DPI; the complete contact sheet was reviewed.
- Full-size inspection was performed on all pages flagged by the automated audit: 3, 5–7, 10–14, 18, 20 and 24–28. Additional checks were made on pages 4, 21–23 and 29–30 after pagination changes.
- Automated audit produced 78 warnings: 76 `text_block_overlap` alerts and 2 `tiny_text` alerts. The overlap alerts are caused by PDF text extraction rectangles around typeset equations and table cells; the flagged pages were visually checked and no visible text collisions were found. The two tiny-text alerts are the test-selection diagram (physical page 13) and transportation workflow diagram (physical page 20); their labels remain readable at 160-DPI render size, but they are intentionally denser than body text.
- No empty pages, out-of-page text blocks, broken glyphs, orphaned process-diagram captions or visibly clipped formulas were found in the inspected renders.
- PDF text extraction, page geometry, metadata, bookmarks and links were checked. The string `NaN` appears only as a substring inside “Jonker–Volgenant”; there is no standalone NaN output marker. No `TODO`, `undefined`, placeholder or residual Markdown emphasis markers were found.

## Known limitations

- The original university syllabus PDF was not uploaded. Coverage is based on the full OE prompt and the supplied Semester IV syllabus transcription.
- The syllabus phrase **“p-test”** is ambiguous and is not treated as a separate standardized test. The guide explains p-value decisions and gives a one-proportion Z-test interpretation for confirmation with the course instructor.
- No official unit-wise marks allocation, lab list or examination duration was supplied. The 60-minute practice paper is labelled as a self-test, not an official duration.
