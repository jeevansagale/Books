#!/usr/bin/env python3
"""Build the Rust field guide with Pandoc, WeasyPrint and PyMuPDF."""
from __future__ import annotations
from pathlib import Path
import re
import subprocess
import fitz
from bs4 import BeautifulSoup
from weasyprint import HTML

ROOT = Path(__file__).resolve().parents[1]
MD = ROOT / "Rust_Programming_Guide.md"
HTML_PATH = ROOT / "Rust_Programming_Guide.html"
PDF = ROOT / "Rust_Programming_Guide.pdf"

cmd = [
    "pandoc", str(MD),
    "--from=markdown+fenced_divs+pipe_tables+fenced_code_attributes+implicit_figures+raw_html",
    "--to=html5", "--standalone", "--toc", "--toc-depth=1",
    "--metadata", "title=Rust Programming — Systems Programming and Standard Library",
    "--metadata", "author=Personal Learning Reference",
    "--highlight-style=monochrome",
    "--css=style.css",
    "--resource-path=.:diagrams:examples",
    "--output", str(HTML_PATH),
]
subprocess.run(cmd, cwd=ROOT, check=True)

soup = BeautifulSoup(HTML_PATH.read_text(encoding="utf-8"), "html.parser")
if soup.title:
    soup.title.string = "Rust Programming — Systems Programming and Standard Library"
# The custom cover is the title page; suppress Pandoc's duplicate title block.
title_block = soup.find(id="title-block-header")
if title_block:
    title_block.decompose()
nav = soup.find("nav", id="TOC")
cover = soup.find(class_="cover")
if nav and cover:
    for anchor in list(nav.find_all("a")):
        href = (anchor.attrs or {}).get("href", "")
        if href in {"#rust-programming", "#systems-programming-standard-library-and-practical-projects"}:
            li = anchor.find_parent("li")
            if li:
                li.decompose()
    cover.insert_after(nav)
# Set language explicitly for assistive technology and reliable metadata.
if soup.html:
    soup.html["lang"] = "en"
HTML_PATH.write_text(str(soup), encoding="utf-8")

HTML(string=HTML_PATH.read_text(encoding="utf-8"), base_url=str(ROOT)).write_pdf(str(PDF), presentational_hints=True)

# Add meaningful PDF bookmarks. Each bookmark points to the first substantive
# page of its chapter rather than to the chapter name in the table of contents.
doc = fitz.open(PDF)
page_text = [p.get_text("text") for p in doc]

def normalize(value: str) -> str:
    value = value.lower().replace("’", "'").replace("–", "-").replace("—", "-").replace("`", "")
    return re.sub(r"[^a-z0-9]+", " ", value).strip()

def page_for(anchor: str):
    needle = normalize(anchor)
    for i, text in enumerate(page_text):
        if needle in normalize(text):
            return i + 1
    return None

outline = [
    (1, "Module 0 — Setup, toolchain and Cargo", "0.1 Rust is a toolchain"),
    (1, "Module 1 — Language basics", "1.1 Mutability, binding and shadowing"),
    (1, "Module 2 — Ownership, moves and borrowing", "2.1 Compiler error first"),
    (1, "Module 3 — Structs, enums and pattern matching", "3.1 Structs and impl"),
    (1, "Module 4 — Error handling and collections", "4.1 Errors are values"),
    (1, "Module 5 — Traits and generics", "5.1 Generics"),
    (1, "Module 6 — Lifetimes", "6.1 Compiler error first"),
    (1, "Module 7 — Closures and iterators", "7.1 Closures"),
    (1, "Module 8 — Smart pointers", "8.1 Why smart pointers exist"),
    (1, "Module 9 — Modules, crates and testing", "9.1 Modules and visibility"),
    (1, "Module 10 — Threads, synchronization and async", "10.1 Threads"),
    (1, "Module 11 — Unsafe Rust and FFI", "11.1 unsafe does not mean"),
    (1, "Module 12 — Systems projects", "12.1 Project ladder"),
    (1, "Standard library reference", "13.1 What exactly is"),
    (1, "Quick reference", "Cargo command sheet"),
    (2, "Your current learning baseline", "Your current learning baseline"),
    (2, "Rustlings setup and PATH", "Rustlings"),
    (2, "Ownership mental model", "Ownership is a transfer"),
    (2, "Crossterm and Ratatui architecture", "Your Crossterm + Ratatui mental model"),
    (2, "Limitations and verification", "Limitations and verification register"),
    (2, "References", "References — official and primary sources"),
]
contents_start = page_for("How this guide is organized") or 1
bookmarks = []
missing = []
for level, title, anchor in outline:
    page = page_for(anchor)
    if page is None:
        missing.append((title, anchor))
        continue
    bookmarks.append([level, title, page])
if bookmarks:
    # Ensure an opening top-level bookmark exists and avoid TOC-only destinations.
    doc.set_toc(bookmarks)
doc.set_metadata({
    "title": "Rust Programming — Systems Programming and Standard Library",
    "author": "Personal Learning Reference",
    "subject": "Rust ownership, borrowing, lifetimes, standard library, concurrency and systems projects",
    "keywords": "Rust, Rust 2024, ownership, borrowing, lifetimes, Cargo, std, Tokio, Ratatui, Crossterm",
    "creator": "Pandoc + WeasyPrint + PyMuPDF",
})
temp = PDF.with_name("Rust_Programming_Guide_bookmarked.pdf")
doc.save(temp, garbage=4, deflate=True)
doc.close()
temp.replace(PDF)

final = fitz.open(PDF)
print(f"HTML: {HTML_PATH}")
print(f"PDF: {PDF}")
print(f"Pages: {final.page_count}")
print(f"Bookmarks: {len(final.get_toc())}")
print(f"Unmatched bookmark anchors: {len(missing)}")
for title, anchor in missing:
    print(f"MISSING BOOKMARK: {title!r} ({anchor})")
final.close()
