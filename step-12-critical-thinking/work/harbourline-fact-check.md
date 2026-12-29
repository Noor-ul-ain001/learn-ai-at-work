# Step 12: Harbourline fact check

_Date: 29 December 2026. Checked against Copperleaf files (not from memory)._

## Source files checked

- `copperleaf/customers.csv` (Harbourline row)
- `step-04-three-deliverables/work/claude/figures.csv` (checked figures, report date 2026-11-02)
- `copperleaf/invoices.csv` (Harbourline invoices)
- `copperleaf/policies/credit-and-collections-policy.md` (Version 4.0, sections 4.1, 4.3, 5.1, 10.3, 11)
- `copperleaf/emails/01-harbourline-payment-delay.md` (customer promise)

## Load-bearing points

| # | Load-bearing point (from the draft) | Source file / record | What the source shows | Status |
| --- | --- | --- | --- | --- |
| 1 | Harbourline (C001, Harbourline Hotels Group) credit limit is 25,000.00, 30-day terms, status "Active - under review". | `copperleaf/customers.csv` row C001 | `credit_limit=25000`, `payment_terms_days=30`, `status=Active - under review`. | Confirmed |
| 2 | INV-4141 is 1,414.76, due 2026-08-22, 72 days overdue (61-90 band) as of 2026-11-02. | `step-04-three-deliverables/work/claude/figures.csv` row INV-4141; `copperleaf/invoices.csv` row INV-4141 (amount 1414.76, amount_paid 0.00, Open) | Both show same invoice/due/amount; figures show 72 days overdue. | Confirmed |
| 3 | Harbourline has 5 open invoices totaling 10,211.79 (INV-4141 1,414.76 + INV-4161 1,115.12 + INV-4193 2,583.78 + INV-4207 2,852.39 + INV-4238 2,245.74). | `figures.csv` Harbourline rows + `invoices.csv` INV-4238 row | Figures list 4 overdue rows totaling 7,966.05; INV-4238 is also open (2,245.74, 5 days overdue) in invoices.csv/figures context. Total open = 10,211.79. | Confirmed (full open balance includes INV-4238) |
| 4 | Policy 4.1 hold trigger: place account on hold when any invoice is more than 60 days overdue, or when total balance is more than 10% over credit limit. | `credit-and-collections-policy.md` section 4.1 | States both triggers exactly. | Confirmed |
| 5 | INV-4141 (72 days) meets the >60-day hold trigger. Balance 10,211.79 is 40.85% of 25,000 limit (not over limit). | Calculation from points 1-3; policy 4.1 | 72 > 60 = trigger met. 10,211.79 / 25,000 = 40.85% (< 110%) = limit trigger not met. | Confirmed |
| 6 | Policy 4.3: Finance Manager approves placing/releasing a hold; Owner told same day for any account on hold with a credit limit above 10,000. | `credit-and-collections-policy.md` section 4.3 | Matches exactly. Harbourline limit 25,000 > 10,000. | Confirmed |
| 7 | Policy 5.1: 45 days = final notice signed by Finance Manager; 60 days = account placed on hold. INV-4141 is past 60 days; INV-4161 (58 days) is past 45 days. | `credit-and-collections-policy.md` section 5.1; `figures.csv` | INV-4141 72 days (>60); INV-4161 58 days (>45). | Confirmed |
| 8 | Harbourline promised to pay all open Copperleaf invoices by end of November, or proposed a two-part plan (half Nov, half Dec), and asked to keep deliveries going. | `copperleaf/emails/01-harbourline-payment-delay.md` dated 29 Oct 2026 | Email states delay due to new finance system; promises end-Nov payment or half/half plan; asks to keep deliveries going. | Confirmed (promise is a claim in an email, not payment received) |
| 9 | No record in these files shows any payment received from Harbourline in week 44 or any confirmed payment plan approved by Rosa/Amira. | `copperleaf/payments-week-44.csv` (no Harbourline payer row); no approval record in files | No Harbourline payment row found in week-44 payments. No plan approval file exists. | Confirmed (limited to files checked) |

## Notes

- The email is evidence of what Harbourline said, not evidence that payment will happen.
- The hold decision still needs human judgment (Rosa approves; Amira told same day). The fact check supports the policy trigger; it does not make the business decision by itself.
