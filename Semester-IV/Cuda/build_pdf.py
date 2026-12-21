#!/usr/bin/env python3
"""Build the CUDA field guide with the create_pdf.zip editorial production method."""
from __future__ import annotations
from pathlib import Path
import os
import re
import subprocess
import fitz
from bs4 import BeautifulSoup
from weasyprint import HTML

ROOT = Path(__file__).resolve().parent
MD = ROOT / "CUDA_GPU_Programming_Guide.md"
HTML_PATH = ROOT / "CUDA_GPU_Programming_Guide.html"
PDF = ROOT / "CUDA_GPU_Programming_Guide.pdf"

if not MD.is_file():
    raise SystemExit(f"Missing Markdown source: {MD}")

cmd = [
    "pandoc", str(MD),
    "--from=markdown+fenced_divs+pipe_tables+fenced_code_attributes+implicit_figures+raw_html",
    "--to=html5", "--standalone", "--toc", "--toc-depth=1",
    "--metadata", "title=CUDA GPU Programming - Field Guide",
    "--metadata", "author=CUDA Field Guide",
    "--highlight-style=tango", "--css=style.css", "--resource-path=.",
    "--output", str(HTML_PATH),
]
subprocess.run(cmd, cwd=ROOT, check=True)

soup = BeautifulSoup(HTML_PATH.read_text(encoding="utf-8"), "html.parser")
if soup.title:
    soup.title.string = "CUDA GPU Programming - Field Guide"

# Remove Pandoc's spare title block; the authored cover is the real title page.
title_block = soup.find(id="title-block-header")
if title_block:
    title_block.decompose()

cover = soup.find(class_="cover")
nav = soup.find("nav", id="TOC")
if not cover:
    raise SystemExit("Cover section not found; verify the fenced-div Markdown source.")
if not nav:
    raise SystemExit("Generated table of contents not found.")

# Remove the cover title from the TOC, then place TOC immediately after cover.
cover_ids = {"#cuda-gpu-programming", "#from-vector-addition-to-optimized-gpu-kernels"}
for anchor in list(nav.find_all("a", href=True)):
    if anchor.get("href") in cover_ids:
        li = anchor.find_parent("li")
        if li:
            li.decompose()
cover.insert_after(nav)

# Add a small editorial kicker and turn each module into a distinct opener archetype.
module_names = {
    0: "ENVIRONMENT / TOOLCHAIN",
    1: "EXECUTION MODEL",
    2: "MEMORY HIERARCHY",
    3: "PARALLEL PATTERNS",
    4: "MATRIX COMPUTATION",
    5: "PERFORMANCE ENGINEERING",
    6: "ADVANCED EXECUTION",
    7: "LIBRARIES / ECOSYSTEM",
    8: "GRAPHICS INTEROPERABILITY",
    9: "CAPSTONE / PORTFOLIO",
}
for h1 in list(soup.find_all("h1")):
    match = re.match(r"Module\s+(\d+)\s+[—-]", h1.get_text(" ", strip=True))
    if not match:
        continue
    number = int(match.group(1))
    previous = h1.find_previous_sibling()
    if previous and previous.name == "hr":
        previous.decompose()  # Do not leave a separator on a page by itself before the module opener.
    opener = soup.new_tag("section")
    opener["class"] = ["module-opener"]
    kicker = soup.new_tag("p")
    kicker["class"] = ["chapter-kicker"]
    kicker.string = f"CUDA FIELD GUIDE  /  MODULE {number:02d}  /  {module_names.get(number, 'STUDY MODULE')}"
    h1.insert_before(opener)
    opener.append(kicker)
    opener.append(h1.extract())
    # Module outcome block is authored immediately after the H1.
    sibling = opener.find_next_sibling()
    if sibling and sibling.name == "blockquote" and "Module outcome:" in sibling.get_text(" ", strip=True):
        opener.append(sibling.extract())

# Add accessible titles to figures and a stable HTML lang attribute.
html_tag = soup.find("html")
if html_tag:
    html_tag["lang"] = "en"
for figure in soup.find_all("figure"):
    image = figure.find("img")
    caption = figure.find("figcaption")
    if image and caption:
        image["aria-describedby"] = caption.get("id", "")

HTML_PATH.write_text(str(soup), encoding="utf-8")
HTML(string=HTML_PATH.read_text(encoding="utf-8"), base_url=str(ROOT)).write_pdf(str(PDF))

# Add explicit bookmarks from real headings and page positions.
doc = fitz.open(PDF)
page_text = [page.get_text("text") for page in doc]

def normalize(text: str) -> str:
    text = text.lower().replace("’", "'").replace("–", "-").replace("—", "-").replace("→", "->")
    return re.sub(r"[^a-z0-9]+", " ", text).strip()

content_start = next((i for i, text in enumerate(page_text) if "Follow the modules in order" in text), 0)
bookmarks = []
missing = []
last_level = 0
for heading in soup.find_all(["h1", "h2", "h3"]):
    if heading.find_parent(class_="cover") is not None:
        continue
    text = heading.get_text(" ", strip=True)
    if not text:
        continue
    requested_level = {"h1": 1, "h2": 2, "h3": 3}[heading.name]
    needle = normalize(text)
    page_no = None
    for index, page in enumerate(doc[content_start:], start=content_start):
        # Match the heading's own text block, not a later prose mention or TOC entry.
        for block in page.get_text("blocks"):
            if len(block) < 5 or not needle:
                continue
            block_text = normalize(str(block[4]))
            matched = needle in block_text if heading.name == "h1" else block_text.startswith(needle)
            if matched:
                page_no = index + 1
                break
        if page_no is not None:
            break
    if page_no is None:
        missing.append(text)
        continue
    level = min(requested_level, last_level + 1) if last_level else 1
    last_level = level
    bookmarks.append([level, text, page_no])

if bookmarks:
    doc.set_toc(bookmarks)
doc.set_metadata({
    "title": "CUDA GPU Programming - Field Guide",
    "author": "CUDA Field Guide",
    "subject": "CUDA C++ from vector addition through memory, parallel patterns, tiled GEMM, profiling and graphics interoperability",
    "keywords": "CUDA, C++, GPU, SIMT, RTX 5050, sm_120, GEMM, profiling, memory hierarchy, compute shaders",
    "creator": "Pandoc + WeasyPrint + PyMuPDF; create_pdf.zip educational-PDF workflow",
})
tmp = PDF.with_name("CUDA_GPU_Programming_Guide_bookmarked.pdf")
doc.save(tmp, garbage=4, deflate=True)
doc.close()
os.replace(tmp, PDF)

final = fitz.open(PDF)
print("HTML:", HTML_PATH)
print("PDF:", PDF)
print("Pages:", final.page_count)
print("Bookmarks:", len(final.get_toc()))
print("Unmatched bookmark headings:", len(missing))
for heading in missing:
    print("UNMATCHED:", heading)
final.close()
