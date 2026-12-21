#!/usr/bin/env python3
"""Build the Cybersecurity Field Guide from Markdown using Pandoc + WeasyPrint."""
from __future__ import annotations

from pathlib import Path
import json
import re
import subprocess

from bs4 import BeautifulSoup
from weasyprint import HTML
import fitz

ROOT = Path(__file__).resolve().parents[1]
MD = ROOT / "Cybersecurity_Field_Guide.md"
HTML_PATH = ROOT / "Cybersecurity_Field_Guide.html"
PDF = ROOT / "Cybersecurity_Field_Guide.pdf"

PANDOC = [
    "pandoc", str(MD),
    "--from=markdown+fenced_divs+pipe_tables+fenced_code_attributes+raw_html+implicit_figures+link_attributes",
    "--to=html5", "--standalone", "--toc", "--toc-depth=2",
    "--metadata", "title=Cybersecurity Field Guide",
    "--metadata", "author=Security Engineering Study Notes",
    "--metadata", "date=21 December 2026",
    "--highlight-style=tango",
    "--css=style.css",
    "--resource-path=.",
    "--output", str(HTML_PATH),
]
subprocess.run(PANDOC, cwd=ROOT, check=True)

# Reorder Pandoc's TOC after the authored cover and remove duplicate title links.
soup = BeautifulSoup(HTML_PATH.read_text(encoding="utf-8"), "html.parser")
if soup.title:
    soup.title.string = "Cybersecurity Field Guide — Version 2.0"
for title_block_id in ("title-block-header",):
    title_block = soup.find(id=title_block_id)
    if title_block:
        title_block.decompose()

cover = soup.find(class_="cover")
nav = soup.find("nav", id="TOC")
if cover and nav:
    for href in ("#cybersecurity", "#binary-exploitation-reverse-engineering-web-security-pentesting"):
        anchor = nav.find("a", href=href)
        if anchor:
            parent_li = anchor.find_parent("li")
            if parent_li:
                parent_li.decompose()
    # The visual contents page lists major sections only; the PDF outline below
    # retains every H1/H2 for detailed navigation.
    for nested in list(nav.select("ul ul")):
        nested.decompose()
    cover.insert_after(nav)

# Mark authored phase headings as chapter starts; keep every figure and caption together.
for heading in soup.find_all("h1"):
    label = heading.get_text(" ", strip=True)
    if label.startswith("Phase ") or label in {"Quick reference"}:
        heading["class"] = list(heading.get("class", [])) + ["chapter-opener"]

HTML_PATH.write_text(str(soup), encoding="utf-8")
HTML(string=HTML_PATH.read_text(encoding="utf-8"), base_url=str(ROOT)).write_pdf(
    str(PDF), presentational_hints=True
)

# Add explicit bookmarks based on authored H1/H2 headings and rendered page text.
doc = fitz.open(PDF)
page_texts = [p.get_text("text") for p in doc]


def norm(value: str) -> str:
    value = value.lower().replace("’", "'").replace("–", "-").replace("—", "-")
    return re.sub(r"[^a-z0-9]+", " ", value).strip()


def locate_page(label: str) -> int | None:
    needle = norm(label)
    # Start after cover and table of contents so links target real content pages.
    start_index = 0
    for i, txt in enumerate(page_texts):
        if "How to use this guide" in txt:
            start_index = i
            break
    for i in range(start_index, len(page_texts)):
        if needle and needle in norm(page_texts[i]):
            return i + 1
    return None

bookmarks = []
missing = []
body = soup.body
seen_phase_h1 = False
if body:
    for heading in body.find_all(["h1", "h2"]):
        label = heading.get_text(" ", strip=True)
        if not label or heading.find_parent(class_="cover"):
            continue
        if label.lower() == "cybersecurity":
            continue
        # Skip any headings that belong to the generated TOC.
        if heading.find_parent("nav", id="TOC"):
            continue
        if heading.name == "h1":
            level = 1
            seen_phase_h1 = True
        else:
            level = 2 if seen_phase_h1 else 1
        page = locate_page(label)
        if page is not None:
            bookmarks.append([level, label, page])
        else:
            missing.append(label)

# Avoid duplicate labels/entries with same level/page.
seen = set()
clean = []
for item in bookmarks:
    key = (item[0], item[1], item[2])
    if key not in seen:
        seen.add(key)
        clean.append(item)
if clean:
    doc.set_toc(clean)

doc.set_metadata({
    "title": "Cybersecurity Field Guide — Binary Exploitation, Reverse Engineering, Web Security and Pentesting",
    "author": "Security Engineering Study Notes",
    "subject": "Practical self-study field guide for Linux x86-64 security",
    "keywords": "Linux, x86-64, ELF, reverse engineering, binary exploitation, web security, OWASP, CTF, pentesting",
    "creator": "Pandoc + WeasyPrint + PyMuPDF",
})
tmp = PDF.with_name("Cybersecurity_Field_Guide_bookmarked.pdf")
doc.save(tmp, garbage=4, deflate=True)
doc.close()
tmp.replace(PDF)

final = fitz.open(PDF)
print(f"Markdown: {MD}")
print(f"HTML: {HTML_PATH}")
print(f"PDF: {PDF}")
print(f"Pages: {final.page_count}")
print(f"Bookmarks: {len(final.get_toc())}")
print(f"Unmatched authored headings: {len(missing)}")
for label in missing:
    print("UNMATCHED HEADING:", label)
final.close()

# Save an inspectable build manifest for release QA.
manifest = {
    "subject": "Cybersecurity Field Guide v2.0",
    "built_with": {"pandoc": "3.1.11.1", "weasyprint": "68.0", "pymupdf": fitz.VersionBind},
    "pdf_pages": fitz.open(PDF).page_count,
    "bookmark_count": len(clean),
    "unmatched_headings": missing,
}
(ROOT / "build" / "build_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
