# Stage 2 — Aged open invoices summary (draft)

**Report date:** Monday 2 November 2026  
**Sources:** `step-04-three-deliverables/work/claude/figures.csv` (checked), `copperleaf/invoices.csv`, `copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md` v4.0 (s.4.1, 6.2).  
**Note:** Step 04 figures passed checks; used as checked source.

## Totals by age band (open, non-disputed)

| Age band | Total |
| --- | ---: |
| Not yet due | 18,028.55 |
| 1-30 days | 12,441.91 |
| 31-60 days | 3,908.97 |
| 61-90 days | 1,414.76 |
| Over 90 days | 0.00 |
| **Overdue total (non-disputed)** | **17,765.64** |
| **Disputed (separate, not aged for reminder)** | **1,084.06** |
| **Grand total open** | **36,878.25** |

## Hold-rule flags (policy 4.1)

| Customer | Balance | Credit limit | Reason | Policy |
| --- | ---: | ---: | --- | --- |
| Harbourline Hotels Group (C001) | 10,211.79 | 25,000.00 | INV-4141 is 72 days overdue (>60 days). Limit not breached (40.85%). | 4.1, 4.3, 11 |

## Disputed (separate)

| Invoice | Customer | Amount open | Days overdue | Status |
| --- | --- | ---: | ---: | --- |
| INV-4199 | Brickyard Bistro (C004) | 1,084.06 | 33 | Disputed — no reminder (5.2/6.2) |

All totals reconcile to checked figures.csv. No guessed amounts.