#!/usr/bin/env python3
"""Read a .pptx: slides, layouts, shape text, tables, notes."""
import argparse, json

from pptx import Presentation


def shape_text(shape):
    if shape.has_text_frame:
        return " ".join(p.text for p in shape.text_frame.paragraphs).strip()
    if getattr(shape, "has_table", False) and shape.has_table:
        return " | ".join(c.text for c in shape.table.rows[0].cells)
    return ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--notes", action="store_true")
    args = ap.parse_args()

    prs = Presentation(args.path)
    out = {"file": args.path, "size": [prs.slide_width, prs.slide_height], "slides": []}
    for i, slide in enumerate(prs.slides, start=1):
        shapes = []
        for sh in slide.shapes:
            entry = {"name": sh.name, "type": str(sh.shape_type), "text": shape_text(sh)}
            if getattr(sh, "has_table", False) and sh.has_table:
                entry["table"] = [[c.text for c in row.cells] for row in sh.table.rows]
            shapes.append(entry)
        item = {
            "index": i,
            "layout": slide.slide_layout.name,
            "title": slide.shapes.title.text if slide.shapes.title is not None else "",
            "shapes": shapes,
            "has_transition": slide.element.find(
                "{http://schemas.openxmlformats.org/presentationml/2006/main}transition") is not None,
        }
        if args.notes and slide.has_notes_slide:
            item["notes"] = slide.notes_slide.notes_text_frame.text
        out["slides"].append(item)
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
