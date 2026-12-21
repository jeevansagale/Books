# Teaching technical and mathematical material

## Explanations

For each core concept, answer the questions that matter:

1. What problem does it solve, and why does it exist?
2. What is the mental model or intuition?
3. What is the precise definition, rule, data structure, or mechanism?
4. How does it work step by step?
5. What is a concrete example?
6. What are its assumptions, limits, trade-offs, and common failure modes?
7. How does it connect to the next concept?

Use analogies only to build intuition; state where the analogy stops being accurate. Introduce notation and vocabulary before depending on them. Explain unfamiliar terms when first used.

## Programming examples

- State language, compiler/runtime, and relevant version where behaviour may differ.
- Prefer small, complete examples that demonstrate one principle before showing a larger integrated example.
- Include required imports, declarations, setup, and dependencies. Do not provide snippets that cannot be placed into a valid context without saying what was omitted.
- Use idiomatic code and safe defaults. Preserve the intended teaching level; do not over-abstract a beginner example or oversimplify an advanced one.
- Explain data flow and execution order. For memory-sensitive concepts, show ownership, lifetime, scope, pointer/reference, stack/heap, or allocation behaviour explicitly.
- Include expected output for executable examples, and verify it by running when feasible. Mark illustrative output as illustrative if not executed.
- Test edge cases for algorithms and data structures. Distinguish average, best, worst, amortised, and space complexity as applicable.
- Use pseudocode when it clarifies the algorithm, but label it as pseudocode and follow with real code when implementation is part of the requested scope.
- Avoid screenshots of code, tiny fonts, long unbroken lines, unexplained abbreviations, and huge monolithic listings. Split a large program into focused stages/files and explain how they connect.

## Algorithm and systems topics

When relevant, cover:
- Preconditions, inputs, outputs, invariants, and termination conditions.
- Step-by-step traces using a concrete input.
- Time and space complexity, with the reasoning behind the bound.
- Data layout, memory effects, concurrency, I/O, or hardware interaction where material.
- Correctness argument or proof sketch for algorithmic claims.
- Edge cases, failure modes, and trade-offs against alternatives.

## Mathematics and equations

- Use LaTeX/math typesetting for non-trivial expressions.
- Define variables and notation near the equation; specify units, domain, index ranges, and assumptions.
- Explain what the equation means in words.
- Show derivations stepwise rather than jumping to the final result when derivation is a learning outcome.
- Check algebra, signs, indexing, boundary conditions, units, and numeric substitutions independently.
- Use consistent notation throughout. Distinguish scalars, vectors, matrices, sets, random variables, and functions visually where standard notation permits.
- Number equations if they are referenced later. Avoid splitting a multi-line derivation across pages unless continuation is clearly marked.
- For plots, state the function/data, domain/range, axes, units, and any omitted/normalised values.

## Exercises and solutions

Use practice to test the actual learning objectives. Include a range of recall, conceptual reasoning, tracing, derivation, implementation, and transfer tasks where suitable. Solutions should show enough reasoning to teach, not only the final answer. Keep hints and full solutions visually distinct. Do not include trick questions unless the misconception being tested is explained.

## Sources and uncertainty

Cite or identify authoritative sources for externally verified and version-sensitive claims. Prefer primary documentation. Do not fabricate page numbers, editions, APIs, compiler outputs, benchmark results, or citations. If sources disagree, explain the discrepancy and identify the version or context where each claim applies.
