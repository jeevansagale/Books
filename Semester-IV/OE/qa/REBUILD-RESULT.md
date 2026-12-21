# OE Computational Techniques — skill-based rebuild result

- Build instructions: `create-educational-pdfs` skill from `create_pdf.zip`.
- Pipeline: Pandoc 3.1.11.1 → XeLaTeX (two passes), with vector PDF diagrams.
- Output: 30 physical A4 pages; 32 PDF bookmarks; 73 link annotations.
- Coverage: 30/30 matrix records marked covered; all page references are within the final PDF.
- Numerical verification: `examples/verify_worked_examples.py` executed; all numerical assertions passed.
- Independent optimization checks: MODI transportation result checked with `scipy.optimize.linprog`; Hungarian assignment cost checked with `scipy.optimize.linear_sum_assignment`.
- Visual QA: all pages rendered at 160 DPI; contact sheet and flagged pages visually inspected. 78 automated warnings (76 text-block overlap alerts, 2 tiny-text alerts) were reviewed; the overlap alerts were PDF text-extraction rectangle false positives around mathematical formulas/tables, while the two diagram labels remained legible at full render resolution.
- Scope limit: original university syllabus PDF not supplied; source is the OE prompt and Semester IV syllabus transcription. “p-test” is ambiguous and flagged for lecturer confirmation.
- Database/command execution is not applicable to this mathematical guide; numerical computations and build scripts were executed.
