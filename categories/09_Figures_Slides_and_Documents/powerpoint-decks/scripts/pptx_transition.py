#!/usr/bin/env python3
"""Add a slide transition (fade/push/wipe) by editing slide XML."""
import argparse

from pptx import Presentation
from pptx.oxml.ns import qn
from lxml import etree

P = "http://schemas.openxmlformats.org/presentationml/2006/main"
EFFECTS = {"fade": "fade", "push": "push", "wipe": "wipe", "dissolve": "dissolve"}


def add_transition(slide, effect):
    sld = slide.element
    old = sld.find(qn("p:transition"))
    if old is not None:
        sld.remove(old)
    t = etree.SubElement(sld, qn("p:transition"))
    t.set("spd", "med")
    child = etree.SubElement(t, "{%s}%s" % (P, EFFECTS[effect]))
    if effect == "push":
        child.set("dir", "l")
    if effect == "wipe":
        child.set("dir", "l")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--effect", default="fade", choices=sorted(EFFECTS))
    ap.add_argument("--slides", default="all")
    ap.add_argument("-o", "--output")
    args = ap.parse_args()

    prs = Presentation(args.path)
    picked = range(len(prs.slides)) if args.slides == "all" else [int(x) - 1 for x in args.slides.split(",")]
    n = 0
    for i in picked:
        if 0 <= i < len(prs.slides):
            add_transition(prs.slides[i], args.effect)
            n += 1
    out = args.output or args.path.replace(".pptx", ".transition.pptx")
    prs.save(out)
    print("added %s to %d slides -> %s" % (args.effect, n, out))


if __name__ == "__main__":
    main()
