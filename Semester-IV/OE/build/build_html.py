#!/usr/bin/env python3
"""Generate the browser-readable HTML companion from the authored Markdown."""
from pathlib import Path
import re
import subprocess
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
MD = ROOT / "OE_Computational_Techniques_Guide.md"
OUT = ROOT / "OE_Computational_Techniques_Guide.html"
TMP = ROOT / "build" / "OE_Computational_Techniques_Guide_html.md"
source = MD.read_text(encoding="utf-8")

start = source.index(r"\begin{titlepage}")
end_marker = r"\end{titlepage}"
end = source.index(end_marker, start) + len(end_marker)
cover = r'''<section class="cover">
<p class="eyebrow">PCCOE / OPEN ELECTIVE / SEMESTER IV</p>
<h1>COMPUTATIONAL<br>TECHNIQUES</h1>
<p class="subtitle">Statistics · Probability · Inference · Optimization</p>
<p class="deck">A numerical field guide for engineering students: concepts, derivations, worked problems, decision procedures and verified computations.</p>
<img src="diagrams/cover_motif.svg" alt="Three mathematical motifs: a normal distribution, a fitted regression line and a one-to-one assignment graph.">
<div class="meta">
<p><strong>Course</strong>BSH24OE07</p>
<p><strong>Edition</strong>3.0 / 21 December 2026</p>
<p><strong>Programme</strong>S.Y. B.Tech Computer Engineering</p>
<p><strong>Assessment</strong>FA 20 + SA 30 = 50 marks</p>
<p><strong>Institution</strong>PCCOE · Regulation 2023</p>
<p><strong>Syllabus</strong>Semester IV · 30 contact hours</p>
</div>
</section>'''
source = source[:start] + cover + source[end:]
source = re.sub(r"\\pagecolor\{Paper\}\s*\\color\{Ink\}\s*\\clearpage", "", source, count=1)
TMP.write_text(source, encoding="utf-8")

cmd = [
    "pandoc", str(TMP),
    "--from=markdown+tex_math_single_backslash+tex_math_dollars+raw_html+pipe_tables+fenced_code_blocks+fenced_code_attributes+bracketed_spans+smart",
    "--to=html5", "--standalone", "--toc", "--toc-depth=2", "--mathml",
    "--metadata", "title=Computational Techniques - BSH24OE07",
    "--metadata", "author=Study Reference Guide",
    "--css=build/html_theme.css",
    f"--resource-path={ROOT}",
    "--output", str(OUT),
]
subprocess.run(cmd, cwd=ROOT, check=True)

soup = BeautifulSoup(OUT.read_text(encoding="utf-8"), "html.parser")
if soup.title:
    soup.title.string = "Computational Techniques - BSH24OE07"
if soup.find(id="title-block-header"):
    soup.find(id="title-block-header").decompose()
cover_node = soup.find("section", class_="cover")
nav = soup.find("nav", id="TOC")
if cover_node and nav:
    cover_node.insert_after(nav)
OUT.write_text(str(soup), encoding="utf-8")
print("HTML:", OUT)
print("Bytes:", OUT.stat().st_size)
