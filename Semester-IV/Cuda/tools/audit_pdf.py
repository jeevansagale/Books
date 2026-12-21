#!/usr/bin/env python3
"""Render a PDF, create a page contact sheet, and report structural/layout warnings.

Requires PyMuPDF (fitz) and Pillow. The report is a preflight aid, not a substitute
for visually inspecting every rendered page.
"""
from __future__ import annotations
import argparse
import json
import math
import statistics
import sys
from pathlib import Path

try:
    import fitz
    from PIL import Image, ImageDraw, ImageFont
except ImportError as exc:
    print(f"Missing dependency: {exc}. Install with: python -m pip install pymupdf pillow", file=sys.stderr)
    raise SystemExit(2)


def area(rect: tuple[float, float, float, float]) -> float:
    return max(0.0, rect[2] - rect[0]) * max(0.0, rect[3] - rect[1])


def overlap_ratio(a: tuple[float, float, float, float], b: tuple[float, float, float, float]) -> float:
    x0, y0 = max(a[0], b[0]), max(a[1], b[1])
    x1, y1 = min(a[2], b[2]), min(a[3], b[3])
    inter = max(0.0, x1 - x0) * max(0.0, y1 - y0)
    denom = min(area(a), area(b))
    return inter / denom if denom > 0 else 0.0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("pdf", type=Path)
    ap.add_argument("--out-dir", type=Path, default=Path("pdf-qa"))
    ap.add_argument("--dpi", type=int, default=150)
    ap.add_argument("--columns", type=int, default=3)
    ap.add_argument("--thumb-width", type=int, default=420)
    ap.add_argument("--strict", action="store_true", help="Exit non-zero when warnings are found")
    args = ap.parse_args()

    if not args.pdf.is_file():
        print(f"ERROR: PDF not found: {args.pdf}", file=sys.stderr)
        return 2
    if args.dpi < 72 or args.dpi > 600:
        print("ERROR: --dpi must be between 72 and 600", file=sys.stderr)
        return 2

    args.out_dir.mkdir(parents=True, exist_ok=True)
    render_dir = args.out_dir / "pages"
    render_dir.mkdir(parents=True, exist_ok=True)
    warnings: list[dict] = []
    pages: list[dict] = []
    image_paths: list[Path] = []

    try:
        doc = fitz.open(args.pdf)
    except Exception as exc:
        print(f"ERROR: unable to open PDF: {exc}", file=sys.stderr)
        return 2

    if doc.page_count == 0:
        print("ERROR: PDF has no pages", file=sys.stderr)
        return 2

    matrix = fitz.Matrix(args.dpi / 72, args.dpi / 72)
    total_words = 0
    for index, page in enumerate(doc):
        pno = index + 1
        rect = page.rect
        blocks = page.get_text("blocks")
        text_blocks = []
        word_count = 0
        char_count = 0
        min_font = None
        tiny_chars = 0
        span_chars = 0
        for block in blocks:
            if len(block) < 7 or int(block[6]) != 0:
                continue
            text = str(block[4]).strip()
            if not text:
                continue
            bbox = tuple(float(x) for x in block[:4])
            text_blocks.append((bbox, text))
            word_count += len(text.split())
            char_count += len(text)
            if bbox[0] < -1 or bbox[1] < -1 or bbox[2] > rect.width + 1 or bbox[3] > rect.height + 1:
                warnings.append({"page": pno, "severity": "error", "kind": "text_outside_page", "detail": f"Text block extends outside page bounds: {bbox}"})

        data = page.get_text("dict")
        for block in data.get("blocks", []):
            if block.get("type") != 0:
                continue
            for line in block.get("lines", []):
                for span in line.get("spans", []):
                    txt = span.get("text", "")
                    if not txt.strip():
                        continue
                    size = float(span.get("size", 0))
                    min_font = size if min_font is None else min(min_font, size)
                    count = len(txt)
                    span_chars += count
                    if size < 7.5:
                        tiny_chars += count

        # Check intersections at text-line granularity rather than whole-block
        # granularity. Vector diagrams commonly put separate labels inside the
        # same node/container; their aggregate block rectangles can fully overlap
        # even though the rendered lines are visibly separated. Adjacent text
        # lines also have a small glyph-box overlap by design, so retain the 15%
        # threshold and ignore areas smaller than 12 pt^2.
        line_boxes = []
        for block_index, block in enumerate(data.get("blocks", [])):
            if block.get("type") != 0:
                continue
            for line_index, line in enumerate(block.get("lines", [])):
                line_text = "".join(span.get("text", "") for span in line.get("spans", [])).strip()
                if not line_text:
                    continue
                bbox = tuple(float(x) for x in line.get("bbox", (0, 0, 0, 0)))
                if area(bbox) >= 12:
                    line_boxes.append((bbox, block_index, line_index, line_text))
        for i, (box_a, block_a, line_a, text_a) in enumerate(line_boxes):
            for box_b, block_b, line_b, text_b in line_boxes[i + 1:]:
                if block_a == block_b:
                    continue  # Lines in one text block are already ordered by the renderer.
                ratio = overlap_ratio(box_a, box_b)
                if ratio >= 0.15:
                    warnings.append({
                        "page": pno,
                        "severity": "error",
                        "kind": "text_line_overlap",
                        "detail": f"Two independent text lines overlap materially ({ratio:.0%}): {text_a[:70]!r} / {text_b[:70]!r}.",
                    })

        image_count = len(page.get_images(full=True))
        total_words += word_count
        if word_count == 0 and image_count == 0:
            warnings.append({"page": pno, "severity": "warning", "kind": "empty_page", "detail": "No selectable text or embedded images detected; may be an intentional blank or a render/content issue."})
        if word_count > 850:
            warnings.append({"page": pno, "severity": "warning", "kind": "dense_page", "detail": f"High text density: {word_count} words. Inspect readability and spacing."})
        if span_chars and tiny_chars / span_chars > 0.15:
            warnings.append({"page": pno, "severity": "warning", "kind": "tiny_text", "detail": f"{tiny_chars / span_chars:.0%} of text characters use fonts smaller than 7.5 pt."})

        pix = page.get_pixmap(matrix=matrix, alpha=False)
        img_path = render_dir / f"page-{pno:03d}.png"
        pix.save(img_path)
        image_paths.append(img_path)
        pages.append({
            "page": pno,
            "width_pt": round(rect.width, 2),
            "height_pt": round(rect.height, 2),
            "word_count": word_count,
            "text_block_count": len(text_blocks),
            "image_count": image_count,
            "min_font_size_pt": round(min_font, 2) if min_font is not None else None,
            "tiny_text_character_ratio": round(tiny_chars / span_chars, 4) if span_chars else 0,
            "render": str(img_path),
        })

    # Contact sheet with page numbers and white gutters.
    thumbs = []
    for path in image_paths:
        with Image.open(path) as source:
            im = source.convert("RGB")
            target_h = max(1, int(im.height * args.thumb_width / im.width))
            im = im.resize((args.thumb_width, target_h), Image.Resampling.LANCZOS)
            thumbs.append(im.copy())
    cols = max(1, args.columns)
    gutter, label_h = 22, 30
    cell_w = args.thumb_width
    cell_h = max(im.height for im in thumbs) + label_h
    rows = math.ceil(len(thumbs) / cols)
    sheet = Image.new("RGB", (cols * cell_w + (cols + 1) * gutter, rows * cell_h + (rows + 1) * gutter), "#dedbd5")
    draw = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("DejaVuSans.ttf", 16)
    except Exception:
        font = ImageFont.load_default()
    for i, im in enumerate(thumbs):
        row, col = divmod(i, cols)
        x = gutter + col * (cell_w + gutter)
        y = gutter + row * (cell_h + gutter)
        draw.text((x, y + 4), f"PAGE {i + 1:03d}", fill="#303030", font=font)
        sheet.paste(im, (x, y + label_h))
    contact_path = args.out_dir / "contact-sheet.png"
    sheet.save(contact_path)

    report = {
        "pdf": str(args.pdf.resolve()),
        "file_size_bytes": args.pdf.stat().st_size,
        "page_count": doc.page_count,
        "total_words": total_words,
        "render_dpi": args.dpi,
        "contact_sheet": str(contact_path),
        "pages": pages,
        "warnings": warnings,
        "note": "Automated structural audit only. Visually inspect every page render; this report cannot certify semantic or visual correctness.",
    }
    json_path = args.out_dir / "qa_report.json"
    json_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    md = [
        f"# PDF QA report: {args.pdf.name}",
        "",
        f"- Pages: {doc.page_count}",
        f"- Total extracted words: {total_words}",
        f"- File size: {args.pdf.stat().st_size:,} bytes",
        f"- Render DPI: {args.dpi}",
        f"- Contact sheet: `{contact_path}`",
        f"- Warnings: {len(warnings)}",
        "",
        "## Page inventory",
        "",
        "| Page | Words | Text blocks | Images | Minimum font (pt) |",
        "|---:|---:|---:|---:|---:|",
    ]
    for p in pages:
        md.append(f"| {p['page']} | {p['word_count']} | {p['text_block_count']} | {p['image_count']} | {p['min_font_size_pt'] if p['min_font_size_pt'] is not None else '—'} |")
    md += ["", "## Warnings", ""]
    md += [f"- **{w['severity'].upper()} — page {w['page']} — {w['kind']}:** {w['detail']}" for w in warnings] or ["- No automated warnings."]
    md += ["", "> This report does not replace visual inspection of every page image or a semantic review of the document."]
    md_path = args.out_dir / "qa_report.md"
    md_path.write_text("\n".join(md) + "\n", encoding="utf-8")

    doc.close()
    print(f"Rendered {len(pages)} pages to: {render_dir}")
    print(f"Contact sheet: {contact_path}")
    print(f"Reports: {md_path} | {json_path}")
    print(f"Automated warnings: {len(warnings)}")
    for w in warnings:
        print(f"- {w['severity'].upper()} page {w['page']}: {w['kind']} — {w['detail']}")
    if args.strict and warnings:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
