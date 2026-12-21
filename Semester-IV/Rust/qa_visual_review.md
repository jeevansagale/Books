# Visual QA review — Rust Programming Guide

- Rendered pages: 57 A4 pages.
- Full-document review: inspected the 57-page contact sheet.
- Focused review: inspected pages 1, 13 and 31 at full resolution because the automated geometric audit flagged overlapping text/image bounding boxes.

## Automated warnings and disposition

| Page | Automated warning | Visual review |
|---:|---|---|
| 1 | Text-block overlap | False positive: cover copy and the separately rendered ownership graphic occupy intersecting broad bounding regions, but are visually separated with clear whitespace. Cover typography and footer are legible. |
| 13 | Two text-block overlaps | False positives: the borrowing-rules SVG is visibly separated from the compiler-error example and code blocks. No text collision or clipping. |
| 31 | Text-block overlap | False positive: the smart-pointer comparison table and the following compiler-error-first section are visually separated. No text collision or clipping. |

The automated audit is a preflight tool; its bounding-box heuristic does not understand the visual content of embedded SVG figures. No actual overlap was observed on the inspected pages. The remaining small-text signal on the cover concerns compact running metadata, not body text.

## Other checks

- All 57 pages rendered to PNG.
- PDF selectable text extracted with `pdftotext`.
- PDF bookmarks and A4 page geometry checked.
- Coverage anchors matched for all 20 tracked requirements; the validator reports 19 covered and one partial item (Rust execution), as expected because the compiler toolchain is absent.
- Python reference checks executed successfully.
- JavaScript syntax and Python compilation checks passed.
- Rust code compilation/tests remain not executed: `rustc`, `cargo`, `rustfmt`, Clippy and rust-analyzer are absent in the build container.
