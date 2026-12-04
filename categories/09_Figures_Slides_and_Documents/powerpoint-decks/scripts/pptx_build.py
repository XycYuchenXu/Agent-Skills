#!/usr/bin/env python3
"""Build a .pptx from a JSON spec.

{"slides":[{"layout":"title|bullets|image|table|section","title":str,"subtitle":str,
            "bullets":[str],"image":path,"table":{"header":[str],"rows":[[str]]},"notes":str}]}
"""
import argparse, json

from pptx import Presentation
from pptx.util import Inches, Pt

LAYOUTS = {"title": 0, "bullets": 1, "section": 2, "image": 5, "table": 5}


def add_notes(slide, text):
    if text:
        slide.notes_slide.notes_text_frame.text = text


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("-o", "--output", required=True)
    ap.add_argument("--ratio", default="16:9")
    args = ap.parse_args()

    spec = json.load(open(args.spec, encoding="utf-8"))
    prs = Presentation()
    if args.ratio == "16:9":
        prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)

    for s in spec.get("slides", []):
        kind = s.get("layout", "bullets")
        slide = prs.slides.add_slide(prs.slide_layouts[LAYOUTS.get(kind, 1)])
        if slide.shapes.title is not None and s.get("title"):
            slide.shapes.title.text = s["title"]
            for p in slide.shapes.title.text_frame.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(32)

        if kind == "title":
            if len(slide.placeholders) > 1 and s.get("subtitle"):
                slide.placeholders[1].text = s["subtitle"]
        elif kind == "bullets":
            body = None
            for ph in slide.placeholders:
                if ph.placeholder_format.idx == 1:
                    body = ph
            if body is not None:
                tf = body.text_frame
                tf.clear()
                for i, b in enumerate(s.get("bullets", [])):
                    p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
                    p.text = b
                    for r in p.runs:
                        r.font.size = Pt(22)
        elif kind == "image" and s.get("image"):
            slide.shapes.add_picture(s["image"], Inches(0.8), Inches(1.6), width=Inches(7.5))
            if s.get("bullets"):
                box = slide.shapes.add_textbox(Inches(8.6), Inches(1.6), Inches(4.0), Inches(5.0))
                tf = box.text_frame
                tf.word_wrap = True
                for i, b in enumerate(s["bullets"]):
                    p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
                    p.text = "• " + b
                    for r in p.runs:
                        r.font.size = Pt(18)
        elif kind == "table" and s.get("table"):
            header = s["table"]["header"]
            rows = s["table"].get("rows", [])
            shape = slide.shapes.add_table(len(rows) + 1, len(header), Inches(0.8), Inches(1.6),
                                           Inches(11.5), Inches(0.4) * (len(rows) + 1))
            tbl = shape.table
            for i, h in enumerate(header):
                tbl.cell(0, i).text = str(h)
            for r, row in enumerate(rows, start=1):
                for c, v in enumerate(row):
                    tbl.cell(r, c).text = str(v)

        add_notes(slide, s.get("notes", ""))

    prs.save(args.output)
    print("wrote", args.output)


if __name__ == "__main__":
    main()
