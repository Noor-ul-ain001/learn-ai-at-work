---
name: copperleaf-month-end
description: Use when running Copperleaf's month-end receivables report. Use when asked to "run the month-end report", "build the receivables report", "age the receivables", or "prepare the month-end pack" for Copperleaf. Not for sending messages, contacting customers, or changing source files.
---

# Copperleaf Month-End Report

## Purpose

Run the month-end receivables report the same way every time. Draft only.

## Steps

1. **Read the instructions.** Open `step-09-month-end-setup/work/month-end/instructions.md` and follow it exactly. Confirm the run date.
2. **Run the script with the run date.** Run:
   `python step-09-month-end-setup/work/month-end/build_report.py --run-date YYYY-MM-DD`
   Use the run date given (first working morning of the month). Do not guess the date.
3. **Check the report's totals add up.** Open `step-09-month-end-setup/work/month-end/october-report.md` and confirm:
   - band totals + disputed = grand total open;
   - total open, each band and disputed total match the checked figures (`step-04-three-deliverables/work/claude/figures.csv` or the checked copy named in NOTES);
   - unallocated total equals the sum of unallocated rows;
   - hold list matches policy 4.1.
4. **List anything unallocated or needing a person.** Report unallocated payments, disputed invoices, holds needing approval, final notices needing Finance Manager signature, and any mismatch. Do not resolve by guesswork.
5. **Stop. Never send.** Save/report the draft only. Do not email, message, contact a customer, commit, or push.

## Sources (every run)

- `copperleaf/invoices.csv`
- `copperleaf/payments-week-44.csv`
- `copperleaf/customers.csv`
- `copperleaf/policies/credit-and-collections-policy.md`
- `step-09-month-end-setup/work/month-end/corrections.csv`