# Design and production decisions

- **Document identity:** Computing Field Notes, Volume 01 — Neural Systems Field Guide.
- **Art direction:** editorial computing field manual. Warm paper, charcoal ink, rust-red primary accent, moss/teal secondary accents. Colour is paired with labels and shape, not used as the only signal.
- **Typography:** EB Garamond for body/display text, Inter for headings and figure labels, DejaVu Sans Mono for code. Local fonts only; PDF embedding is checked with `pdffonts`.
- **Geometry:** A4 portrait, 19 mm margins, readable 10.5 pt body, generous section spacing, restrained running head/folio. Wide technical diagrams may use their own landscape-sized figure exports.
- **Page archetypes:** cover, orientation/roadmap, concept explanation, derivation, worked example, code/output walkthrough, diagram page, project/practice page, reference page.
- **Math:** Pandoc Markdown -> LaTeX -> XeLaTeX. All non-trivial equations are typeset by LaTeX, not unicode approximations.
- **Figures:** Graphviz DOT -> vector PDF for architectures and flows; Matplotlib -> vector PDF for curves and charts. Figures are explained in nearby prose and captioned.
- **Code:** standalone scripts in `examples/`; selected excerpts in the PDF. Actual output is reproduced only from local execution logs. Network/model downloads and unavailable packages are explicitly marked unexecuted.
- **Target scope:** the supplied user NN/ML roadmap Modules 0–9, with regression considered completed and therefore only reviewed as prerequisite context. This is a practical study handbook, not a university Neural Networks & Fuzzy Logic syllabus replacement.
