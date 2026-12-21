#!/usr/bin/env python3
"""Build MIS PDF from Markdown using Pandoc + Chromium; add PDF outline metadata."""
from pathlib import Path
import base64
import re
import subprocess
import os

import fitz
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
MD = ROOT / "MIS_Study_Guide.md"
HTML_PATH = ROOT / "MIS_Study_Guide.html"
PDF = ROOT / "MIS_Study_Guide.pdf"

pandoc_cmd = [
    "pandoc", str(MD),
    "--from=markdown+fenced_divs+pipe_tables+fenced_code_attributes+raw_html",
    "--to=html5", "--standalone", "--toc", "--toc-depth=2",
    "--metadata", "title=Management Information Systems - BCE24EM01",
    "--metadata", "author=Study Reference Guide",
    "--highlight-style=tango", "--css=style.css", "--resource-path=.",
    "--output", str(HTML_PATH),
]
subprocess.run(pandoc_cmd, cwd=ROOT, check=True)

# Put the generated TOC after the authored cover; remove duplicate cover title.
soup = BeautifulSoup(HTML_PATH.read_text(encoding="utf-8"), "html.parser")
if soup.title:
    soup.title.string = "Management Information Systems - BCE24EM01"
title_block = soup.find(id="title-block-header")
if title_block:
    title_block.decompose()
nav = soup.find("nav", id="TOC")
cover = soup.find(class_="cover")
if nav and cover:
    for anchor_id in ("#management-information-systems", "#study-and-practical-reference-guide"):
        anchor = nav.find("a", href=anchor_id)
        if anchor:
            item = anchor.find_parent("li")
            if item:
                item.decompose()
    cover.insert_after(nav)
# Inline local CSS and images so Chromium can render without a network origin.
css_link = soup.find("link", rel="stylesheet")
if css_link:
    style_tag = soup.new_tag("style")
    style_tag.string = (ROOT / "style.css").read_text(encoding="utf-8")
    css_link.replace_with(style_tag)
for image_tag in soup.find_all("img"):
    source = image_tag.get("src", "")
    if source and not source.startswith(("data:", "https://", "http://")):
        asset = (ROOT / source).resolve()
        if not asset.is_file():
            raise FileNotFoundError(f"Image asset not found: {asset}")
        suffix = asset.suffix.lower()
        mime = {".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg"}.get(suffix)
        if not mime:
            raise ValueError(f"Unsupported image type: {asset}")
        payload = base64.b64encode(asset.read_bytes()).decode("ascii")
        image_tag["src"] = f"data:{mime};base64,{payload}"
HTML_PATH.write_text(str(soup), encoding="utf-8")

console_errors = []
with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=True,
        executable_path="/usr/bin/chromium",
        args=["--no-sandbox"],
    )
    page = browser.new_page(viewport={"width": 1200, "height": 900}, device_scale_factor=1)
    page.on("pageerror", lambda exc: console_errors.append(str(exc)))
    page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)
    page.set_content(str(soup), wait_until="load")
    page.emulate_media(media="print")
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(250)
    page.pdf(
        path=str(PDF),
        format="A4",
        print_background=True,
        prefer_css_page_size=True,
        display_header_footer=False,
        tagged=True,
    )
    browser.close()

if console_errors:
    for error in console_errors:
        print("BROWSER ERROR:", error)
    raise SystemExit("Chromium page errors detected")

# Add PDF outline/bookmarks based on authored H1/H2 headings after the TOC.
doc = fitz.open(PDF)
page_text = [pg.get_text("text") for pg in doc]
content_start = next((i for i, text in enumerate(page_text) if "Source note" in text), 0)

def norm(value: str) -> str:
    value = value.lower().replace("’", "'").replace("–", "-").replace("—", "-")
    return re.sub(r"[^a-z0-9]+", " ", value).strip()

headings = []
for tag in soup.find_all(["h1", "h2"]):
    if tag.find_parent(class_="cover") or tag.find_parent("nav", id="TOC"):
        continue
    text = tag.get_text(" ", strip=True)
    if not text:
        continue
    level = 1 if tag.name == "h1" else 2
    needle = norm(text)
    found_page = None
    for index in range(content_start, len(page_text)):
        if needle in norm(page_text[index]):
            found_page = index + 1
            break
    if found_page is not None:
        headings.append([level, text, found_page])
    else:
        print("BOOKMARK NOT MATCHED:", text)

if headings:
    if headings[0][0] != 1:
        headings[0][0] = 1
    doc.set_toc(headings)
doc.set_metadata({
    "title": "Management Information Systems - BCE24EM01",
    "author": "Study Reference Guide",
    "subject": "PCCOE Regulation 2023, Semester IV MIS syllabus study reference",
    "keywords": "MIS, TPS, DSS, EIS, database, data warehouse, CRM, ERP, SCM, e-business",
    "creator": "Pandoc + Chromium + PyMuPDF",
})
tmp = PDF.with_name("MIS_Study_Guide_bookmarked.pdf")
doc.save(tmp, garbage=4, deflate=True)
doc.close()
os.replace(tmp, PDF)

final = fitz.open(PDF)
print(f"HTML: {HTML_PATH}")
print(f"PDF: {PDF}")
print(f"Pages: {final.page_count}")
print(f"Bookmarks: {len(final.get_toc())}")
print(f"External links: {sum(1 for pg in final for link in pg.get_links() if link.get('uri'))}")
final.close()
