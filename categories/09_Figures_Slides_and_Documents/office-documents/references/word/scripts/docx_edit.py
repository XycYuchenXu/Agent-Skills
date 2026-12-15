#!/usr/bin/env python3
"""Edit an existing .docx: replace text, append a paragraph, set a table cell, add a comment."""
import argparse, sys

from docx import Document
from docx.oxml.ns import qn


def replace_in_paragraph(p, old, new):
    if old not in p.text:
        return 0
    if len(p.runs) == 1:
        p.runs[0].text = p.runs[0].text.replace(old, new)
        return 1
    hit = 0
    for run in p.runs:
        if old in run.text:
            run.text = run.text.replace(old, new)
            hit += 1
    if hit == 0:
        for run in p.runs:
            run.text = ""
        p.runs[0].text = p.text.replace(old, new)
        hit = 1
    return hit


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("-o", "--output")
    ap.add_argument("--replace", nargs=2, metavar=("OLD", "NEW"))
    ap.add_argument("--append", metavar="TEXT")
    ap.add_argument("--set-cell", nargs=3, metavar=("ROW", "COL", "VALUE"))
    ap.add_argument("--comment", nargs=2, metavar=("TEXT", "AUTHOR"))
    args = ap.parse_args()

    doc = Document(args.path)
    n = 0

    if args.replace:
        old, new = args.replace
        for p in doc.paragraphs:
            n += replace_in_paragraph(p, old, new)
        for tbl in doc.tables:
            for row in tbl.rows:
                for cell in row.cells:
                    for p in cell.paragraphs:
                        n += replace_in_paragraph(p, old, new)

    if args.append:
        p = doc.add_paragraph(args.append)
        if args.comment:
            doc.add_comment([p.runs[0]] if p.runs else p.add_run(" "), args.comment[0], args.comment[1])

    if args.set_cell:
        r, c, v = int(args.set_cell[0]), int(args.set_cell[1]), args.set_cell[2]
        doc.tables[0].cell(r, c).text = v

    out = args.output or args.path.replace(".docx", ".edited.docx")
    doc.save(out)
    print("replaced %d spans; wrote %s" % (n, out))


if __name__ == "__main__":
    main()
