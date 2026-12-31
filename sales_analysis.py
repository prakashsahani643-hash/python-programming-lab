"""Summarize sales by product using an optional CSV file path."""

import csv
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path


def summarize(path):
    totals = {}
    units = 0
    with path.open(encoding="utf-8-sig", newline="") as file:
        rows = csv.DictReader(file)
        if not {"product", "quantity", "unit_price"}.issubset(rows.fieldnames or []):
            raise ValueError("Required columns: product, quantity, unit_price")
        for row in rows:
            product = (row["product"] or "").strip()
            try:
                quantity = int(row["quantity"] or "")
                price = Decimal(row["unit_price"] or "")
                if not product or quantity < 1 or not price.is_finite() or price < 0:
                    raise ValueError
                if price != price.quantize(Decimal("0.01")):
                    raise ValueError
            except (ValueError, InvalidOperation):
                raise ValueError(f"Invalid sale on line {rows.line_num}") from None
            totals[product] = totals.get(product, 0) + quantity * price
            units += quantity
    if not totals:
        raise ValueError("No sales found.")
    return units, totals


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("sample_sales.csv")
    try:
        units, totals = summarize(path)
    except (OSError, ValueError, csv.Error) as error:
        raise SystemExit(f"Cannot read sales: {error}")

    print("Revenue by product")
    for product in sorted(totals, key=totals.get, reverse=True):
        print(f"{product:<20} Rs. {totals[product]:,.2f}")
    print(f"Units sold: {units}")
    print(f"Total revenue: Rs. {sum(totals.values()):,.2f}")
    highest = max(totals.values())
    leaders = [name for name in totals if totals[name] == highest]
    print("Highest revenue:", ", ".join(leaders))


if __name__ == "__main__":
    main()
