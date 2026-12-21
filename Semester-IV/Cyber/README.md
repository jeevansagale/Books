# Cybersecurity Field Guide v2.0

A 43-page A4 practical self-study guide for Linux x86-64 security: foundational Linux/networking, computer internals, reverse engineering, binary exploitation, web application security, assessment methodology, fuzzing/malware concepts and capstone specialization.

## Main files

- `Cybersecurity_Field_Guide.pdf` - final A4 guide with clickable links and PDF bookmarks.
- `Cybersecurity_Field_Guide.md` - editable content source.
- `Cybersecurity_Field_Guide.html` - editable generated HTML.
- `style.css` - print/editorial design system.
- `coverage_matrix.json` and `coverage-report.md` - 56-item source-to-section-to-page traceability.
- `visual_qa_notes.md` and `build/qa/qa_report.md` - render inspection and automated preflight findings.
- `examples/` - local C/Python/shell labs, scope and write-up templates.
- `diagrams/` - editable Graphviz `.dot` and rendered SVG diagrams.
- `evidence/` - captured outputs and tested environment metadata.

## Scope and authorization

The guide's intended targets are owned local programs, disposable VMs/containers, CTF challenges within event rules, and explicitly authorized training-platform labs. Do not scan or exploit third-party systems without written authorization and defined scope. Stop if the test exceeds scope, affects availability, exposes real user data or secrets, or behaves outside the agreed plan.

The ret2win program is a local console-only toy. It prints a benign lab marker and exits; it does not spawn a shell, create a network listener, persist, or change privileges. Vulnerable demonstrations must not be deployed as services.

## What was executed in the build environment

- Endianness C example: compiled and run; confirmed `78 56 34 12` byte order for `0x12345678` on x86-64.
- Stack overflow ASan example: compiled and run; ASan reported the expected stack-buffer-overflow. The safe counterpart accepted a short name and rejected an oversized input.
- Ret2win local toy: compiled and run; local helper reached the benign `win()` function; assertion passed. The address/offset is build-specific.
- SQLite parameter-binding example: executed against in-memory SQLite; assertions passed.
- Loopback HTTP example: executed against `127.0.0.1`; assertions passed.
- Toy parser: compiled with Clang ASan/UBSan; valid, malformed and oversized inputs behaved as expected; boundary assertions passed.
- Graphviz diagram sources: re-rendered as SVG and XML-validated.

Not installed in the PDF build environment: GDB, Ghidra, Burp Suite, Nmap, Wireshark/tshark, Docker, AFL++ and pwntools. Their respective commands/workflows are included but marked as not executed. The AFL++ target itself is compile- and boundary-tested, but no AFL++ fuzz campaign was run.

## Arch Linux notes

Arch is rolling-release. Package versions and dependencies change. The guide's package names were checked on 21 December 2026 against the Arch package database. The current Ghidra package requires Java 25; inspect `pacman -S` transaction details and `archlinux-java status` before changing the system default if other projects use a different JDK. AUR build recipes are user-submitted: inspect PKGBUILDs and dependencies before installing.

## Rebuild

Prerequisites: Python 3.13, Pandoc 3.1.11.1, Graphviz (only when regenerating diagrams), the packages in `requirements-build.txt`, and local Inter / Noto Serif / DejaVu Sans Mono fonts.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-build.txt
python build/build_pdf.py
```

The build uses Pandoc → HTML/CSS → WeasyPrint (Path B), then PyMuPDF adds metadata and bookmarks. It does not depend on a working Chromium navigation context.

## Run the safe local examples

From the project root:

```bash
./examples/build_and_test_stack.sh
./examples/build_ret2win.sh
python examples/secure_query_demo.py
python examples/local_http_demo.py
```

The endianness C example is built with `gcc -std=c17 -Wall -Wextra -Wpedantic examples/endianness_demo.c -o endianness_demo`. The AFL++ target is `examples/toy_parser.c`; the bounded one-minute fuzz recipe is `./examples/run_afl_lab.sh` and requires AFL++ installed. The pwntools I/O demo is `examples/pwntools_local_demo.py`; it requires pwntools installed in a Python virtual environment.

## QA

Final PDF renders are captured in the project QA folder during production. The bundled educational-PDF skill's `audit_pdf.py` and `validate_coverage.py` are used. The delivery ZIP includes the contact sheet and audit reports, but excludes per-page temporary renders, build cache and compiled binaries. Five automated overlap warnings were inspected at full size and found to be false positives from the PDF text-block geometry; see `visual_qa_notes.md` for page numbers and details.
