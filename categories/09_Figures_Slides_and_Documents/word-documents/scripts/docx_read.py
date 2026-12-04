#!/usr/bin/env python3
"""Read a .docx into Markdown or JSON (paragraphs, tables, metadata, comments, revisions)."""
import argparse, json, sys

from docx import Document
from docx.oxml.ns import qn
from docx.table import Table
from docx.text.paragraph import Paragraph


def iter_blocks(doc):
    body = doc.element.body
    for child in body.iterchildren():
        if child.tag == qn("w:p"):
            yield Paragraph(child, doc)
        elif child.tag == qn("w:tbl"):
            yield Table(child, doc)


def table_rows(tbl):
    rows = []
    for row in tbl.rows:
        cells = []
        seen = set()
        for c in row.cells:
            if id(c._tc) in seen:
                continue
            seen.add(id(c._tc))
            cells.append(c.text.strip())
        rows.append(cells)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--format", choices=["md", "json"], default="md")
    ap.add_argument("-o", "--output")
    args = ap.parse_args()

    doc = Document(args.path)
    paras, tables = [], []
    for block in iter_blocks(doc):
        if isinstance(block, Paragraph):
            text = block.text.strip()
            style = block.style.name if block.style is not None else ""
            if not text:
                continue
            paras.append({"style": style, "text": text})
        else:
            rows = table_rows(block)
            if rows:
                tables.append(rows)

    ins = len(doc.element.body.findall(".//" + qn("w:ins")))
    dele = len(doc.element.body.findall(".//" + qn("w:del")))
    comments = 0
    try:
        comments = len(doc.comments)
    except Exception:
        pass

    data = {
        "file": args.path,
        "paragraphs": paras,
        "tables": tables,
        "revisions": {"insertions": ins, "deletions": dele},
        "comments": comments,
        "headings": [p["text"] for p in paras if p["style"].startswith("Heading")],
    }

    if args.format == "json":
        out = json.dumps(data, ensure_ascii=False, indent=1)
    else:
        lines = []
        for p in paras:
            if p["style"].startswith("Heading 1"):
                lines.append("# " + p["text"])
            elif p["style"].startswith("Heading 2"):
                lines.append("## " + p["text"])
            elif p["style"].startswith("Heading 3"):
                lines.append("### " + p["text"])
            elif p["style"].startswith("List"):
                lines.append("- " + p["text"])
            elif p["style"] == "Quote":
                lines.append("> " + p["text"])
            else:
                lines.append(p["text"])
            lines.append("")
        for t in tables:
            if not t:
                continue
            lines.append("| " + " | ".join(t[0]) + " |")
            lines.append("|" + "---|" * len(t[0]))
            for row in t[1:]:
                lines.append("| " + " | ".join(row) + " |")
            lines.append("")
        out = "\n".join(lines)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(out)
        print("wrote", args.output, file=sys.stderr)
    else:
        print(out)


if __name__ == "__main__":
    main()
