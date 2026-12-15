#!/usr/bin/env python3
"""Read a PDF: metadata, page count, per-page text length, form fields."""
import argparse, json

from pypdf import PdfReader


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--pages", type=int, default=5)
    args = ap.parse_args()

    reader = PdfReader(args.path)
    if reader.is_encrypted:
        try:
            reader.decrypt("")
        except Exception:
            pass
    try:
        pages_total = len(reader.pages)
    except Exception:
        pages_total = None
    info = {"file": args.path, "pages": pages_total, "encrypted": bool(reader.is_encrypted)}
    if pages_total is None:
        print(json.dumps(info, ensure_ascii=False, indent=1))
        return
    meta = reader.metadata or {}
    info["metadata"] = {k: str(v) for k, v in meta.items()}
    pages = []
    for i, page in enumerate(reader.pages[:args.pages], start=1):
        text = page.extract_text() or ""
        pages.append({"page": i, "chars": len(text), "box": [float(x) for x in page.mediabox]})
    info["page_preview"] = pages
    try:
        info["form_fields"] = list((reader.get_fields() or {}).keys())
    except Exception:
        info["form_fields"] = []
    print(json.dumps(info, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
