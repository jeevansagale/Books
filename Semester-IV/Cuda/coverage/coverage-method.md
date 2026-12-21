# Scope and coverage method

## Coverage is a traceability problem

A polished document can still be incomplete. Treat the syllabus, assignment brief, learning outcomes, or requested topic boundaries as a requirements source. Keep a direct trace from each requirement to teaching content and final page evidence.

## 1. Establish the authority order

Use sources in this order unless the user says otherwise:

1. User-provided official syllabus, course handout, rubric, or specification.
2. Official institution, standards body, language/runtime, framework, or vendor documentation.
3. Recognised textbooks and academic publications.
4. Reputable secondary tutorials for additional examples or alternative explanations.

Do not let a general web tutorial override an official syllabus. Record source title, publisher/owner, URL or file reference, version/edition, and access date for material facts that can change.

## 2. Decompose into teachable units

For each top-level syllabus item, identify:

- Terms and definitions a learner must know.
- Prerequisite concepts needed to understand it.
- Principles, mechanisms, data structures, equations, or rules.
- Variants, classifications, or cases.
- A worked example, execution trace, derivation, or practical demonstration.
- Advantages, limitations, complexity, assumptions, and common misconceptions.
- Practical tasks, exercises, or exam-style applications when appropriate.

Do not split every noun into a separate section. Group concepts that are taught together, but retain an explicit row for every required syllabus item so coverage can be audited.

## 3. Define coverage depth

Use one or more of these labels for each item:

| Depth | Minimum evidence in the PDF |
|---|---|
| Explain | Accurate explanation, terminology, and conceptual context |
| Derive | Formula/rule derivation, assumptions, symbol definitions, and interpretation |
| Demonstrate | Worked example, trace, diagram, experiment, or runnable snippet |
| Practise | Exercise, task, quiz, or exam-style problem with useful solution/hint |
| Reference | Concise syntax, API, table, comparison, or checklist for later lookup |

A required concept is not fully covered merely because it appears in a heading, a glossary, or a one-line mention. Set `status: covered` only when all planned depth requirements are satisfied. Otherwise use `partial` and list the missing evidence.

## 4. Build the matrix before drafting

For each requirement, record at least:

- Stable ID and original syllabus wording.
- Interpreted subtopic(s).
- Learning objective stated as an observable ability.
- Planned section/chapter.
- Coverage depth.
- Primary source(s).
- Status (initially `planned`; later `covered`, `partial`, or `not_covered`).
- Final PDF page number(s) and evidence (section, figure, example, equation, exercise).

Keep required scope, prerequisite material, and optional enrichment distinguishable. Use `excluded` only with a concrete rationale and an explicit scope note. Do not use `excluded` to hide missing content.

## 5. Sequence and balance

Organise content by conceptual dependencies. Start with mental models and vocabulary before detailed mechanisms; place advanced optimisations after the baseline model; present comparisons after the learner understands the options. For a programming topic, a common progression is: problem → model → representation → algorithm/API → execution trace → implementation → complexity/failure modes → practice.

Balance coverage across units. Do not spend most of the document on the first two units and compress later units into shallow summaries. Allocate pages according to conceptual difficulty and required learning outcomes, not evenly by heading count.

## 6. Final completeness audit

After pagination:

1. Compare every original requirement against the actual rendered PDF, not only the outline.
2. Verify that each item has the required explanation, derivation, demonstration, and/or practice.
3. Add final page numbers and evidence to the matrix.
4. Run `python scripts/validate_coverage.py assets/coverage-matrix-template.json` (or the actual matrix path).
5. Investigate every `partial`, `not_covered`, missing page, or missing evidence item.
6. State the exact scope and unresolved exclusions in the final response.

The validator checks the structure and declared statuses; it cannot determine whether the writing genuinely teaches the concept. That requires an expert semantic review against the source scope.
