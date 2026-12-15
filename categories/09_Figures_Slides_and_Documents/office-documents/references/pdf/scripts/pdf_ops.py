#!/usr/bin/env python3
"""PDF page operations: merge, split, extract, rotate, encrypt, decrypt, metadata."""
import argparse, json, sys

from pypdf import PdfReader, PdfWriter


def parse_pages(spec, total):
    out = []
    for part in str(spec).split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-")
            out.extend(range(int(a) - 1, min(int(b), total)))
        else:
            out.append(int(part) - 1)
    return [i for i in out if 0 <= i < total]


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)

    m = sub.add_parser("merge")
    m.add_argument("inputs", nargs="+")
    m.add_argument("-o", "--output", required=True)

    s = sub.add_parser("split")
    s.add_argument("input")
    s.add_argument("--pages", required=True)
    s.add_argument("-o", "--output", required=True)

    r = sub.add_parser("rotate")
    r.add_argument("input")
    r.add_argument("--degrees", type=int, default=90)
    r.add_argument("-o", "--output", required=True)

    e = sub.add_parser("encrypt")
    e.add_argument("input")
    e.add_argument("--password", required=True)
    e.add_argument("-o", "--output", required=True)

    d = sub.add_parser("decrypt")
    d.add_argument("input")
    d.add_argument("--password", required=True)
    d.add_argument("-o", "--output", required=True)

    md = sub.add_parser("metadata")
    md.add_argument("input")
    md.add_argument("--set", action="append", default=[], metavar="KEY=VALUE")
    md.add_argument("-o", "--output")

    args = ap.parse_args()

    if args.cmd == "merge":
        w = PdfWriter()
        for path in args.inputs:
            for page in PdfReader(path).pages:
                w.add_page(page)
        w.write(args.output)
    elif args.cmd == "split":
        reader = PdfReader(args.input)
        w = PdfWriter()
        for i in parse_pages(args.pages, len(reader.pages)):
            w.add_page(reader.pages[i])
        w.write(args.output)
    elif args.cmd == "rotate":
        reader = PdfReader(args.input)
        w = PdfWriter()
        for page in reader.pages:
            page.rotate(args.degrees)
            w.add_page(page)
        w.write(args.output)
    elif args.cmd == "encrypt":
        reader = PdfReader(args.input)
        w = PdfWriter()
        for page in reader.pages:
            w.add_page(page)
        w.encrypt(args.password)
        w.write(args.output)
    elif args.cmd == "decrypt":
        reader = PdfReader(args.input)
        reader.decrypt(args.password)
        w = PdfWriter()
        for page in reader.pages:
            w.add_page(page)
        w.write(args.output)
    elif args.cmd == "metadata":
        reader = PdfReader(args.input)
        w = PdfWriter()
        for page in reader.pages:
            w.add_page(page)
        meta = dict(reader.metadata or {})
        for kv in args.set:
            k, _, v = kv.partition("=")
            meta[k if k.startswith("/") else "/" + k] = v
        w.add_metadata({k: str(v) for k, v in meta.items()})
        out = args.output or args.input.replace(".pdf", ".meta.pdf")
        w.write(out)
        print("wrote", out)
        return
    print("wrote", args.output)


if __name__ == "__main__":
    main()
