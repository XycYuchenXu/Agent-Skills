#!/usr/bin/env python3
"""Build an .xlsx from a JSON spec.

{"sheets":[{"name":"Data","header":["a","b"],"rows":[[1,2]],"widths":[12,10],
            "freeze":"A2","number_formats":{"B":"0.00"},"formulas":[{"cell":"C2","formula":"=A2+B2"}]}]}
"""
import argparse, json

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("-o", "--output", required=True)
    args = ap.parse_args()

    spec = json.load(open(args.spec, encoding="utf-8"))
    wb = openpyxl.Workbook()
    wb.remove(wb.active)

    header_fill = PatternFill("solid", fgColor="DDDDDD")
    for sheet in spec["sheets"]:
        ws = wb.create_sheet(sheet.get("name", "Sheet"))
        header = sheet.get("header", [])
        if header:
            ws.append(header)
            for cell in ws[1]:
                cell.font = Font(bold=True)
                cell.fill = header_fill
                cell.alignment = Alignment(horizontal="center")
        for row in sheet.get("rows", []):
            ws.append(row)
        for i, w in enumerate(sheet.get("widths", []), start=1):
            ws.column_dimensions[get_column_letter(i)].width = w
        if sheet.get("freeze"):
            ws.freeze_panes = sheet["freeze"]
        for col, fmt in sheet.get("number_formats", {}).items():
            for cell in ws[col][1:]:
                cell.number_format = fmt
        for f in sheet.get("formulas", []):
            ws[f["cell"]] = f["formula"]

    wb.save(args.output)
    print("wrote", args.output)


if __name__ == "__main__":
    main()
