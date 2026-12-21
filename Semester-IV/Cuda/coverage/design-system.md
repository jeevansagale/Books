# Editorial design system for educational PDFs

## Design objective

The document should feel like a carefully art-directed technical publication: clear, calm, intelligent, and distinctive. Visual design must improve comprehension and navigation. Avoid the default “blue title + blue divider + identical cards” treatment.

## Art direction

Choose one visual direction that suits the topic and audience. Examples:

- **Technical editorial:** warm paper, charcoal ink, terracotta or rust accent, restrained gold, serif display type, highly readable sans body, monospace code.
- **Modern systems manual:** neutral white, graphite, a single vivid orange/coral accent, geometric sans headings, monospace labels, crisp vector diagrams.
- **Mathematical field guide:** quiet off-white, deep ink, one mineral/earth-tone accent, generous equation space, clear figure numbering, disciplined notation.
- **Computing lab notebook:** pale neutral paper, dark code panels, restrained green/amber accents for states or execution phases, compact technical labels.

A subject may justify a different palette. Do not use a palette only because it is fashionable. Avoid saturated blue as the default heading colour; blue may be used when it has a semantic reason.

## Typography

Use a three-role system:

- Display/headings: a characterful but readable serif or sans face.
- Body: a neutral, highly readable text face with good punctuation and mathematical symbol coverage.
- Code/data: a legible monospace face with distinguishable `0/O`, `1/l/I`, braces, punctuation, and operators.

Use locally installed fonts or legally usable, embeddable fonts. Check availability before referencing a family. Do not assume remote web fonts will load during export. Embed fonts where the renderer supports it. Set explicit fallbacks.

Practical starting sizes for A4/Letter print (adjust by inspection):

| Element | Starting size |
|---|---:|
| Cover title | 30–44 pt |
| Chapter opener | 24–32 pt |
| Section heading | 17–22 pt |
| Subheading | 12–15 pt |
| Body | 10.5–11.5 pt |
| Captions / footnotes | 8.5–9.5 pt |
| Code | 8.5–9.5 pt |
| Diagram labels | aim for 9 pt or larger at final print size |

Do not reduce body or code below comfortable print size to squeeze content onto a page. Prefer splitting or reflowing. Tiny labels under 8 pt should be rare and non-essential.

## Grid and page geometry

- Default to A4 portrait for study notes in India. Use Letter when explicitly requested or when the source/template requires it.
- Use landscape only for wide tables, architecture diagrams, timelines, matrix comparisons, or code listings that genuinely need it.
- Start with 16–22 mm margins and a consistent 6–12 column grid or a simple main-column + side-note structure.
- Keep body line length around 55–80 characters where practical. Narrower text columns can improve long-form reading.
- Align headings, body blocks, code panels, figure edges, and captions to a shared grid.
- Use a consistent spacing scale (for example 4, 8, 12, 16, 24, 32 pt). Larger gaps should signal section changes.
- Maintain sufficient interior padding in code blocks, callouts, and tables. Never let text touch the edge of a panel.
- Give diagrams their required width and height. Do not shrink a diagram just to keep its surrounding paragraph on the same page.

## Page rhythm and archetypes

Use a limited set of page compositions and vary them according to content:

1. Cover / title page with a specific title, subtitle, scope, author/source attribution if appropriate, and a memorable but restrained visual motif.
2. Orientation page with learning outcomes, prerequisites, and a topic map.
3. Chapter opener with a large title, short purpose statement, and key question.
4. Concept page with explanation, definition, example, and one supporting visual.
5. Worked-example page with numbered steps, intermediate results, and a final interpretation.
6. Code walkthrough page with readable listing, output, and annotations.
7. Diagram page with a dominant figure, caption, legend if needed, and explanatory notes.
8. Reference page for syntax, complexity, comparisons, or formulas.
9. Practice page with problem statements and clearly separated hints/solutions.

Do not force every archetype into every document. Repeated page structures should help the reader predict where to find information, but the visual composition must change when the teaching task changes.

## Colour and semantic roles

Use a small palette with named roles: page, ink, muted ink, accent, secondary accent, rule, surface, code background, code foreground, success, caution, and error. Usually one primary accent plus one supporting accent is enough.

- Keep body text high contrast against paper.
- Use colour to encode meaning (e.g. input/output, read/write, CPU/GPU, state transitions), not to decorate every heading.
- Do not distinguish two essential concepts by colour alone; combine colour with labels, shape, line style, or position.
- Check grayscale/monochrome printing. Use line patterns, labels, and border styles where needed.
- Avoid red/green-only distinctions.

## Content components

- **Definition:** concise formal statement, followed by an intuitive explanation and a concrete example.
- **Key idea:** one sentence containing the central mental model; avoid stacking many highlighted boxes.
- **Worked example:** clearly identify input, steps, intermediate state, output, and interpretation.
- **Code panel:** dark or neutral background, strong contrast, generous padding, syntax highlighting, and line wrapping/continuation handling.
- **Equation block:** separate from prose; provide equation number when referenced, define symbols nearby, and explain interpretation.
- **Figure:** informative title, readable labels, numbered/captioned figure, explanatory text.
- **Comparison table:** clear criteria and consistent units; use restrained row shading, not a dense spreadsheet grid.
- **Caution / misconception:** use only for genuine pitfalls, not generic filler.

## Page furniture

Use restrained running headers with chapter/section context and consistent page numbers. Include short source notes for externally grounded claims, version/date labels for version-sensitive material, and figure/table numbering when they help reference. Keep the cover clean; no oversized decorative footer or thick blue bars.

## Pagination rules

- Keep headings with the paragraph or figure they introduce.
- Avoid orphaned headings, single-line paragraph widows, isolated captions, and split code snippets where possible.
- Keep a code listing with its explanation/output when practical; otherwise use clear continuation labels.
- Avoid splitting a worked example across pages at an arbitrary step.
- Split long tables by rows and repeat header rows. Never scale a wide table until the type is unreadable; use landscape or divide it.
- Keep figure + caption together. If a figure must continue, label panels (a), (b), etc.
- Do not create filler pages just to make chapter lengths even.

## Visual reference lessons

The supplied references are inspiration, not templates to copy:

- Canva lesson-plan examples ([provided lesson template](https://www.canva.com/lesson-templates/nAGtNXQ-JYE/); [lesson-plan overview](https://www.canva.com/create/lesson-plans/)) use explicit learning structure (summary, subject/topic, objectives, activities/practice, assessment). Translate this into learning outcomes, prerequisites, concept explanations, worked examples, and practice—not into worksheet boxes everywhere.
- The Dribbble [“Investor Deck Slide / Philosophy”](https://dribbble.com/shots/25537279-Investor-Deck-Slide-Philosophy) uses a sharply limited near-black/white/yellow palette. Borrow the principle of a deliberate visual identity and strong hierarchy, not its investor-slide structure.
- The Dribbble [“Online Resume - Template #01”](https://dribbble.com/shots/25903464-Online-Resume-Template-01) uses restrained neutrals and a clear information hierarchy. Borrow its discipline and alignment, not the one-page resume density.
- The diagram-generator examples show semantic component colours, consistent arrows, grid alignment, and deliberate z-ordering. Use these ideas selectively; a dark system-architecture theme is not a universal page theme.

The visual result should be visually engaging without becoming a poster, pitch deck, worksheet, or dashboard unless that format is explicitly requested.
