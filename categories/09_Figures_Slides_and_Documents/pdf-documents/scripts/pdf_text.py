#!/usr/bin/env python3
"""Extract PDF text to Markdown with page anchors."""
import argparse, sys

from pypdf import PdfReader


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("-o", "--output")
    ap.add_argument("--pages", default="all")
    args = ap.parse_args()

    reader = PdfReader(args.path)
    if reader.is_encrypted:
        reader.decrypt("")
    total = len(reader.pages)
    if args.pages == "all":
        idx = range(total)
    else:
        idx = []
        for part in args.pages.split(","):
            if "-" in part:
                a, b = part.split("-")
                idx.extend(range(int(a) - 1, int(b)))
            else:
                idx.append(int(part) - 1)

    out = []
    empty = 0
    for i in idx:
        if i < 0 or i >= total:
            continue
        text = reader.pages[i].extract_text() or ""
        if not text.strip():
            empty += 1
        out.append("## p.%d\n\n%s\n" % (i + 1, text.strip()))

    body = "\n".join(out)
    if args.output:
        open(args.output, "w", encoding="utf-8").write(body)
        print("wrote", args.output, "pages:", len(out), "empty:", empty, file=sys.stderr)
    else:
        print(body)
    if empty and empty == len(out):
        print("warning: all requested pages have no extractable text (scanned PDF?) -> OCR", file=sys.stderr)


if __name__ == "__main__":
    main()
