#!/usr/bin/env python3
"""Recalculate real workbooks to check a bounded spreadsheet behaviour contract."""
import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import PatternFill


FORMULAS = {
    "healthy_product": "=B2*B3",
    "healthy_alternative": "=SUMPRODUCT(B2,B3)",
    "hardcoded": 30,
    "wrong_input_cell": "=B4*B3",
}
SCENARIOS = {
    "baseline": (3, 10, False),
    "quantity_only": (4, 10, False),
    "price_only": (3, 11, False),
    "format_only": (3, 10, True),
    "zero_quantity": (0, 10, False),
}


def check(root, office):
    source = root / "witness.xlsx"
    workbook = Workbook()
    workbook.remove(workbook.active)
    tabs = {}
    for implementation, formula in FORMULAS.items():
        for scenario, (quantity, price, format_only) in SCENARIOS.items():
            # Separate worksheets: no formula refers to any other sheet.
            tab = f"case_{len(tabs) + 1:02d}"
            sheet = workbook.create_sheet(tab)
            tabs[implementation, scenario] = tab
            sheet.append(("field", "value"))
            sheet.append(("quantity", quantity))
            sheet.append(("unit price", price))
            sheet.append(("initial quantity (constant)", 3))
            sheet.append(("total", formula))
            if format_only:
                sheet["B2"].fill = PatternFill("solid", fgColor="FF00FF00")
    workbook.save(source)
    workbook.close()
    out = root / "recalculated"
    out.mkdir()
    try:
        proc = subprocess.run([office, f"-env:UserInstallation={(root / 'office-profile').as_uri()}",
                               "--headless", "--convert-to", "xlsx", "--outdir", str(out), str(source)],
                              timeout=45, capture_output=True, text=True)
    except (OSError, subprocess.TimeoutExpired) as error:
        raise ValueError(f"workbook engine did not complete: {error}") from error
    result_file = out / source.name
    if proc.returncode or not result_file.is_file():
        raise ValueError(f"recalculation failed or produced no workbook: {proc.stderr.strip()}")
    observed = {}
    book = load_workbook(result_file, data_only=True, read_only=True)
    try:
        if set(book.sheetnames) != set(tabs.values()):
            raise ValueError("unexpected recalculated worksheet set")
        for (implementation, scenario), tab in tabs.items():
            value = book[tab]["B5"].value
            if type(value) not in (int, float):
                raise ValueError(f"no numeric observation for {implementation}/{scenario}")
            observed.setdefault(implementation, {})[scenario] = value
    finally:
        book.close()
    # Acceptance is independent of formula text. Negative controls must actually fail.
    expected = {name: q * p for name, (q, p, _) in SCENARIOS.items()}
    mismatches = {impl: [scenario for scenario in expected if values[scenario] != expected[scenario]]
                  for impl, values in observed.items()}
    if {values["baseline"] for values in observed.values()} != {30}:
        raise ValueError("the intended one-output collision was not reproduced")
    if (mismatches["healthy_product"] or mismatches["healthy_alternative"]
            or set(mismatches["hardcoded"]) != {"quantity_only", "price_only", "zero_quantity"}
            or set(mismatches["wrong_input_cell"]) != {"quantity_only", "zero_quantity"}):
        raise ValueError(f"predeclared controls did not separate: {mismatches}")
    return {"expected": expected, "observed": observed, "mismatches": mismatches,
            "scope": "created workbook fixtures and stated scenarios; not model performance"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--office", default=shutil.which("soffice") or shutil.which("libreoffice"))
    parser.add_argument("--artifacts", type=Path, help="optional new directory for the source and recalculated workbooks")
    args = parser.parse_args()
    if not args.office:
        parser.error("no LibreOffice engine; no fixture result")
    try:
        if args.artifacts:
            args.artifacts.mkdir(parents=True, exist_ok=False)
            result = check(args.artifacts.resolve(), args.office)
        else:
            with tempfile.TemporaryDirectory() as folder:
                result = check(Path(folder), args.office)
    except (ValueError, OSError) as error:
        print(f"No fixture result: {error}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
