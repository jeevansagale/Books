#!/usr/bin/env python3
"""Build the OE guide using the skill's LaTeX-first, reproducible pipeline."""
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
MD = ROOT / "OE_Computational_Techniques_Guide.md"
TEX_MD = ROOT / "build" / "OE_Computational_Techniques_Guide_tex.md"
HEADER = ROOT / "build" / "latex_header.tex"
OUTDIR = ROOT / "build" / "latex_output"
OUTDIR.mkdir(parents=True, exist_ok=True)
TEX = OUTDIR / "OE_Computational_Techniques_Guide.tex"
PDF = OUTDIR / "OE_Computational_Techniques_Guide.pdf"
FINAL_PDF = ROOT / "OE_Computational_Techniques_Guide.pdf"

# Keep the authored Markdown platform-neutral. For XeLaTeX, switch SVG assets
# to vector PDFs and make the two tall process charts inline (not floating), so
# they share pages with the surrounding procedure instead of creating sparse
# full-page floats.
source = MD.read_text(encoding="utf-8")
source = re.sub(r"(diagrams/[A-Za-z0-9_-]+)\.svg", r"\1.pdf", source)
replacements = {
    '![Transportation workflow from balancing and initial feasible allocation to MODI optimality check](diagrams/transportation_flow.pdf){width=80%}': r"\begin{center}" + "\n" + r"\includegraphics[width=0.72\textwidth]{diagrams/transportation_flow.pdf}" + "\n" + r"\captionof{figure}{Transportation workflow: balance the model, obtain a feasible basis, then use MODI reduced costs and closed-loop updates to test and improve optimality.}" + "\n" + r"\end{center}",
    '![Hungarian method: reductions, zero cover, matrix adjustment and independent assignments](diagrams/hungarian_flow.pdf){width=84%}': r"\begin{center}" + "\n" + r"\includegraphics[width=0.74\textwidth]{diagrams/hungarian_flow.pdf}" + "\n" + r"\captionof{figure}{Hungarian method: reduce rows and columns, cover zeros, adjust the matrix when necessary, and select independent assignments.}" + "\n" + r"\end{center}",
}
for old, new in replacements.items():
    if old not in source:
        raise RuntimeError(f"Expected process diagram markdown not found: {old}")
    source = source.replace(old, new, 1)

# Keep compact worked-example labels with the matrix/answer they introduce.
# This avoids a stranded heading at the foot of one page and its table on the next.
keep_with_next = {
    '**<strong>Column reduction</strong> (column minima are 0, 3, 1):**': r"\Needspace{9\baselineskip}" + "\n\n" + '**<strong>Column reduction</strong> (column minima are 0, 3, 1):**',
    '**Practice:** supplies `[20,30]`, demands `[10,25]`.  ': r"\Needspace{4\baselineskip}" + "\n\n" + '**Practice:** supplies `[20,30]`, demands `[10,25]`.  ',
    '**Online references actually checked for computational API behavior and additional study (accessed 21 Dec 2026):**': r"\Needspace{8\baselineskip}" + "\n\n" + '**Online references actually checked for computational API behavior and additional study (accessed 21 Dec 2026):**',
}
for old, new in keep_with_next.items():
    if old not in source:
        raise RuntimeError(f"Expected pagination anchor not found: {old}")
    source = source.replace(old, new, 1)
TEX_MD.write_text(source, encoding="utf-8")

# Rebuild TeX from the editable Markdown source.
cmd = [
    "pandoc", str(TEX_MD),
    "--from=markdown+tex_math_single_backslash+tex_math_dollars+raw_tex+pipe_tables+fenced_code_blocks+fenced_code_attributes+bracketed_spans+smart",
    "--to=latex", "--standalone", "--toc", "--toc-depth=2",
    "--metadata", "title=Computational Techniques - BSH24OE07",
    "--metadata", "author=Study Reference Guide",
    "--metadata", "subject=PCCOE Semester IV numerical study guide",
    "--highlight-style=tango",
    f"--include-in-header={HEADER}",
    "--variable=fontsize:11pt",
    "--variable=geometry:a4paper,margin=18mm,headheight=15pt,headsep=7mm,footskip=10mm",
    "--variable=figure-placement:!htbp",
    f"--resource-path={ROOT}",
    "--output", str(TEX),
]
subprocess.run(cmd, cwd=ROOT, check=True)
tex = TEX.read_text(encoding="utf-8")
# Pandoc emits a metadata \maketitle before the authored cover. Keep the
# metadata in PDF properties, but suppress that redundant title page.
tex = re.sub(r"\\begin\{document\}\s*\\maketitle\s*", r"\\begin{document}\n", tex, count=1)

# Pandoc injects the TOC before the body. Move it after the authored cover.
# This keeps the cover first and the TOC in roman-numbered front matter.
toc_match = re.search(
    r"\{\s*\\setcounter\{tocdepth\}\{2\}\s*\\tableofcontents\s*\}",
    tex,
)
if not toc_match:
    toc_match = re.search(r"\\tableofcontents", tex)
if not toc_match:
    raise RuntimeError("Pandoc TOC block not found; refusing to build out of order.")
toc_block = toc_match.group(0)
tex = tex[:toc_match.start()] + tex[toc_match.end():]
cover_end = tex.find(r"\end{titlepage}")
if cover_end < 0:
    raise RuntimeError("Authored title page not found in generated TeX.")
cover_end += len(r"\end{titlepage}")
front_matter = r"""
\clearpage
\pagecolor{Paper}
\color{Ink}
\pagenumbering{roman}
\setcounter{tocdepth}{2}
""" + toc_block + r"""
\clearpage
\pagenumbering{arabic}
\setcounter{page}{1}
"""
tex = tex[:cover_end] + "\n" + front_matter + tex[cover_end:]
TEX.write_text(tex, encoding="utf-8")

# Two passes settle LastPage references and PDF bookmarks/TOC links.
for pass_no in (1, 2):
    run = [
        "xelatex", "-interaction=nonstopmode", "-halt-on-error", "-file-line-error",
        "-output-directory", str(OUTDIR), str(TEX),
    ]
    p = subprocess.run(run, cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    (OUTDIR / f"xelatex-pass-{pass_no}.log").write_text(p.stdout, encoding="utf-8")
    if p.returncode:
        print(p.stdout[-8000:])
        raise SystemExit(f"XeLaTeX failed on pass {pass_no}; see {OUTDIR}/xelatex-pass-{pass_no}.log")

if not PDF.exists() or PDF.stat().st_size < 50_000:
    raise RuntimeError("PDF missing or unexpectedly small after XeLaTeX.")
shutil.copy2(PDF, FINAL_PDF)
print("Build path: Pandoc → XeLaTeX (two passes)")
print("Markdown:", MD)
print("TeX source:", TEX)
print("PDF:", FINAL_PDF)
print("PDF bytes:", FINAL_PDF.stat().st_size)
