#!/usr/bin/env python3
"""Edit cells in an .xlsx: value/formula, bold, number format, column width, freeze."""
import argparse

import openpyxl
from openpyxl.styles import Font
from openpyxl.utils import column_index_from_string


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("-o", "--output")
    ap.add_argument("--sheet")
    ap.add_argument("--cell")
    ap.add_argument("--value")
    ap.add_argument("--bold", action="store_true")
    ap.add_argument("--number-format")
    ap.add_argument("--width", nargs=2, metavar=("COL", "WIDTH"))
    ap.add_argument("--freeze")
    args = ap.parse_args()

    wb = openpyxl.load_workbook(args.path)
    ws = wb[args.sheet] if args.sheet else wb.worksheets[0]

    if args.cell and args.value is not None:
        ws[args.cell] = args.value
        if args.number_format:
            ws[args.cell].number_format = args.number_format
        if args.bold:
            ws[args.cell].font = Font(bold=True)
    if args.width:
        col, width = args.width
        ws.column_dimensions[col].width = float(width)
    if args.freeze:
        ws.freeze_panes = args.freeze

    out = args.output or args.path.replace(".xlsx", ".edited.xlsx")
    wb.save(out)
    print("wrote", out)


if __name__ == "__main__":
    main()
