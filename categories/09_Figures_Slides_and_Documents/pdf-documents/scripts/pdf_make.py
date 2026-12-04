#!/usr/bin/env python3
"""Generate a simple PDF from text. Uses reportlab when available; otherwise a
minimal ASCII-only writer (CJK will be replaced and a warning printed)."""
import argparse, sys


def wrap(text, width=88):
    lines = []
    for para in text.split("\n"):
        if not para.strip():
            lines.append("")
            continue
        cur = ""
        for word in para.split(" "):
            if len(cur) + len(word) + 1 > width:
                lines.append(cur)
                cur = word
            else:
                cur = (cur + " " + word).strip()
        lines.append(cur)
    return lines


def minimal_pdf(lines, out_path):
    page_h, page_w = 842, 595
    margin, leading = 56, 16
    per_page = int((page_h - 2 * margin) / leading)
    pages = [lines[i:i + per_page] for i in range(0, len(lines), per_page)] or [[]]

    objects = []
    objects.append("<< /Type /Catalog /Pages 2 0 R >>")
    page_ids = []
    content_ids = []
    n = len(pages)
    first_page_obj = 3
    for i in range(n):
        page_ids.append(first_page_obj + i * 2)
        content_ids.append(first_page_obj + i * 2 + 1)
    kids = " ".join("%d 0 R" % pid for pid in page_ids)
    objects.append("<< /Type /Pages /Kids [%s] /Count %d >>" % (kids, n))

    def esc(s):
        return s.replace("\\", r"\\").replace("(", r"\(").replace(")", r"\)")

    for i, page_lines in enumerate(pages):
        ops = ["BT", "/F1 12 Tf"]
        y = page_h - margin
        for line in page_lines:
            ops.append("1 0 0 1 %d %d Tm" % (margin, y))
            ops.append("(%s) Tj" % esc(line))
            y -= leading
        ops.append("ET")
        stream = "\n".join(ops)
        objects.append(
            "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 %d %d] /Resources << /Font << /F1 %d 0 R >> >> /Contents %d 0 R >>"
            % (page_w, page_h, first_page_obj + 2 * n, content_ids[i]))
        objects.append("<< /Length %d >>\nstream\n%s\nendstream" % (len(stream), stream))

    font_id = first_page_obj + 2 * n
    objects.append("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>")

    out = "%PDF-1.4\n"
    offsets = []
    for i, body in enumerate(objects, start=1):
        offsets.append(len(out))
        out += "%d 0 obj\n%s\nendobj\n" % (i, body)
    xref_pos = len(out)
    out += "xref\n0 %d\n0000000000 65535 f \n" % (len(objects) + 1)
    for off in offsets:
        out += "%010d 00000 n \n" % off
    out += "trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (len(objects) + 1, xref_pos)
    open(out_path, "wb").write(out.encode("latin-1", "replace"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("text")
    ap.add_argument("-o", "--output", required=True)
    ap.add_argument("--title")
    args = ap.parse_args()

    text = open(args.text, encoding="utf-8").read() if args.text.endswith((".md", ".txt")) else args.text
    if args.title:
        text = args.title + "\n\n" + text

    try:
        import reportlab  # noqa: F401
        from reportlab.lib.pagesizes import A4
        from reportlab.pdfgen import canvas
        c = canvas.Canvas(args.output, pagesize=A4)
        _, h = A4
        y = h - 60
        c.setFont("Helvetica", 12)
        for line in wrap(text):
            if y < 60:
                c.showPage()
                c.setFont("Helvetica", 12)
                y = h - 60
            c.drawString(60, y, line)
            y -= 16
        c.save()
        print("wrote", args.output, "(reportlab)")
        return
    except Exception:
        pass

    if any(ord(ch) > 127 for ch in text):
        print("warning: reportlab missing and text has non-ASCII; CJK will be replaced by '?'", file=sys.stderr)
    minimal_pdf(wrap(text), args.output)
    print("wrote", args.output, "(minimal writer, ASCII only)")


if __name__ == "__main__":
    main()
