# DAA educational guide — BCE24PC07

**Version:** 2.0 · **Date:** 21 December 2026 · **Audience:** S.Y. B.Tech Computer Engineering  
**Guide:** `DAA_Study_Guide.pdf` (41 A4 pages)

## What's included

- Four syllabus units, all listed self-study topics and all seven practicals.
- Coverage matrix with 42 syllabus requirements mapped to guide sections and PDF pages.
- Ten structured model long answers, worked traces, complexity analyses, common mistakes and revision tables.
- Six labelled vector diagrams (SVG) with editable Graphviz `.dot` source where applicable.
- Five C++17 programs covering divide and conquer, greedy algorithms, dynamic programming, branch and bound, and backtracking.
- Independent Python reference checks and captured output.

## Verify the examples

Requirements: g++ with C++17 support, Boost.Multiprecision headers for the Karatsuba sample, and Python 3.

```bash
cd examples
bash run_tests.sh
```

The script compiles and runs the five C++ suites with assertions, removes temporary executables, and runs `verify_reference.py`.

Tested here with **g++ 14.2.0** and **Python 3.13.5**. The final run output is retained at `build/cpp_test_output_final.txt`.

## Rebuild the PDF

Build path used: Pandoc → HTML/CSS → WeasyPrint → PyMuPDF bookmarks/metadata.

```bash
python3 build_guide.py
```

Build requirements: Pandoc, WeasyPrint, PyMuPDF (`fitz`), BeautifulSoup 4 and the Inter / DejaVu fonts. The current generated HTML is also included, so the PDF can be read without running the build.

## Coverage and QA

- Coverage matrix: **42/42 items mapped**; no omitted items.
- PDF: 41 pages, A4, searchable text and 50 bookmarks.
- All pages rendered to PNG and inspected in a contact sheet; dense diagrams and pages flagged by automated QA were inspected at full-page resolution.
- One automatic text-block-overlap warning on PDF page 21 was manually checked and is a false positive: the OBST explanation and branch-and-bound tree do not overlap.
- One small-text warning on page 11 relates to labels inside the vector paradigm diagram; the full-size page was inspected and labels are readable when zoomed.
- C++17 tests and independent Python computations passed. The test programs are included.

## Assumptions and limitations

- The original PCCOE syllabus PDF was not uploaded. The guide uses the supplied DAA prompt and the user-provided Semester IV syllabus transcription.
- The syllabus's “Greedy knapsack” is interpreted as **fractional knapsack**; 0/1 knapsack is separately covered under dynamic programming and branch and bound.
- Job sequencing assumes unit-duration jobs and profit earned when completed by the deadline. Dijkstra examples require non-negative edge weights. The TSP example documents its complete, symmetric graph assumption.
- The Knight's Tour executable example finds an open 5×5 tour; it does not claim every board size or a closed tour.
- No official exam-weightage or question bank was supplied; model answers are based on syllabus prominence, not claimed exam predictions.

## Main files

- `DAA_Study_Guide.pdf` — final reference guide
- `DAA_Study_Guide.md` — editable Markdown source
- `DAA_Study_Guide.html` — rendered HTML source
- `coverage-matrix.json` / `coverage-validation.md` — requirement-to-section evidence
- `examples/` — C++17, Python and test runner
- `diagrams/` — SVG and source diagrams
- `theme.css` / `build_guide.py` — document theme and build script
- `QA_REPORT.md` — final production QA summary
