# PDF authoring, rendering, and quality assurance

## Choose a pipeline based on content

| Content and layout | Preferred pipeline | Watch-outs |
|---|---|---|
| Long-form prose, headings, lists, editable tables | DOCX → PDF or HTML/CSS → PDF | Table splitting, orphan headings, font substitution |
| Mixed editorial pages, code, custom figures, callouts | HTML/CSS + Chromium/Playwright | Print CSS, page breaks, SVG sizing, page backgrounds |
| Equation-heavy math and formal academic typesetting | LaTeX → PDF | Multi-pass references, equation breaks, font packages |
| Slide-like visual teaching pages | PPTX → PDF | Avoid turning every page into a slide when the content is long-form |
| Repeated data-driven layouts and precise coordinates | ReportLab | Complex long prose often needs too much manual typography work |
| Markdown-first source | Pandoc with controlled LaTeX template | Default templates are not an art direction |

Check installed tooling instead of assuming. Use the existing PDF processing skill/tools in the environment when present. If the source or renderer requires a package, explain/install only what is needed and avoid unnecessary global changes.

## Print and export settings

For HTML/CSS output:
- Define `@page` size and margins explicitly.
- Use `break-before`, `break-after`, and `break-inside: avoid` strategically.
- Set `print-color-adjust: exact` only where background colours are essential.
- Ensure the PDF renderer waits for local fonts and figures to finish loading.
- Use SVG/vector images for line diagrams and formulas where possible.
- Keep CSS page backgrounds, headers, and footers consistent.
- Test page breaks with the actual Chromium/Playwright exporter, not only the browser preview.

For LaTeX:
- Use stable packages and compile to a final PDF after references/TOC settle.
- Watch overfull boxes, equation overflow, bad hyphenation, and font warnings.
- Use vector figures when possible and avoid low-resolution screenshots.

For DOCX/PPTX:
- Check that fonts are embedded or available in the target rendering environment.
- Inspect converted pages for table width, row splitting, headers/footers, and replaced fonts.

## Required render → inspect → repair loop

1. Generate the PDF.
2. Inspect metadata/page count and extract text to confirm the file is structurally readable.
3. Render **every page** to PNG at approximately 150–200 DPI (use higher resolution for small code, dense diagrams, and formula details).
4. Create and inspect a contact sheet to assess document-wide rhythm and identify anomalous pages.
5. Inspect each page individually. Text extraction alone cannot reveal poor hierarchy, visual crowding, illegible diagrams, colour problems, or awkward whitespace.
6. Repair all defects and rerender. Repeat until acceptable.
7. Check the final PDF again after the last export, not an earlier draft.

Use the bundled helper:

```bash
python scripts/audit_pdf.py notes.pdf --out-dir qa --dpi 150
```

It creates page renders, a contact sheet, and machine-readable/Markdown reports. It reports structural warnings such as suspicious text-block overlaps, text outside page bounds, empty pages, unusually dense pages, and tiny text. It cannot see every visual issue; inspect the rendered pages.

## Release gates

Do not release until all applicable checks pass:

### Content
- Every required scope item is represented at the promised depth.
- Code, outputs, formulas, definitions, examples, and references are internally consistent.
- There are no fabricated claims, unverified version-specific APIs, unexplained assumptions, or incorrect examples.
- Scope limitations and exclusions are explicit.

### Layout
- No text, formula, image, arrow, label, table, header, footer, or page number is clipped.
- No unintended overlaps, collision, broken line wrap, or black/missing glyph boxes.
- No accidental blank pages, widowed headings, isolated captions, or disruptive page breaks.
- Body text and code remain readable at normal print size; never solve fit problems by globally shrinking text.
- Tables and diagrams fit their page orientation and are legible at actual print size.
- Margins, grids, heading styles, code panels, figure captions, and page furniture are consistent.
- Whitespace is intentional; pages are neither crammed nor padded with decorative emptiness.

### PDF usability
- File opens and reports a non-zero page count.
- Text remains selectable/searchable where the content is text-based.
- Fonts and symbols render correctly.
- Figures are sharp and not distorted.
- PDF metadata/title is appropriate when supported.
- Deliverables include only final PDF, useful editable source/assets, and requested QA/coverage artifacts; remove temporary renders from the delivery folder.

## Visual inspection protocol

At contact-sheet scale, look for:
- Abrupt shifts in density or typography.
- Repeated identical layouts that make the document monotonous.
- A chapter or topic that receives much less visual/content space than its importance warrants.
- Pages dominated by tiny text or oversize decorative elements.
- Uneven margins, awkward empty lower halves, or sections starting without context.

At page scale, inspect:
- Code line wraps, indentation, syntax colour contrast, and code-to-explanation relationship.
- Equation glyphs, superscripts/subscripts, alignment, equation numbers, and variable definitions.
- Diagram arrow direction, node spacing, text collisions, scale, and captions.
- Table row splits, repeated headers, column widths, and units.
- Source citations, links, page numbers, headers/footers, and font embedding.

Report any unresolved issue honestly. A script's “pass” cannot certify semantic correctness or visual quality without a human/model inspection of the actual rendered page images.


## Project-specific QA adaptation

The bundled auditor originally compared aggregate text-block rectangles. That produces false positives for SVG/vector diagrams where multiple separately selectable lines are contained within one labelled box. The project copy in `tools/audit_pdf.py` therefore compares independent text-line bounding boxes instead, retaining the same 15% material-overlap threshold and checking actual rendered pages separately. This is a targeted precision improvement; it does not suppress page-boundary, tiny-text, blank-page, or density warnings.


## CUDA guide final release record — 21 December 2026

- Final artifact: `CUDA_GPU_Programming_Guide.pdf`, 38 A4 pages, 67 bookmarks.
- Final render: `build/qa-final/` at 170 DPI; 38 page images plus contact sheet.
- Bundled auditor: `python tools/audit_pdf.py ... --strict` — zero warnings.
- Coverage: 29 source requirements mapped to final PDF page evidence; validator passed with 29 covered, 0 partial, 0 excluded.
- CPU reference checker: all assertions passed. CUDA source was not compiled or run because the build host lacked NVCC and an NVIDIA GPU; the guide and README state this explicitly.
- Visual correction during QA: raw LaTeX matrix/index notation was replaced by portable text/code rendering after the first page inspection revealed missing math glyphs. A wide portability table was reduced from six columns to three after the auditor detected text outside the page.
