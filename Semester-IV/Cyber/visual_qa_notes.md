# Visual QA notes — Cybersecurity Field Guide v2.0

- Final PDF: **43 A4 pages**, rendered at 125 DPI using the uploaded educational-PDF skill's `audit_pdf.py`.
- Contact sheet reviewed across all 43 pages. Full-size checks: pages 4, 5, 10, 14, 17, 26, 31, 32, 33 and 43; references and execution notes on page 43 were checked for clipping.
- All eight SVG diagrams are vector-rendered. The lab-isolation, roadmap, stack-frame, ROP-layout and pentest-methodology figures were checked at page scale.
- Code blocks are kept intact. The Docker isolation commands remain a single block on page 5.
- Each challenge table is grouped with its “Why does it work?” prompt. The Phase 5 challenge set is fully on page 32; no final-row orphan remains on page 31.
- The PDF audit reports five geometric `text_block_overlap` warnings: page 10, page 14 (two), page 17 and page 26. Each page was opened at full size. The highlighted regions correspond to adjacent table cells / checkbox glyph text boxes; glyphs are visibly separated, no text is overprinted, and no content is clipped. These warnings are retained in the audit report rather than suppressed.
- No clipped figures, broken glyphs, or incomplete code blocks were observed. Extracted text, PDF bookmarks, external hyperlinks and final page count were checked.
- Extracted text span statistics: median approximately 9.05 pt; smallest 7.48 pt spans are small metadata / caption / footer text, not body copy.

## Release gate

Coverage validator: 56/56 covered, zero excluded, no structural/status issues. All page references are within the 43-page document. See `coverage_matrix.json` and `coverage-report.md`.
