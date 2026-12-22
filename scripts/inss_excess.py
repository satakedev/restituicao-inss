#!/usr/bin/env python3
"""Compute INSS withheld above the monthly ceiling, month by month.

Usage:
    python3 inss_excess.py incomes.json [--as-of YYYY-MM-DD] [--selic] [--json]

incomes.json is a list with one entry per payer per month:
    {"month": "2026-01", "payer": "Employer A", "type": "employee",
     "pay": 10000.00, "withheld": 988.07, "paid": true}

type      "employee" (CLT, domestic, casual) or "individual" (pro-labore, freelancer)
pay       monthly contribution base, without the 13th salary
withheld  INSS actually withheld; omit it to have it computed (marked as estimated)
rate      only for "individual": 0.11 (default) or 0.20
paid      true/false/omitted: was the payer's INSS guide for that month paid?
"""
import argparse
import json
import sys
import urllib.request
from collections import defaultdict
from datetime import date
from decimal import ROUND_DOWN, ROUND_HALF_UP, Decimal

CENT = Decimal("0.01")
RATES = [Decimal("0.075"), Decimal("0.09"), Decimal("0.12"), Decimal("0.14")]
# First month of validity -> upper limit of each bracket. The last one is the ceiling.
TABLES = {
    "2021-01": ["1100.00", "2203.48", "3305.22", "6433.57"],
    "2022-01": ["1212.00", "2427.35", "3641.03", "7087.22"],
    "2023-01": ["1302.00", "2571.29", "3856.94", "7507.49"],
    "2023-05": ["1320.00", "2571.29", "3856.94", "7507.49"],
    "2024-01": ["1412.00", "2666.68", "4000.03", "7786.02"],
    "2025-01": ["1518.00", "2793.88", "4190.83", "8157.41"],
    "2026-01": ["1621.00", "2902.84", "4354.27", "8475.55"],
}
LAST_TABLE_YEAR = 2026
# Differences up to this value are payroll rounding, not a refundable excess.
ROUNDING_TOLERANCE = Decimal("1.00")


def limits_for(month):
    year = int(month[:4])
    if year > LAST_TABLE_YEAR:
        sys.exit(f"No INSS table for {month}: add the {year} table to TABLES first.")
    valid = [start for start in TABLES if start <= month]
    if not valid:
        sys.exit(f"No INSS table for {month}: it is before 2021 and past the 5-year deadline.")
    return [Decimal(v) for v in TABLES[max(valid)]]


def progressive(base, limits):
    """Employee contribution. Each bracket is truncated to cents, as payrolls do."""
    total, floor = Decimal(0), Decimal(0)
    for limit, rate in zip(limits, RATES):
        if base <= floor:
            break
        total += ((min(base, limit) - floor) * rate).quantize(CENT, ROUND_DOWN)
        floor = limit
    return total


def add_months(year, month, count):
    index = year * 12 + month - 1 + count
    return index // 12, index % 12 + 1


def deadline_status(month, as_of):
    """The 5 years run from the date of the withholding, which is the payday."""
    year, mon = int(month[:4]), int(month[5:])
    earliest = date(year + 5, mon, 1)
    after_year, after_month = add_months(year + 5, mon, 2)
    if as_of >= date(after_year, after_month, 1):
        return "expired"
    if as_of >= earliest:
        return "check payday: deadline is now"
    if (earliest - as_of).days <= 120:
        return f"urgent: before {earliest.isoformat()}"
    return "ok"


def fetch_selic():
    url = ("https://api.bcb.gov.br/dados/serie/bcdata.sgs.4390/dados"
           "?formato=json&dataInicial=01/01/2021")
    with urllib.request.urlopen(url, timeout=30) as response:
        rows = json.load(response)
    return {r["data"][6:] + "-" + r["data"][3:5]: Decimal(r["valor"]) for r in rows}


def selic_percent(month, as_of, monthly):
    """From the 2nd month after the month worked to the month before as_of, plus 1%."""
    year, mon = add_months(int(month[:4]), int(month[5:]), 2)
    end = (as_of.year, as_of.month)
    if (year, mon) > end:
        return Decimal(0)
    total = Decimal(1)
    while (year, mon) < end:
        key = f"{year}-{mon:02d}"
        if key not in monthly:
            sys.exit(f"Selic for {key} is not published yet; use an earlier --as-of.")
        total += monthly[key]
        year, mon = add_months(year, mon, 1)
    return total


