#!/usr/bin/env python3
"""Read an .xlsx: sheets, dimensions, values/formulas, tables, merges."""
import argparse, json

import openpyxl


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--max-rows", type=int, default=30)
    ap.add_argument("--formulas", action="store_true", help="show formulas instead of cached values")
    ap.add_argument("-o", "--output")
    args = ap.parse_args()

    wb = openpyxl.load_workbook(args.path, data_only=not args.formulas)
    out = {"file": args.path, "sheets": []}
    for ws in wb.worksheets:
        rows = []
        for r in ws.iter_rows(min_row=1, max_row=min(ws.max_row, args.max_rows), values_only=True):
            rows.append(["" if v is None else v for v in r])
        out["sheets"].append({
            "name": ws.title,
            "dimensions": ws.dimensions,
            "rows": rows,
            "merged": [str(m) for m in ws.merged_cells.ranges],
            "tables": list(ws.tables.keys()),
            "freeze": str(ws.freeze_panes),
        })
    text = json.dumps(out, ensure_ascii=False, default=str, indent=1)
    if args.output:
        open(args.output, "w", encoding="utf-8").write(text)
        print("wrote", args.output)
    else:
        print(text)


if __name__ == "__main__":
    main()
