#!/usr/bin/env python3
"""Fill final PDF pages/evidence in the educational-PDF coverage matrix."""
from __future__ import annotations
import argparse, json, re
from pathlib import Path
import fitz


def norm(s: str) -> str:
    s=s.lower().replace('’',"'").replace('–','-').replace('—','-').replace('`','')
    return re.sub(r'\s+',' ',re.sub(r'[^a-z0-9]+',' ',s)).strip()


def pages_for(doc, anchor: str) -> list[int]:
    needle=norm(anchor)
    if not needle:
        return []
    found=[]
    for i,p in enumerate(doc):
        if needle in norm(p.get_text('text')):
            found.append(i+1)
    return found


def main() -> int:
    ap=argparse.ArgumentParser()
    ap.add_argument('pdf',type=Path)
    ap.add_argument('matrix',type=Path)
    ap.add_argument('--report',type=Path)
    args=ap.parse_args()
    payload=json.loads(args.matrix.read_text(encoding='utf-8'))
    doc=fitz.open(args.pdf)
    issues=[]
    for topic in payload['topics']:
        anchor=topic.get('page_anchor','')
        matches=pages_for(doc,anchor)
        if topic['id'].startswith('M') or topic['id']=='STD':
            # A section row points to its first substantive page; its evidence
            # names the section and its core demonstrators. The detailed range
            # is recoverable from adjacent module bookmarks.
            topic['pdf_pages']=matches[:1]
        elif topic['id']=='X06':
            topic['pdf_pages']=matches[:1]
        else:
            topic['pdf_pages']=matches
        if not topic['pdf_pages'] and topic['status']=='covered':
            issues.append(f"{topic['id']}: anchor not found: {anchor!r}")
        elif not topic['pdf_pages']:
            issues.append(f"{topic['id']}: partial item has no page anchor match: {anchor!r}")
    args.matrix.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    if args.report:
        lines=[f"# Coverage report — {payload['subject']}",'',f"Scope source: {payload['scope_source']}",'', '| ID | Required item | Status | PDF page(s) | Evidence |','|---|---|---|---:|---|']
        for t in payload['topics']:
            pages=', '.join(map(str,t.get('pdf_pages',[]))) or '—'
            ev=t.get('evidence','').replace('|','\\|')
            lines.append(f"| {t['id']} | {t['title']} | {t['status']} | {pages} | {ev} |")
        lines += ['', '## Outstanding limitation','', 'Rust source snippets and the Cargo example were not compiled or executed because the container lacked `rustc`, `cargo`, `rustfmt` and Clippy. Python-only reference checks were executed.']
        args.report.write_text('\n'.join(lines)+'\n',encoding='utf-8')
    doc.close()
    for x in issues: print('ISSUE:',x)
    print(f"Updated {len(payload['topics'])} coverage rows; unresolved anchors={len(issues)}")
    return 1 if issues else 0

if __name__=='__main__':
    raise SystemExit(main())
