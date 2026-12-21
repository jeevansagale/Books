# Coverage report — Cybersecurity Field Guide v2.0

- Required source items: **56**
- Covered in rendered PDF: **56**
- Partial / not covered / excluded: **0**
- PDF pages: **43**
- Each matrix row records final 1-based PDF page numbers and specific section/example evidence.

The matrix establishes documentary topic coverage. It does not claim that every named external tool was executed: tool availability and runtime test status are recorded separately in `evidence/test_results.md`.

Validator: `validate_coverage.py` passed with 56/56 covered, 0 excluded and no structural/status issues. Semantic coverage was cross-checked against the uploaded `3_Cybersecurity_prompt.md` and final extracted PDF text.

## Semantic review

The final PDF was checked against all nine phases in the supplied `3_Cybersecurity_prompt.md`, including the mandatory safe-lab scope, three staged challenges per phase, vulnerability cards, Arch Linux setup and phase checklists. External applications absent from the build host are included as documented workflows, not falsely described as executed. Actual local example execution results are in `evidence/test_results.md`.
