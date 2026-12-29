# Step 15: First 10 percent — weekly reminder run

**Written before the run.** (This file should be committed before `work/rhythm-run/` outputs.)

## 1. Intent (outcome and why)

Produce a correct draft reminder list for this week's overdue invoices so Ben can review and Rosa can approve before any customer is contacted. This matters because wrong reminders damage trust (and policy 5.2/6.2 forbids reminders on disputed/paid issues), while missed reminders delay cash.

## 2. Scope

**In scope**
- Use only: `step-04-three-deliverables/work/claude/figures.csv` (checked figures, report date 2026-11-02) and `copperleaf/policies/credit-and-collections-policy.md` (Version 4.0, effective 2026-03-01, section 5; also 6.2/10.2 as relevant).
- List open overdue invoices that have reached a reminder stage as of Monday 2 November 2026.
- For each: customer, invoice, due date, amount open, days overdue, reminder stage (policy 5.1), who should act, source/note.
- Flag "Needs a person" items (disputed, unconfirmed payment, missing info).

**Out of scope**
- No sending emails/messages. No contacting customers.
- No applying payments, no changing records, no bank/contact changes.
- No guessing missing amounts/dates.
- No use of files outside the named sources.

## 3. Authority for this task (within Role Contract)

The worker may:
- **Observe:** read the named files and cite rows/policy sections.
- **Execute (internal calculation/check):** calculate/check days-overdue stage against policy 5.1.
- **Draft:** produce a draft reminder list marked `DRAFT — NOT SENT`.
- **Escalate:** mark disputed/unclear items as "Needs a person".

The worker may not:
- send/contact any customer (**Never**)
- mark disputed invoice as remindable (**Never**; escalate)
- approve/send final notice/hold (**Never/Recommend only**)
- change bank details, refund, or apply payments (**Never**)

This is narrower than or equal to Role Contract Draft 1.

## 4. Review contract (how we know it's right)

**Must be checked**
- Every row's amount/days/due date matches `figures.csv`.
- Every stage matches policy 5.1 for the days overdue.
- No disputed invoice appears as a reminder (INV-4199 excluded).
- No paid/unclear item is treated as safe to send without a note (Riverside INV-4220 / PAY-9037 flagged).
- Draft is marked `DRAFT — NOT SENT`; no send action.

**Evidence that comes back**
- `work/rhythm-run/reminder-list.md` (draft list)
- `work/rhythm-run/record.md` (files read, steps, uncertainties, stops)

**Success means**
- All due reminders included, correctly staged, sources named, disputed excluded, risky items flagged, no sending.

**Stop and ask when**
- a source file is missing/conflicting
- an invoice is disputed/paid/unclear
- any request asks to send or change customer/bank data
- policy version is unclear.