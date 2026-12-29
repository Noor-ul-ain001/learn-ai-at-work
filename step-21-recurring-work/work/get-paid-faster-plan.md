# Get paid faster — plan for Amira (question to plan)

**Question (Amira):** "How could Copperleaf get paid faster?"  
**Date:** 2026-12-29 (as-of data: 2026-11-02)  
**Method:** 4 stages (frame, gather, make sense, recommend) with 2 checks at each stage (9.7). Draft for decision; no messages sent.

## Stage 1 — Frame

**Frame:** Copperleaf wants to reduce overdue receivables and time-to-cash without breaking policy, customer trust, or fraud controls.

**Checks (2):**
1. **Scope check:** Is this about receivables collection process (not sales pricing/product)? Yes.
2. **Success check:** Can we measure it from Copperleaf files? Yes — overdue total, days overdue, unallocated/unclear payments, hold-rule cases.

## Stage 2 — Gather (sources)

**Inside Copperleaf files (worked out):**
- `step-04-three-deliverables/work/claude/figures.csv` (checked), `copperleaf/invoices.csv`, `copperleaf/customers.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/policies/credit-and-collections-policy.md`.

**Figures worked out from Copperleaf files:**
- Open total: **36,878.25** (checked figures).
- Overdue non-disputed: **17,765.64** across **15** invoices (48.2% of open total).
- Disputed (separate): **1,084.06** (INV-4199, Brickyard Bistro) — not a reminder target.
- Not yet due: **18,028.55**.
- Oldest overdue: **INV-4141 Harbourline Hotels Group 1,414.76, 72 days overdue** (hold trigger met; balance 10,211.79, limit 25,000).
- Top overdue balances: Harbourline 10,211.79; Westgate College Catering 3,978.99; Maple Court Care Home 1,487.44.
- Unclear/unallocated week-44 payments needing person: PAY-9037 (495.46, unconfirmed ref), PAY-9039 (792.45 possible duplicate), PAY-9040 (152.91 already-paid ref), PAY-9041 (640.00 unknown payer), PAY-9042 (212.40 ref not found), PAY-9036 remainder (120.00). Total clearly needing resolution = **2,413.22** (matches checked figure).

**Outside source (opened):**
- GOV.UK, "Late commercial payments: charging interest and debt recovery" — payment becomes late 30 days after invoice/customer gets invoice etc. (opened 2026-12-29): https://www.gov.uk/late-commercial-payments-interest-debt-recovery
- GOV.UK, "Charging interest on commercial debt" — statutory interest 8% + Bank of England base rate for B2B (UK example; local law differs) (opened 2026-12-29): https://www.gov.uk/late-commercial-payments-interest-debt-recovery/charging-interest-commercial-debt

**Checks (2):**
1. **Source check:** Every figure above traced to Copperleaf files named; outside claims cited with opened links. Yes.
2. **Evidence check:** No claim uses Appendix A as current rule; disputed invoice separated. Yes.

## Stage 3 — Make sense

- Biggest cash impact is **Harbourline (10,211.79 overdue, 57.5% of overdue total)** including one >60-day invoice (hold trigger). This is a relationship + control issue, not just a reminder issue.
- **2,413.22** is stuck in unclear/unallocated payments; resolving it improves cash certainty and prevents wrong reminders.
- Current policy already has a clear ladder (7/21/35/45/60 days) and hold rule; the gap is consistent execution and fast exception handling.
- UK guidance shows clear late-payment terms/interest exist in law, but Copperleaf must use local legal advice before changing contract terms/interest charges (outside UK source is example only).

**Checks (2):**
1. **Logic check:** Recommendations follow from evidence (largest overdue + unresolved cash + existing policy). Yes.
2. **Risk check:** No action suggests sending/refunding/bank change by AI; person approvals remain. Yes.

## Stage 4 — Recommend (plan Amira can act on)

| Action | Owner | When | How we will know it worked |
| --- | --- | --- | --- |
| 1. Run weekly Monday report + same-day exception review; resolve the 5 unallocated/unclear payments (and PAY-9036 remainder) with evidence. | Ben does daily matching/review; Rosa approves confirmed allocations. | Weekly; clear week-44 items by 2026-11-09. | Unallocated total falls from 2,413.22; each item has confirmed evidence or documented customer contact (8.2). |
| 2. Escalate Harbourline same day: propose hold per 4.1 for INV-4141 (>60 days), get Rosa approval, tell Amira same day; agree written payment plan before lifting/continuing credit. | Rosa approves; Amira informed; Ben prepares evidence pack. | Within 1 business day of report (by 2026-11-03). | Hold decision recorded; INV-4141/overdue balance reduced; no new credit delivery while hold active unless approved plan exists. |
| 3. Tighten prevention: confirm PO/invoice references at order/invoice stage and use reminder ladder every week; review terms/interest only after local legal advice. | Rosa (policy/process owner), Ben (execution). | Start next invoice cycle; review in 30 days. | Fewer "needs person" payments next month; reminder aging shows fewer >30-day invoices; no policy breach. |

## Limits / honesty
- This is a draft plan, not legal advice.
- UK late-payment links are example sources; Copperleaf must confirm local Pakistan/legal/accounting rules before charging interest/fees.
- All customer/payment actions require human review and policy compliance.