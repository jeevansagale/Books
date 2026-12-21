# MIS Pilot deliverables

- `MIS_Study_Guide.pdf` — exam-ready four-unit guide.
- `MIS_Study_Guide.md` — editable Markdown source.
- `MIS_Study_Guide.html` — generated HTML source.
- `examples/retail_orders.csv` — 12-row synthetic retail dataset.
- `examples/analyze_retail.py` — pandas summary and monthly revenue chart.
- `examples/database_demo.py` — SQLite database setup and query exercise.
- `examples/mis_demo.sqlite` — generated SQLite teaching database.
- `diagrams/` — editable Graphviz `.dot` sources and static SVG diagrams.
- `build/build_pdf.py`, `style.css`, `requirements-build.txt` — reproducible PDF build inputs.

## Build path

Path A was used: Pandoc converts Markdown to HTML; Graphviz and Matplotlib generate static SVG/PNG diagrams; Chromium renders A4 PDF; PyMuPDF adds bookmarks and metadata.

## Re-run examples

From the `MIS_Pilot` directory:

```bash
python examples/database_demo.py
python examples/analyze_retail.py
```

The data are fictional teaching data. The SQLite script rebuilds `examples/mis_demo.sqlite`; the analysis script regenerates `examples/monthly_revenue.png`.

## Rebuild the PDF

Prerequisites: Python 3.13, Pandoc 3.1.11.1, Chromium 144, Graphviz if editing `.dot` sources, and the packages listed in `requirements-build.txt`.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-build.txt
python build/build_pdf.py
```

The build script uses a local HTTP origin so Chromium can load CSS and local figures. It writes HTML/PDF beside the Markdown source and adds PDF bookmarks plus metadata.

## Tool exercise note

Odoo 19 workflow instructions are based on official Odoo 19 documentation; no live tenant was used or configured. Salesforce Trailhead is provided as an alternative CRM introduction. Availability, features and menu labels depend on the edition, account and deployment.
