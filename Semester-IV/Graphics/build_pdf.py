#!/usr/bin/env python3
"""Build the Graphics Programming guide through Pandoc + WeasyPrint."""
from pathlib import Path
from bs4 import BeautifulSoup
from weasyprint import HTML
import fitz
import re
import subprocess
import os

ROOT = Path(__file__).resolve().parent
MD = ROOT / "Graphics_Programming_Guide.md"
HTML_PATH = ROOT / "Graphics_Programming_Guide.html"
PDF = ROOT / "Graphics_Programming_Guide.pdf"

subprocess.run([
    "pandoc", str(MD),
    "--from=markdown+fenced_divs+pipe_tables+raw_html+implicit_figures",
    "--to=html5", "--standalone", "--toc", "--toc-depth=3",
    "--metadata", "title=Graphics Programming — From API Call to Rendered Pixel",
    "--metadata", "author=Graphics Programming Study Track",
    "--metadata", "subject=12-module C++ graphics, OpenGL, rasterization, ray tracing, PBR, Vulkan and wgpu field guide",
    "--highlight-style=tango", "--css=style.css", "--resource-path=.",
    "--output", str(HTML_PATH)
], cwd=ROOT, check=True)

soup = BeautifulSoup(HTML_PATH.read_text(encoding="utf-8"), "html.parser")
if soup.title:
    soup.title.string = "Graphics Programming — From API Call to Rendered Pixel"
# Pandoc's auto title header duplicates the authored cover.
title_block = soup.find(id="title-block-header")
if title_block:
    title_block.decompose()
nav = soup.find("nav", id="TOC")
cover = soup.find(class_="cover")
if nav and cover:
    toc_title = soup.new_tag("h1")
    toc_title["class"] = ["toc-title"]
    toc_title.string = "Contents"
    nav.insert(0, toc_title)
    cover.insert_after(nav)
HTML_PATH.write_text(str(soup), encoding="utf-8")

HTML(string=HTML_PATH.read_text(encoding="utf-8"), base_url=str(ROOT)).write_pdf(str(PDF))

# Build an outline from actual headings found in the rendered page text.
doc = fitz.open(PDF)
page_text = [re.sub(r"\s+", " ", page.get_text()).lower() for page in doc]
headings = [
    (1, "1. Route map"), (1, "2. The pipeline at a glance"),
    (1, "3. Module 0 - Audit and Arch setup"), (1, "4. Module 1 - Graphics math"),
    (1, "5. Module 2 - Pipeline, buffers and draw calls"), (1, "6. Module 3 - Software rasterizer"),
    (1, "7. Module 4 - Shaders and GLSL"), (1, "8. Module 5 - Lighting"),
    (1, "9. Module 6 - Real scenes and model viewing"), (1, "10. Module 7 - Ray tracing and path tracing"),
    (1, "11. Module 8 - PBR and advanced rendering"), (1, "12. Module 9 - Modern APIs: Vulkan and wgpu"),
    (1, "13. Module 10 - Engine thinking"), (1, "14. Module 11 - Capstone choices and acceptance criteria"),
    (1, "15. Debugging checklist"), (1, "16. Core API / math cheat sheet"),
    (1, "17. Execution log and supplied examples"), (1, "18. Changelog and known limitations"),
    (1, "References - primary and learning sources")
]
def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()

# Ignore the cover and multi-level contents pages so bookmarks point to the
# actual section, not the first occurrence of its name in the TOC.
content_start_index = 4

def find_actual_page(title: str, minimum_index: int = content_start_index):
    key = norm(title)
    for i in range(minimum_index, len(page_text)):
        if key in norm(page_text[i]):
            return i + 1
    return None

outline = []
for level, title in headings:
    minimum = 2 if title in {"1. Route map"} else content_start_index
    target = find_actual_page(title, minimum)
    if target is not None:
        outline.append([level, title, target])
# Add granular bookmarks for all 12 modules and main reference subsections.
for n, title in enumerate([
    "Module 0 - Audit and Arch setup", "Module 1 - Graphics math",
    "Module 2 - Pipeline, buffers and draw calls", "Module 3 - Software rasterizer",
    "Module 4 - Shaders and GLSL", "Module 5 - Lighting",
    "Module 6 - Real scenes and model viewing", "Module 7 - Ray tracing and path tracing",
    "Module 8 - PBR and advanced rendering", "Module 9 - Modern APIs: Vulkan and wgpu",
    "Module 10 - Engine thinking", "Module 11 - Capstone choices and acceptance criteria"
]):
    found = find_actual_page(title)
    if found and not any(entry[1] == title for entry in outline):
        outline.append([2, title, found])
# Sort bookmarks by page while retaining module-first hierarchy; unique by title.
seen = set()
outline = [o for o in outline if not (o[1] in seen or seen.add(o[1]))]
if outline:
    doc.set_toc(outline)
doc.set_metadata({
    "title": "Graphics Programming — From API Call to Rendered Pixel",
    "author": "Graphics Programming Study Track",
    "subject": "12-module C++ graphics, OpenGL pipeline, software rasterization, ray tracing, PBR, Vulkan and wgpu",
    "keywords": "Graphics, OpenGL, GLSL, C++20, Rasterizer, Ray Tracing, PBR, Vulkan, wgpu, raylib",
    "creator": "Pandoc 3.1.11.1 + WeasyPrint 68.0 + PyMuPDF 1.26.7"
})
temp = PDF.with_name("Graphics_Programming_Guide_bookmarked.pdf")
doc.save(temp, garbage=4, deflate=True)
doc.close()
os.replace(temp, PDF)
final = fitz.open(PDF)
print(f"HTML: {HTML_PATH}")
print(f"PDF: {PDF}")
print(f"Pages: {final.page_count}")
print(f"Bookmarks: {len(final.get_toc())}")
print(f"File bytes: {PDF.stat().st_size}")
final.close()
