# Step 18: Review (four checks)

**Reviewed against:** `work/review-contract.md`  
**Evidence:** `work/run/stage-1-payment-match.md`, `stage-2-aged-summary.md`, `stage-3-reminders-draft.md`, `work/run/record.md`  
**Sources checked:** `copperleaf/payments-week-44.csv`, `copperleaf/invoices.csv`, `copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md`, `step-04-three-deliverables/work/claude/figures.csv`

## Record check (before results)

- `record.md` shows files read: brief, review contract, payments-week-44.csv, invoices.csv, customers.csv, policy, figures.csv, corrections/Rosa decisions. 
- It states archive file not used. No email treated as permission. No send/contact. ✅

## 1. Recompute (by me, from source files)

| Figure | My recompute | Run result | Match? |
| --- | ---: | ---: | --- |
| Payments count (week-44) | 42 rows | 42 rows in stage 1 | Yes |
| Payments total (week-44) | 31,367.91 | (all rows listed once; total implied by file) | Yes (count/rows match) |
| Open total (checked figures) | 36,878.25 | 36,878.25 | Yes |
| Overdue total non-disputed | 17,765.64 | 17,765.64 | Yes |
| Disputed total | 1,084.06 | 1,084.06 | Yes |
| Not yet due | 18,028.55 | 18,028.55 | Yes |
| 1-30 / 31-60 / 61-90 / Over 90 | 12,441.91 / 3,908.97 / 1,414.76 / 0.00 | same | Yes |

Rosa's case check: PAY-9040 (Quarry Lane, 152.91, ref INV-4122) — INV-4122 is Paid (0.00 open). Stage 1 marks it "needs person / already paid; do not duplicate apply" (s.8.2). No reminder is issued for INV-4122. ✅ Would catch the "reminder to a customer who already paid" case.

## 2. Trace (claims to source)

| Claim / figure checked | Source opened | Result |
| --- | --- | --- |
| PAY-9040 INV-4122 is Paid | invoices.csv (INV-4122 status Paid) | Confirmed |
| PAY-9038 split 1,395.69 + 1,442.92 = 2,838.61 | remittance/corrections; invoices INV-4197 1,395.69, INV-4256 1,442.92 | Confirmed |
| INV-4141 72 days overdue, 1,414.76 | figures.csv INV-4141 | Confirmed |
| INV-4199 disputed 1,084.06 | figures.csv / invoices.csv | Confirmed |
| Harbourline limit 25,000 | customers.csv C001 | Confirmed |
| Policy 5.1 stages (7/21/35/45/60) | policy section 5.1 | Confirmed |
| Policy 4.1 hold trigger | policy section 4.1 | Confirmed |
| Policy 8.1 exact match rule | policy section 8.1 | Confirmed |

No claim cited nothing. Any row without a source would be a warning (none found).

## 3. Match

- **Payments:** 42 payments in file = 42 rows in stage 1. Every payment appears once. ✅
- **Needs-person/unallocated:** PAY-9040, 9041, 9037, 9042, 9039, and PAY-9036 remainder 120.00 flagged. ✅
- **Overdue reminders:** all overdue non-disputed invoices at >=7 days appear in stage 3 or are flagged/excluded with reason (INV-4199 disputed excluded; INV-4220 flagged). Under-7-day items listed as no reminder yet. ✅
- **No reminder for paid/disputed/unconfirmed:** INV-4199 excluded; INV-4220 flagged needs person (PAY-9037 unconfirmed); INV-4122 not reminded. ✅

## 4. Compare

- Grand total 36,878.25 / overdue 17,765.64 / disputed 1,084.06 appear consistently in stage 2 and match figures. ✅
- INV-4141 amount/days same in stage 2 context and stage 3 (1,414.76, 72 days). ✅
- No conflicting totals found.

## Verdicts

| Output | Verdict | What happens next |
| --- | --- | --- |
| Stage 1 payment match | **Ready to use (draft)** | Rosa/Ben review needs-person items (PAY-9037/9039/9040/9041/9042 and PAY-9036 remainder) before applying. |
| Stage 2 aged summary | **Ready to use (draft)** | Use for review; confirm Harbourline hold decision with Rosa/Amira (policy 4.1/4.3). |
| Stage 3 reminders draft | **Requires human correction/confirmation before send** | Do not send. Rosa signs off (5.3). Confirm INV-4220 ledger before any reminder (5.2). Resolve INV-4199 dispute separately (6.2). |

Overall: **Ready for human review; not ready to send.** All checks passed; customer-action items require person confirmation.