def analyze_month(month, entries, as_of):
    limits = limits_for(month)
    ceiling = limits[-1]
    employees = [e for e in entries if e["type"] == "employee"]
    individuals = [e for e in entries if e["type"] == "individual"]
    if len(employees) + len(individuals) != len(entries):
        sys.exit(f'{month}: "type" must be "employee" or "individual".')

    notes, withheld_total = [], Decimal(0)
    pay_total = sum(Decimal(str(e["pay"])) for e in entries)
    employee_pay = sum((Decimal(str(e["pay"])) for e in employees), Decimal(0))

    # Employee pay fills the ceiling first; individual pay only uses the room left
    # (IN RFB 2.110/2022, art. 49, par. 2).
    due = progressive(min(employee_pay, ceiling), limits)
    room = max(ceiling - employee_pay, Decimal(0))
    if len({str(e.get("rate", "0.11")) for e in individuals}) > 1 and room > 0:
        notes.append("different rates: review the order of the payers")
    for entry in individuals:
        base = min(Decimal(str(entry["pay"])), room)
        due += (base * Decimal(str(entry.get("rate", "0.11")))).quantize(CENT, ROUND_DOWN)
        room -= base

    for entry in entries:
        if entry.get("withheld") is not None:
            withheld_total += Decimal(str(entry["withheld"]))
            continue
        base = min(Decimal(str(entry["pay"])), ceiling)
        if entry["type"] == "employee":
            withheld_total += progressive(base, limits)
        else:
            rate = Decimal(str(entry.get("rate", "0.11")))
            withheld_total += (base * rate).quantize(CENT, ROUND_DOWN)
        notes.append(f"estimated withholding: {entry['payer']}")

    excess = withheld_total - due
    if excess <= ROUNDING_TOLERANCE:
        excess = Decimal(0)
    status = "no excess"
    if excess:
        status = "claim"
        unpaid = [e["payer"] for e in entries if e.get("paid") is False]
        if unpaid:
            status = "hold"
            notes.append("guide not paid: " + ", ".join(unpaid))
        unknown = [e["payer"] for e in individuals if e.get("paid") is None]
        if unknown:
            notes.append("payment not checked: " + ", ".join(unknown))
        deadline = deadline_status(month, as_of)
        if deadline == "expired":
            status = "expired"
        elif deadline != "ok":
            notes.append(deadline)
    return {"month": month, "ceiling": ceiling, "pay": pay_total, "withheld": withheld_total,
            "due": due, "excess": excess, "status": status, "notes": notes}


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("incomes")
    parser.add_argument("--as-of", type=date.fromisoformat, default=date.today())
    parser.add_argument("--selic", action="store_true", help="estimate the Selic correction")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    with open(args.incomes, encoding="utf-8") as handle:
        incomes = json.load(handle)
    by_month, seen = defaultdict(list), set()
    for entry in incomes:
        key = (entry["month"], entry["payer"], entry["type"])
        if key in seen:
            sys.exit(f"Duplicate entry: {key}. Add the amounts up or remove one.")
        seen.add(key)
        by_month[entry["month"]].append(entry)

    monthly = fetch_selic() if args.selic else None
    rows = [analyze_month(m, by_month[m], args.as_of) for m in sorted(by_month)]
    totals = defaultdict(Decimal)
    for row in rows:
        totals[row["status"]] += row["excess"]
        if monthly and row["status"] == "claim":
            row["selic_percent"] = selic_percent(row["month"], args.as_of, monthly)
            row["selic"] = (row["excess"] * row["selic_percent"] / 100).quantize(CENT, ROUND_HALF_UP)
            totals["selic"] += row["selic"]
    totals.pop("no excess", None)

    if args.json:
        print(json.dumps({"months": rows, "totals": totals}, default=str, indent=2))
        return
    print("| Month | Ceiling | Total pay | Withheld | Due | Excess | Status | Selic | Notes |")
    print("|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        selic = f"{r['selic']} ({r['selic_percent']}%)" if "selic" in r else "-"
        print(f"| {r['month']} | {r['ceiling']} | {r['pay']} | {r['withheld']} | {r['due']} "
              f"| {r['excess']} | {r['status']} | {selic} | {'; '.join(r['notes'])} |")
    print("\nTotals: " + (", ".join(f"{k} {v}" for k, v in totals.items()) or "nothing to claim"))


if __name__ == "__main__":
    main()
