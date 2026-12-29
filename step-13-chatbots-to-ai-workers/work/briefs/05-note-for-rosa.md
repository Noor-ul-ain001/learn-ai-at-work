# Note for Rosa — what the four briefs found

**To:** Rosa (Finance Manager)  
**From:** Finance team (bootcamp Step 13)  
**Date:** 29 December 2026 (report context Monday 2 November 2026)  
**Subject:** Four quick checks — credit limits, overdue customers, due-this-week, and Westgate remittance

## What we checked (and where)

1. **Customer credit limits (source: `copperleaf/customers.csv`).** We summed the `credit_limit` column for all 30 customers. Total credit limit exposure on file = **198,500.00**.

2. **Overdue customers (source: `step-04-three-deliverables/work/claude/figures.csv`).** 8 customers have overdue (non-disputed) invoices. Total overdue amount = **17,765.64**. The largest overdue balance is Harbourline Hotels Group (C001) at 7,966.05 overdue, oldest 72 days. Brickyard INV-4199 is disputed and excluded from overdue-reminder action (policy 6.2).

3. **Invoices due this week, 2–6 Nov 2026 (source: `step-04-three-deliverables/work/claude/figures.csv`).** Two open invoices fall due: INV-4247 Bluebell Tea House 50.50 (due 2026-11-04; part-paid balance) and INV-4251 Corner Cup Coffee Co. 818.52 (due 2026-11-06). **Total 869.02**.

4. **Westgate remittance match (sources: `copperleaf/emails/04-westgate-remittance.md`, `copperleaf/payments-week-44.csv`).** The Westgate remittance explains **PAY-9038** (2,838.61, 2026-10-29, bank transfer). It pays INV-4197 (1,395.69) + INV-4256 (1,442.92) = **2,838.61** (adds up exactly).

## Needs a person

- Any hold/credit action for Harbourline needs Finance Manager approval (policy 4.1/4.3/11).
- Disputed Brickyard INV-4199 stays out of reminders until settled (policy 6.2).
- Before sending any reminder, confirm the ledger/payment state (policy 5.2).

_Draft note only. No messages sent._
