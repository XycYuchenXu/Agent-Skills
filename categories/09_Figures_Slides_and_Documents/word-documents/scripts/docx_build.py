#!/usr/bin/env python3
"""Build a .docx from a JSON spec.

spec = {"title": str, "blocks": [
  {"type":"h1|h2|h3","text":str}, {"type":"p","text":str},
  {"type":"bullets","items":[str]}, {"type":"table","header":[str],"rows":[[str]]},
  {"type":"image","path":str,"width_in":float,"alt":str},
  {"type":"pagebreak"}, {"type":"quote","text":str}]}
"""
import argparse, json, sys

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Inches, Pt


def set_cjk(run, font="宋体"):
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = rpr.makeelement(qn("w:rFonts"), {})
        rpr.append(rfonts)
    rfonts.set(qn("w:eastAsia"), font)


def add_paragraph(doc, text, style=None, size=None):
    p = doc.add_paragraph(text, style=style)
    for run in p.runs:
        set_cjk(run)
        if size:
            run.font.size = Pt(size)
    return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("-o", "--output", required=True)
    args = ap.parse_args()

    spec = json.load(open(args.spec, encoding="utf-8"))
    doc = Document()
    if spec.get("title"):
        doc.add_paragraph(spec["title"], style="Title")

    for b in spec.get("blocks", []):
        t = b.get("type")
        if t in ("h1", "h2", "h3"):
            doc.add_heading(b["text"], level=int(t[1]))
        elif t == "p":
            for chunk in str(b["text"]).split("\n"):
                add_paragraph(doc, chunk)
        elif t == "quote":
            add_paragraph(doc, b["text"], style="Quote")
        elif t == "bullets":
            for item in b["items"]:
                add_paragraph(doc, item, style="List Bullet")
        elif t == "table":
            header = b["header"]
            rows = b.get("rows", [])
            tbl = doc.add_table(rows=1, cols=len(header))
            tbl.style = "Table Grid"
            for i, h in enumerate(header):
                cell = tbl.rows[0].cells[i]
                cell.text = str(h)
                for r in cell.paragraphs[0].runs:
                    r.bold = True
            trPr = tbl.rows[0]._tr.get_or_add_trPr()
            trPr.append(trPr.makeelement(qn("w:tblHeader"), {}))
            for row in rows:
                cells = tbl.add_row().cells
                for i, v in enumerate(row):
                    cells[i].text = str(v)
        elif t == "image":
            from docx.shared import Inches as In
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run()
            run.add_picture(b["path"], width=In(float(b.get("width_in", 5))))
            if b.get("alt"):
                for inline in run._element.findall(".//" + qn("wp:docPr")):
                    inline.set("descr", b["alt"])
        elif t == "pagebreak":
            doc.add_page_break()
        else:
            print("skip unknown block", t, file=sys.stderr)

    doc.save(args.output)
    print("wrote", args.output, file=sys.stderr)


if __name__ == "__main__":
    main()
