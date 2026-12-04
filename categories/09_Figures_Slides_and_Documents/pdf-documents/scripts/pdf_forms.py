#!/usr/bin/env python3
"""List, fill, or flatten AcroForm fields in a PDF."""
import argparse, json

from pypdf import PdfReader, PdfWriter


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)

    ls = sub.add_parser("list")
    ls.add_argument("input")

    fl = sub.add_parser("fill")
    fl.add_argument("input")
    fl.add_argument("--data", required=True, help="JSON file {field: value}")
    fl.add_argument("--flatten", action="store_true")
    fl.add_argument("-o", "--output", required=True)

    args = ap.parse_args()

    if args.cmd == "list":
        reader = PdfReader(args.input)
        fields = reader.get_fields() or {}
        out = {}
        for name, f in fields.items():
            out[name] = {"type": str(f.get("/FT")), "value": str(f.get("/V")) if f.get("/V") is not None else None}
        print(json.dumps(out, ensure_ascii=False, indent=1))
        return

    data = json.load(open(args.data, encoding="utf-8"))
    reader = PdfReader(args.input)
    writer = PdfWriter()
    writer.append(reader)
    for page in writer.pages:
        writer.update_page_form_field_values(page, data, auto_regenerate=False, flatten=args.flatten)
    writer.write(args.output)
    print("filled %d fields -> %s" % (len(data), args.output))


if __name__ == "__main__":
    main()
