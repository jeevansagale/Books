# DBMS PDF production QA — v2.0

| Check | Result |
|---|---|
| Syllabus coverage | 62/62 mapped; 0 excluded; 0 incomplete |
| PDF | 45 A4 pages; searchable text; 46 bookmarks |
| Render QA | Every page rendered at 160 DPI; contact sheet reviewed; flagged diagrams inspected individually |
| Python reference checks | Passed: fixtures, FD closures, precedence graph, transfer arithmetic |
| SQLite portable SQL cross-check | Passed: aggregates, joins, EXISTS, UNION, subquery and simple view |
| MongoDB JavaScript syntax | Both scripts passed `node --check` |
| MySQL server execution | Not executed; server/client binaries unavailable |
| MongoDB server execution | Not executed; server/client binaries unavailable |

## Visual-review findings

- Automated small-text warnings on pages 7, 19 and 27 relate to labels in the three-schema, normalization and CAP vector diagrams. Each page was inspected at full resolution; labels are present, not clipped, and vector content remains zoomable.
- A previously detected blank page before Unit V was removed by correcting the page-break rule; final render contains 45 pages with no blank page.
- The query-processing pipeline was redrawn as a two-column flow with larger labels after the first visual review.
- No material text overlap, clipped tables, truncated code blocks or orphaned final-page fragments were found in the final render.

## Execution evidence

- `examples/verify_reference.py`: passed all fixture, functional-dependency, precedence-cycle and transfer assertions.
- `examples/verify_sqlite_portable.py`: passed all portable SQLite checks.
- Both MongoDB `.js` files passed `node --check`; syntax validation is not database execution.
- The words `NaN`, `TODO`, `!!` and unresolved `undefined` placeholders were not found in extracted PDF text. SQL/MongoDB engine scripts remain unexecuted.

## Limitations

The original university syllabus PDF was not supplied. One course-assessment notation discrepancy (`PR 50` versus `OR 50`) remains flagged for primary-source confirmation.
