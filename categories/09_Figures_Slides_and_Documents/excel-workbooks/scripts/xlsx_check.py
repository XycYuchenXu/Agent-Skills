#!/usr/bin/env python3
"""Scan an .xlsx for error values, count formulas, report sheets."""
import argparse, json, sys

import openpyxl

ERRORS = ("#REF!", "#VALUE!", "#DIV/0!", "#NAME?", "#N/A", "#NUM!", "#NULL!")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    args = ap.parse_args()

    wb = openpyxl.load_workbook(args.path, data_only=False)
    report = {"file": args.path, "sheets": [], "errors": []}
    formulas = 0
    for ws in wb.worksheets:
        n_formula = 0
        for row in ws.iter_rows():
            for c in row:
                if c.data_type == "f":
                    n_formula += 1
                if isinstance(c.value, str) and c.value in ERRORS:
                    report["errors"].append("%s!%s" % (ws.title, c.coordinate))
        formulas += n_formula
        report["sheets"].append({"name": ws.title, "dimensions": ws.dimensions, "formulas": n_formula})
    report["total_formulas"] = formulas
    print(json.dumps(report, ensure_ascii=False, indent=1))
    if report["errors"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
