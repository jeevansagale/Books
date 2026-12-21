# Diagrams, mathematical plots, and data visualisation

## First ask what the visual must explain

Select the visual form from the underlying relationship, not from the tool's available templates.

| Teaching purpose | Suitable form |
|---|---|
| Ordered procedure or decision | Flowchart / decision tree |
| Messages, API calls, distributed interactions | Sequence diagram |
| Object lifecycle or finite states | State diagram |
| Classes and interfaces | Class diagram |
| Tables, keys, and cardinality | ER diagram |
| Software/system boundaries and components | Architecture or component diagram |
| Hierarchy, taxonomy, recursion | Tree / nested diagram |
| Algorithm execution | Step trace, state-transition panels, or annotated flowchart |
| Pointers, heap/stack, linked structures | Custom memory-layout SVG |
| Matrix operations, tiling, SIMD/GPU work | Annotated matrix/grid or execution-lane SVG |
| Geometry and coordinate transforms | Coordinate-plane plots and vector diagrams |
| Numeric relationship or measured dataset | Statistical chart with axes and units |
| Concept relationships | Carefully scoped concept map |

Do not use a flowchart to show a static hierarchy, an ERD to show process order, or a pie chart to show a trend.

## Diagram tooling notes and provenance

The supplied 2018 [Markdown diagrams guide](https://medium.com/technical-writing-is-easy/diagrams-in-documentation-markdown-guide-4e78419e8d2f) surveys flowcharts, sequence diagrams, Mermaid, PlantUML, Graphviz, and Ditaa. Treat its tool survey as historical context: its Atom/Markdown Preview Enhanced setup steps are dated and should not be copied into a current environment without verification.

The supplied [Best agent skills for diagrams](https://top-agent-skills.com/guides/best-skills-for-diagrams) and individual [data-visualization](https://top-agent-skills.com/skill/data-visualization), [pretty-mermaid](https://top-agent-skills.com/skill/pretty-mermaid), and [mermaid-diagrams](https://top-agent-skills.com/skill/mermaid-diagrams) catalog pages are useful for discovering candidate approaches, but their composite scores and compatibility claims are third-party metadata, not guarantees. Inspect the source repository, licence, maintenance state, dependencies, and local execution behaviour before adopting any helper.

## Mermaid

Mermaid is appropriate for flowcharts, sequence, class, state, ER, Gantt, mindmap, and other supported structured diagrams. Consult the current official syntax documentation for exact grammar and renderer support: https://mermaid.js.org/.

Required workflow:

1. Draft a small diagram from verified concepts and relationships.
2. Keep labels concise; use explicit IDs; avoid overloaded nodes and crossing edges.
3. Validate syntax using the renderer actually available in the environment.
4. Render to SVG for print-quality embedding; use sufficiently high-resolution PNG only when SVG is unsuitable.
5. Inspect the rendered file for clipping, label collisions, unexpected line breaks, font substitutions, and layout distortion.
6. Adjust orientation, spacing, node labels, or decomposition and render again.

Do not assume that a Markdown renderer or PDF exporter understands Mermaid fences. The PDF must contain the actual rendered graphic, not source text. Pin or record the Mermaid/renderer version used when reproducibility matters.

Potential rendering approaches:
- Official Mermaid CLI or a compatible local Mermaid runtime.
- The `pretty-mermaid` community skill/tooling can render Mermaid source to themed SVG/PNG/ASCII locally; verify its Node.js and package dependencies before use. Its source is at https://github.com/imxv/Pretty-mermaid-skills. It is a helper, not a prerequisite.

## Custom SVG and HTML/SVG

Use custom vector diagrams when the semantics or geometry are too specialised for Mermaid. Examples include linked-list pointer layouts, stack frames, memory maps, matrix tiles, cache hierarchies, CPU/GPU execution, coordinate transforms, and multi-panel algorithm traces.

Rules:
- Make the diagram's reading direction obvious.
- Use consistent shapes and line styles for the same semantic role.
- Draw connectors behind foreground nodes when they would otherwise obscure content.
- Use arrowheads consistently and label non-obvious relationships.
- Keep legends outside the main structure and do not let them overlap group boundaries.
- Ensure sufficient gap between nodes, labels, and connectors. Expand the canvas instead of squeezing elements together.
- Avoid emoji as technical symbols. Use precise labels and simple vector shapes.
- Provide a text explanation or accessible caption for every important visual.

The Cocoon architecture-diagram project demonstrates self-contained HTML with inline SVG, semantic colours for frontend/backend/database/cloud/security, deliberate connector z-order, and spacing checks: https://github.com/Cocoon-AI/architecture-diagram-generator. It is architecture-specific; adapt its layout principles rather than applying its dark palette and dashboard-like footer to every educational PDF.

The `diagram-creator` skill from https://github.com/toobutta/maptelli is designed around interactive, pan-and-zoom HTML canvases and multiple topology layouts. That model is useful for exploring large systems interactively, but a static PDF needs a bounded, print-sized composition. Do not embed an infinite-canvas screenshot as a substitute for a designed page figure.

## Quantitative charts and mathematical plots

Use Python plotting (Matplotlib/Plotly or a suitable installed library) when a graph is grounded in real data or a mathematical function. For a mathematical function, label the expression and the domain; for empirical data, record the source, units, and date/range.

Choose the chart by relationship:
- Trend over an ordered variable: line chart.
- Category comparison or ranking: sorted bar/dot plot.
- Distribution: histogram, box plot, or violin plot as appropriate.
- Two-variable correlation: scatter plot.
- Correlation matrix: heatmap.
- Flow: Sankey only when flow magnitude matters; otherwise use a process diagram.
- Multiple comparisons: small multiples with comparable scales.

Avoid 3D charts, decorative gauges, pie charts with many categories, unjustified dual axes, and overloaded legends. Bar charts should generally start at zero. Label axes and units. Show uncertainty when present. Use direct labels or line styles in addition to colour. Prefer one clear chart to a dashboard of unrelated plots.

The Anthropic `data-visualization` skill is a useful chart-selection and accessibility reference; it is for Python data visualisation, not a replacement for architecture or process diagrams: https://github.com/anthropics/knowledge-work-plugins/tree/main/data/skills/data-visualization.

## Figure quality gate

For each diagram/chart, verify:
- It represents the facts and relationships in the surrounding explanation.
- All labels are readable at final print size.
- The direction of arrows, dependency edges, state changes, and data flow is correct.
- No line, node, annotation, legend, or caption is clipped or overlapping.
- Units, axes, cardinalities, assumptions, and colour meanings are explicit when relevant.
- The caption says what the learner should notice, not merely “Diagram of X”.
- The visual still makes sense in grayscale and without relying only on colour.

If a complex figure fails the gate, split it into a sequence of smaller visuals and explain the transition between them.
