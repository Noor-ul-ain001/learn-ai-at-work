"""
Build Copperleaf month-end receivables report.
Checks by results, not by reading code: compare totals to checked step 04 figures.

Usage:
  python build_report.py --run-date 2026-11-02
"""
from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]  # repo root
POLICY_VERSION = "Version 4.0 (effective 1 March 2026)"
INPUTS = [
    "copperleaf/invoices.csv",
    "copperleaf/payments-week-44.csv",
    "copperleaf/customers.csv",
    "copperleaf/policies/credit-and-collections-policy.md",
    "step-09-month-end-setup/work/month-end/corrections.csv",
]


def D(value: str | float | int | Decimal) -> Decimal:
    # Quantize money to cents to avoid float drift.
    return Decimal(str(value)).quantize(Decimal("0.01"))


def money(value: Decimal) -> str:
    return f"{value.quantize(Decimal('0.01')):.2f}"


def load_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def parse_date(value: str) -> datetime:
    return datetime.strptime(value, "%Y-%m-%d")


def age_band(days_overdue: int, disputed: bool) -> str:
    # Disputed invoices are reported separately, not aged into reminder bands.
    if disputed:
        return "disputed"
    if days_overdue <= 0:
        return "not yet due"
    if days_overdue <= 30:
        return "1-30"
    if days_overdue <= 60:
        return "31-60"
    if days_overdue <= 90:
        return "61-90"
    return "over 90"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-date", required=True, help="YYYY-MM-DD report date")
    args = parser.parse_args()
    run_date = parse_date(args.run_date)
    run_label = run_date.strftime("%A %d %B %Y").replace(" 0", " ")

    invoices = load_csv(ROOT / "copperleaf/invoices.csv")
    payments = load_csv(ROOT / "copperleaf/payments-week-44.csv")
    customers = {r["customer_id"]: r for r in load_csv(ROOT / "copperleaf/customers.csv")}
    corrections = load_csv(ROOT / "step-09-month-end-setup/work/month-end/corrections.csv")

    # Build invoice state from the source invoice file.
    inv = {}
    for r in invoices:
        inv[r["invoice_no"]] = {
            **r,
            "amount": D(r["amount"]),
            "amount_paid": D(r["amount_paid"]),
            "applied": Decimal("0.00"),  # payments applied by this run
        }

    # Index corrections by payment_id so confirmed splits are explicit.
    corr_by_payment: dict[str, list[dict[str, str]]] = {}
    for c in corrections:
        corr_by_payment.setdefault(c["payment_id"], []).append(c)

    applied_rows = []
    unallocated_rows = []
    used_correction_payments = set()

    # Apply confirmed corrections first (person-confirmed matches).
    for p in payments:
        pid = p["payment_id"]
        if pid not in corr_by_payment:
            continue
        used_correction_payments.add(pid)
        remaining = D(p["amount"])
        for c in corr_by_payment[pid]:
            ino = c["invoice_no"]
            amt = D(c["amount"])
            if ino not in inv:
                unallocated_rows.append({**p, "unallocated_amount": amt, "reason": f"Correction names missing invoice {ino}"})
                remaining -= amt
                continue
            inv[ino]["applied"] += amt
            applied_rows.append({"payment_id": pid, "invoice_no": ino, "amount": amt, "source": "correction"})
            remaining -= amt
        # Any remainder of a confirmed payment stays unallocated (policy 8.1).
        if remaining > Decimal("0.00"):
            unallocated_rows.append({**p, "unallocated_amount": remaining, "reason": "Confirmed part payment remainder held as unallocated (policy 8.1)"})
        elif remaining < Decimal("0.00"):
            unallocated_rows.append({**p, "unallocated_amount": remaining, "reason": "Correction over-applies payment; needs person"})

    # Apply exact matches only when payer, reference and amount match one open invoice exactly.
    for p in payments:
        pid = p["payment_id"]
        if pid in used_correction_payments:
            continue
        ref = (p.get("reference") or "").strip()
        amt = D(p["amount"])
        payer = (p.get("payer_name") or "").strip()
        reason = None
        match = None
        if ref in inv:
            r = inv[ref]
            customer = customers.get(r["customer_id"], {})
            open_amount = r["amount"] - r["amount_paid"] - r["applied"]
            if r["status"] != "Open":
                reason = f"Invoice {ref} is {r['status']}, not Open"
            elif payer != customer.get("name", ""):
                reason = f"Payer does not match invoice customer ({customer.get('name','')})"
            elif amt != open_amount:
                reason = f"Amount does not exactly match open amount ({money(open_amount)})"
            else:
                match = r
        else:
            reason = f"Reference does not match one open invoice ({ref})"

        if match:
            match["applied"] += amt
            applied_rows.append({"payment_id": pid, "invoice_no": ref, "amount": amt, "source": "exact match"})
        else:
            unallocated_rows.append({**p, "unallocated_amount": amt, "reason": reason or "No exact match"})

    # Build report rows for invoices that still have money owing.
    report_rows = []
    for ino, r in inv.items():
        open_amount = r["amount"] - r["amount_paid"] - r["applied"]
        if open_amount <= Decimal("0.00"):
            continue
        # Only Open/Disputed balances belong on the receivables report.
        if r["status"] not in ("Open", "Disputed"):
            continue
        due = parse_date(r["due_date"])
        days_overdue = (run_date - due).days
        disputed = r["status"] == "Disputed"
        band = age_band(days_overdue, disputed)
        cust = customers.get(r["customer_id"], {})
        report_rows.append({
            "invoice_no": ino,
            "customer_id": r["customer_id"],
            "customer_name": cust.get("name", r["customer_id"]),
            "invoice_date": r["invoice_date"],
            "due_date": r["due_date"],
            "amount_open": open_amount,
            "days_overdue": days_overdue,
            "age_band": band,
            "status": "Disputed" if disputed else "Open",
            "credit_limit": D(cust.get("credit_limit", "0")),
        })

    report_rows.sort(key=lambda x: (x["days_overdue"] < 0, -x["days_overdue"], x["customer_id"], x["invoice_no"]))

    # Totals by band. Disputed is shown separately (policy 6.2).
    bands = ["not yet due", "1-30", "31-60", "61-90", "over 90"]
    band_totals = {b: Decimal("0.00") for b in bands}
    disputed_total = Decimal("0.00")
    for r in report_rows:
        if r["age_band"] == "disputed":
            disputed_total += r["amount_open"]
        else:
            band_totals[r["age_band"]] += r["amount_open"]
    total_open = sum(band_totals.values()) + disputed_total

    # Customer balances for hold rule and top balances (balance = all money owed, due or not yet due).
    balances: dict[str, Decimal] = {}
    for r in report_rows:
        balances[r["customer_id"]] = balances.get(r["customer_id"], Decimal("0.00")) + r["amount_open"]

    hold_rows = []
    for cid, bal in sorted(balances.items()):
        cust = customers[cid]
        limit = D(cust["credit_limit"])
        over_60 = [r for r in report_rows if r["customer_id"] == cid and r["status"] != "Disputed" and r["days_overdue"] > 60]
        over_limit_pct = ((bal - limit) / limit * Decimal("100")) if limit > 0 else Decimal("0")
        reasons = []
        if over_60:
            oldest = max(over_60, key=lambda x: x["days_overdue"])
            reasons.append(f"invoice {oldest['invoice_no']} is {oldest['days_overdue']} days overdue (>60)")
        if bal > limit * Decimal("1.10"):
            reasons.append(f"balance {money(bal)} is {money(over_limit_pct)}% of limit {money(limit)} (>10% over)")
        if reasons:
            hold_rows.append({
                "customer_id": cid,
                "customer_name": cust["name"],
                "balance": bal,
                "limit": limit,
                "reason": "; ".join(reasons),
            })

    top5 = sorted(balances.items(), key=lambda kv: (-kv[1], kv[0]))[:5]

    # Final-notice stage: invoices 45 days overdue or more but not disputed (policy 5.1).
    final_notice = [r for r in report_rows if r["status"] != "Disputed" and r["days_overdue"] >= 45]
    final_notice.sort(key=lambda x: (-x["days_overdue"], x["customer_id"], x["invoice_no"]))

    unallocated_total = sum((r["unallocated_amount"] for r in unallocated_rows), Decimal("0.00"))

    out = []
    out.append("# October month-end receivables report (draft)")
    out.append("")
    out.append(f"- **Run date:** {args.run_date} (Monday 2 November 2026)")
    out.append(f"- **Prepared by:** `step-09-month-end-setup/work/month-end/build_report.py` (Copperleaf month-end setup)")
    out.append(f"- **Policy:** Credit and Collections Policy, {POLICY_VERSION}")
    out.append("- **Inputs used:**")
    for i in INPUTS:
        out.append(f"  - `{i}`")
    out.append("- **Rule:** apply a payment only when payer, reference and amount match one open invoice exactly, or when `corrections.csv` confirms it (policy 8.1). No payment applied by guesswork. Draft only; nothing sent.")
    out.append("")
    out.append("## Summary")
    out.append("")
    out.append(f"- **Total open (all money still owed, including disputed):** {money(total_open)}")
    out.append(f"- **Disputed total (shown separately, not aged):** {money(disputed_total)}")
    out.append(f"- **Unallocated payments total:** {money(unallocated_total)}")
    out.append("")
    out.append("## Totals by age band (non-disputed open invoices)")
    out.append("")
    out.append("| Age band | Total |")
    out.append("| --- | ---: |")
    for b in bands:
        out.append(f"| {b} | {money(band_totals[b])} |")
    out.append(f"| **Overdue total (1-90+ days, non-disputed)** | **{money(sum(band_totals[b] for b in bands if b != 'not yet due'))}** |")
    out.append(f"| **Disputed (separate)** | **{money(disputed_total)}** |")
    out.append(f"| **Grand total open** | **{money(total_open)}** |")
    out.append("")

    out.append("## Unallocated payments (held; not applied by guesswork)")
    out.append("")
    out.append("| Payment | Date | Payer | Amount | Reference | Unallocated amount | Reason |")
    out.append("| --- | --- | --- | ---: | --- | ---: | --- |")
    for r in unallocated_rows:
        out.append(f"| {r['payment_id']} | {r['date_received']} | {r['payer_name']} | {r['amount']} | {r['reference']} | {money(r['unallocated_amount'])} | {r['reason']} |")
    out.append(f"| **Total** | | | | | **{money(unallocated_total)}** | |")
    out.append("")

    out.append("## Five largest customer balances (against credit limit)")
    out.append("")
    out.append("| Customer | Balance | Credit limit | % of limit | Within limit? |")
    out.append("| --- | ---: | ---: | ---: | --- |")
    for cid, bal in top5:
        cust = customers[cid]
        limit = D(cust["credit_limit"])
        pct = (bal / limit * Decimal("100")) if limit > 0 else Decimal("0")
        within = "Yes" if bal <= limit else "No"
        out.append(f"| {cust['name']} ({cid}) | {money(bal)} | {money(limit)} | {money(pct)}% | {within} |")
    out.append("")

    out.append("## Accounts meeting hold rule (policy 4.1)")
    out.append("")
    if hold_rows:
        out.append("| Customer | Balance | Credit limit | Reason |")
        out.append("| --- | ---: | ---: | --- |")
        for r in hold_rows:
            out.append(f"| {r['customer_name']} ({r['customer_id']}) | {money(r['balance'])} | {money(r['limit'])} | {r['reason']} |")
    else:
        out.append("None.")
    out.append("")

    out.append("## Invoices at 45-day final-notice stage (policy 5.1)")
    out.append("")
    if final_notice:
        out.append("| Invoice | Customer | Due date | Days overdue | Amount open |")
        out.append("| --- | --- | --- | ---: | ---: |")
        for r in final_notice:
            out.append(f"| {r['invoice_no']} | {r['customer_name']} ({r['customer_id']}) | {r['due_date']} | {r['days_overdue']} | {money(r['amount_open'])} |")
    else:
        out.append("None.")
    out.append("")

    out.append("## Needs a person")
    out.append("")
    out.append("- Review every unallocated payment before any action (policy 8.1/8.2).")
    out.append("- Hold/credit decisions need Finance Manager approval (policy 4.3, 11). Final notices must be signed by the Finance Manager (policy 5.1/11).")
    out.append("- Disputed invoices need dispute handling; no reminder (policy 6.2).")
    out.append("- This is a draft report. Nothing was sent.")
    out.append("")

    report_path = ROOT / "step-09-month-end-setup/work/month-end/october-report.md"
    report_path.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Wrote {report_path}")
    print(f"Total open: {money(total_open)}")
    print(f"Disputed: {money(disputed_total)}")
    print(f"Unallocated: {money(unallocated_total)}")


if __name__ == "__main__":
    main()
