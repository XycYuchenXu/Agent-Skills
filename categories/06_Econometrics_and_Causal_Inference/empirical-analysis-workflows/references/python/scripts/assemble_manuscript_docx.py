#!/usr/bin/env python3
"""Assemble a submission .docx from a Markdown body plus the exhibit files it cites.

Why this exists: a paper's numbers live in result files, and its exhibits live in
output/tables and output/figures. This script puts the body and every exhibit into one
Word file without retyping anything, so the docx can be regenerated whenever a result
changes.

Body markup (a deliberately small subset of Markdown):
  # ... ####        heading levels
  blank line        paragraph break
  - item / * item   bullet list
  {{ include: path/to/figure.png | width=6.0 }}   insert a picture (inches, optional)
  {{ table: path/to/table.csv | caption=... }}    insert a CSV as a Word table

Usage:
  python3 assemble_manuscript_docx.py --body 09_submission/main.md --out 09_submission/main.docx
  ... --tables output/tables --figures output/figures     # prefixes for bare file names

Requires: python-docx (pip install python-docx). Everything else is stdlib.
"""
from __future__ import annotations

import argparse
import csv
import os
import re
import sys

INCLUDE_RE = re.compile(r"\{\{ *include: *([^}|]+?)(?:\s*\|\s*width=([0-9.]+))? *\}\}")
TABLE_RE = re.compile(r"\{\{ *table: *([^}|]+?)(?:\s*\|\s*caption=([^}]+?))? *\}\}")


def resolve(path, bases):
    if os.path.isabs(path) or os.path.exists(path):
        return path
    for base in bases:
        cand = os.path.join(base, path)
        if os.path.exists(cand):
            return cand
    return path


def add_table(doc, csv_path, caption):
    with open(csv_path, newline="", encoding="utf-8") as fh:
        rows = list(csv.reader(fh))
    if not rows:
        return
    table = doc.add_table(rows=len(rows), cols=len(rows[0]))
    table.style = "Table Grid"
    for i, row in enumerate(rows):
        for j, cell in enumerate(row):
            table.cell(i, j).text = cell.strip()
    if caption:
        doc.add_paragraph(caption).italic = True


def add_picture(doc, img_path, width_in):
    kwargs = {"width": __import__("docx").shared.Inches(float(width_in))} if width_in else {}
    doc.add_picture(img_path, **kwargs)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--body", required=True, help="Markdown body file")
    ap.add_argument("--out", required=True, help="output .docx path")
    ap.add_argument("--tables", default="", help="directory searched for bare table file names")
    ap.add_argument("--figures", default="", help="directory searched for bare figure file names")
    args = ap.parse_args()

    try:
        import docx  # noqa: F401
    except Exception:
        print("python-docx is required: pip install python-docx", file=sys.stderr)
        return 2

    import docx
    from docx.shared import Inches

    bases = [os.path.dirname(os.path.abspath(args.body)) or ".",
             os.getcwd(), args.tables, args.figures]

    doc = docx.Document()
    text = open(args.body, encoding="utf-8").read()

    for raw_block in text.split("\n\n"):
        block = raw_block.strip()
        if not block:
            continue

        if block.startswith("#"):
            level = len(block) - len(block.lstrip("#"))
            doc.add_heading(block[level:].strip(), level=min(max(level, 1), 4))
            continue

        m = INCLUDE_RE.fullmatch(block)
        if m:
            img = resolve(m.group(1).strip(), bases)
            if not os.path.exists(img):
                print("missing figure: %s (skipped)" % img, file=sys.stderr)
                continue
            doc.add_picture(img, width=Inches(float(m.group(2))) if m.group(2) else None)
            continue

        m = TABLE_RE.fullmatch(block)
        if m:
            tab = resolve(m.group(1).strip(), bases)
            if not os.path.exists(tab):
                print("missing table: %s (skipped)" % tab, file=sys.stderr)
                continue
            add_table(doc, tab, (m.group(2) or "").strip())
            continue

        lines = [l.rstrip() for l in block.splitlines()]
        if all(l.lstrip().startswith(("-", "*")) for l in lines if l.strip()):
            for l in lines:
                if l.strip():
                    doc.add_paragraph(l.lstrip()[1:].strip(), style="List Bullet")
            continue

        for l in lines:
            if l.strip():
                doc.add_paragraph(l.strip())

    os.makedirs(os.path.dirname(os.path.abspath(args.out)) or ".", exist_ok=True)
    doc.save(args.out)
    print("wrote %s" % args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
