#!/usr/bin/env python3
"""Replace text across shapes and speaker notes in a .pptx."""
import argparse, sys

from pptx import Presentation


def replace_in_frame(tf, old, new):
    hit = 0
    for p in tf.paragraphs:
        if old in p.text:
            if len(p.runs) == 1:
                p.runs[0].text = p.runs[0].text.replace(old, new)
            else:
                for r in p.runs:
                    if old in r.text:
                        r.text = r.text.replace(old, new)
            hit += 1
    return hit


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--replace", nargs=2, metavar=("OLD", "NEW"), required=True)
    ap.add_argument("-o", "--output")
    args = ap.parse_args()

    old, new = args.replace
    prs = Presentation(args.path)
    n = 0
    for slide in prs.slides:
        for sh in slide.shapes:
            if sh.has_text_frame:
                n += replace_in_frame(sh.text_frame, old, new)
            if getattr(sh, "has_table", False) and sh.has_table:
                for row in sh.table.rows:
                    for cell in row.cells:
                        n += replace_in_frame(cell.text_frame, old, new)
        if slide.has_notes_slide:
            n += replace_in_frame(slide.notes_slide.notes_text_frame, old, new)

    out = args.output or args.path.replace(".pptx", ".edited.pptx")
    prs.save(out)
    print("replaced %d paragraphs; wrote %s" % (n, out), file=sys.stderr)


if __name__ == "__main__":
    main()
