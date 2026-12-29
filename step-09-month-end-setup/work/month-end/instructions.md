# Copperleaf month-end receivables report — standing instructions

**Owner:** Rosa, Finance Manager (approves).  
**Prepared for:** Copperleaf finance team (Rosa, Ben, learner).  
**Policy:** Copperleaf Supply Credit and Collections Policy, Version 4.0 (effective 1 March 2026).  
**Report as of:** the run date given (first working morning of the month; for this run Monday 2 November 2026).

## Purpose

Build the month-end receivables report the same way every time, so any team member can run it and Rosa can review it before anyone acts on it.

## Inputs (read these every run)

- `copperleaf/invoices.csv` — all invoices (invoice amount, amount paid, status).
- `copperleaf/payments-week-44.csv` — payments received in week 44.
- `copperleaf/customers.csv` — customer names, credit limits, status.
- `copperleaf/policies/credit-and-collections-policy.md` — policy rules (Version 4.0).
- `step-09-month-end-setup/work/month-end/corrections.csv` — person-confirmed payment matches (read every run).

Do not use any other file as a source of amounts, limits, or decisions.

## Rules (apply exactly)

1. **Apply payments only when safe (policy 8.1).** Apply a payment to an open invoice only when payer, reference and amount match one open invoice exactly, or when `corrections.csv` confirms the match (confirmed by a named person and date). Never apply a payment by guesswork.
2. **Unallocated money.** Any payment amount that cannot be matched by rule 1 (or the unmatched remainder of a confirmed part payment) is held as unallocated. List each unallocated item and the total.
3. **Aging.** Age every open invoice as of the run date. Use days overdue = run date minus due date. Age bands: Not yet due (0 or less), 1-30, 31-60, 61-90, Over 90. Show totals by band.
4. **Disputed invoices.** Keep disputed invoices out of the aging bands and show the disputed total separately (policy 6.2: reminders stop for a disputed invoice; it is still reported).
5. **Holds and notices.** Flag accounts that meet the hold rule in policy 4.1 (any invoice more than 60 days overdue, or balance more than 10 percent over the credit limit). List invoices at the 45-day final-notice stage (policy 5.1: 45 days = final notice signed by Finance Manager). Balance means everything a customer owes, due or not yet due (policy Appendix B).
6. **Draft only.** Produce a draft report for Rosa to review. Send nothing. Do not contact any customer. Do not commit or push.

## Report must include

- Run date, inputs used, and policy version at the top.
- Total open (all open/disputed invoices still owing, after applied payments).
- Totals by age band (Not yet due, 1-30, 31-60, 61-90, Over 90) and disputed total shown separately.
- Unallocated payments with their total.
- The five largest customer balances against their credit limits.
- Accounts that meet the hold rule (policy 4.1) and why.
- Invoices at the 45-day final-notice stage (policy 5.1).
- Anything that needs a person (uncertain matches, approvals, disputes).

## Checks before keeping

- Totals add up and agree with the checked figures (`step-04-three-deliverables/work/claude/figures.csv`, or the checked copy named in NOTES).
- Every hold-flagged account meets policy 4.1; no account that meets 4.1 is missing.
- No file outside this step's folder changed. Nothing was sent.