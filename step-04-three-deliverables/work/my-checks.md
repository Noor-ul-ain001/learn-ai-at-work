# Step 04: My checks of the figures and the three deliverables

_Checked on 29 December 2026 against `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `step-03-first-whole-job/work/claude/payment-matches.csv`, `step-04-three-deliverables/start/rosas-decisions.md`, `copperleaf/customers.csv` and `copperleaf/policies/credit-and-collections-policy.md`. The report date is Monday 2 November 2026._

## 1. The grand total, worked out by hand

I added the open amounts in `figures.csv` myself, band by band:

- **Not yet due (24 invoices):** 50.50 + 818.52 + 1,245.69 + 474.49 + 720.54 + 471.09 + 429.66 + 522.36 + 431.80 + 1,614.43 + 412.23 + 537.74 + 2,157.01 + 596.28 + 208.04 + 607.15 + 1,974.83 + 930.40 + 773.13 + 360.92 + 796.19 + 1,289.04 + 236.74 + 369.77 = **18,028.55**
- **1 to 30 days (11 invoices):** 129.15 + 2,852.39 + 341.14 + 495.46 + 1,487.44 + 3,037.99 + 941.00 + 187.61 + 202.72 + 2,245.74 + 521.27 = **12,441.91**
- **31 to 60 days (3 invoices):** 1,115.12 + 2,583.78 + 210.07 = **3,908.97**
- **61 to 90 days (1 invoice):** 1,414.76 = **1,414.76**
- **Over 90 days:** **0.00**
- **Disputed, own line (1 invoice):** **1,084.06**

Grand total by hand: 18,028.55 + 12,441.91 = 30,470.46; + 3,908.97 = 34,379.43; + 1,414.76 = 35,794.19; + 0.00 = 35,794.19; + 1,084.06 = **36,878.25**.

That equals the total in `figures.csv` (36,878.25) and the grand total in the sheet (`Summary!B11`, 36,878.25). The overdue total (1 to 90 days) is 12,441.91 + 3,908.97 + 1,414.76 = **17,765.64**.

**Payments reconciliation:** total payments 31,367.91 = applied 28,954.69 (34 matched payments 25,784.54 + Rosa's three decisions 50.49 + 281.05 + 1,395.69 + 1,442.92 = 28,954.69) + unallocated 2,413.22 (PAY-9037 495.46 + PAY-9039 792.45 + PAY-9040 152.91 + PAY-9041 640.00 + PAY-9042 212.40 + PAY-9036 overpayment 120.00). 28,954.69 + 2,413.22 = 31,367.91. ✓

## 2. One age worked out by hand, and the rule for the rest

- **Oldest invoice: INV-4141**, Harbourline Hotels Group, due **22 August 2026**.
- From 22 August to 2 November 2026: 9 days left in August (23 to 31) + 30 days in September + 31 days in October + 2 days in November = **72 days overdue**. 72 falls in **61 to 90 days**, which is what `figures.csv` shows.
- **The rule for the rest:** days overdue = 2 November 2026 minus the due date, or 0 if the due date has not passed. Age bands: not yet due (0 days), 1-30, 31-60, 61-90, over 90. A disputed invoice is shown as `disputed` on its own line, never in a band. This is the rule the step's prompt gave, and I checked the first and last rows of `figures.csv` against it: INV-4141 (due 22 Aug → 72, 61-90) and INV-4286 (due 29 Nov → 0, not yet due). ✓

## 3. The payments really were applied

- **Matched payment example:** PAY-9020 (Golden Crust Bakery, 259.83) paid **INV-4240**. INV-4240 does **not** appear in `figures.csv` (it is paid in full). ✓
- **Rosa's decision example:** **INV-4197** (Westgate College Catering, 1,395.69) was cleared by PAY-9038. INV-4197 does **not** appear in `figures.csv`. ✓ (INV-4256, 1,442.92, Rosa's other instruction and part of PAY-9038, is also absent; INV-4242, 281.05, is absent after PAY-9036's 281.05 was applied.)
- **Held payments stayed out:** PAY-9037 (Riverside Deli, 495.46) was held, so INV-4220 (495.46) **is** still open in `figures.csv` at 17 days overdue, 1-30 band. ✓
- **Part payment:** PAY-9035 (50.49) reduced **INV-4247** from 100.99 to **50.50**, which is still open in `figures.csv` (not yet due). ✓

## 4. The disputed invoice is on its own line

INV-4199 (Brickyard Bistro) appears in `figures.csv` with **1,084.06**, days overdue 33, and age_band **disputed**. It is **not** included in the 31-60 band: that band is 1,115.12 + 2,583.78 + 210.07 = 3,908.97 with only the three non-disputed invoices. It is also excluded from the overdue total 17,765.64. ✓

## 5. The sheet uses formulas

I opened `aged-receivables.xlsx` and checked the Summary tab. The cells hold formulas, not typed numbers:

- `Summary!B11` (grand total): `=SUM(B5:B10)` → **36,878.25**
- Band totals B5:B10: `=SUMIF(Invoices!$H$2:$H$41,"<band>",Invoices!$F$2:$F$41)` for each band and for `disputed` → 18,028.55 / 12,441.91 / 3,908.97 / 1,414.76 / 0.00 / 1,084.06
- `Summary!B12` (overdue total): `=SUM(B6:B9)` → **17,765.64**
- Customer totals: `=SUMIF(Invoices!$C$2:$C$41,A15,Invoices!$F$2:$F$41)`; oldest days overdue: `=SUMPRODUCT(MAX((Invoices!$C$2:$C$41=A15)*(Invoices!$G$2:$G$41)))`
- Total (check) row 34: `=SUM(B15:B33)` → **36,878.25**, the same as `Summary!B11`

After a full recalculation in Excel, B5:B12 and B34 had exactly the values above. The Invoices tab has a filter on A1:H41 and is sorted by days overdue, oldest first (INV-4141, 72 days, at top; INV-4286, 0 days, at bottom). ✓

## 6. All three deliverables agree

| Figure | Sheet (`aged-receivables.xlsx`) | Memo (`overdue-memo.docx`) | Slides (`monday-slides.pptx`) |
| --- | --- | --- | --- |
| Total still open | 36,878.25 (`Summary!B11`) | 36,878.25 | 36,878.25 (slide 2) |
| Overdue (1 to 90 days) | 17,765.64 (`Summary!B12`) | 17,765.64 | 17,765.64 (slide 2 and slide 3) |
| Not yet due | 18,028.55 (`Summary!B5`) | 18,028.55 | 18,028.55 (slide 2 and slide 3 bar) |
| 1 to 30 days | 12,441.91 (`Summary!B6`) | 12,441.91 | 12,441.91 (slide 3 bar) |
| 31 to 60 days | 3,908.97 (`Summary!B7`) | 3,908.97 | 3,908.97 (slide 3 bar) |
| 61 to 90 days | 1,414.76 (`Summary!B8`) | 1,414.76 | 1,414.76 (slide 3 bar) |
| Over 90 days | 0.00 (`Summary!B9`) | not mentioned (nil) | 0.00 (slide 3 bar) |
| Disputed, own line | 1,084.06 (`Summary!B10`) | 1,084.06 | 1,084.06 (slide 2 and slide 3 note) |
| Five largest balances | Summary rows 15-19 | — | 10,211.79; 6,484.91; 4,699.53; 2,417.84; 2,157.01 (slide 4) |

No rounded figures: the slides show values to two decimal places, e.g. 36,878.25 and 18,028.55, never "36.9k". The bar chart data labels are set to `#,##0.00` with no rounding. ✓

## 7. All three are private; copies match

- On the opencode route there are no Claude cloud artifacts or Share links. All deliverables are local files in `step-04-three-deliverables/work/claude/`: nothing was shared, sent to anyone, or uploaded anywhere. Only I can open the files on this computer. ✓
- The saved files are the final versions themselves (no separate stale copies), so each copy shows the same totals as the sheet and memo includes the decisions-at-the-top change. ✓

## 8. Policy claims in the memo are right

Every policy section the memo cites, with the sentence it relies on:

| Section cited | Policy sentence relied on | Checked |
| --- | --- | --- |
| 4.1 | "An account is placed on hold when either: any invoice is more than 60 days overdue, or the balance is more than 10 percent over the credit limit." | Yes — INV-4141 is 72 days overdue; Harbourline balance 10,211.79 is within its 25,000 limit. |
| 4.3 | "The Credit Controller proposes a hold. The Finance Manager approves it. For a customer whose limit is above 10,000, the Owner is told the same day." | Yes — Harbourline's limit is 25,000. |
| 5.1 | Table: 21 second reminder; 35 phone call to accounts contact; 45 final notice signed by Finance Manager; 60 account placed on hold (Finance Manager). | Yes — 72, 58, 38 and 37 days checked against the table. |
| 5.2 | "A reminder is never sent for an invoice that has been paid, credited or disputed." | Yes — relied on for disputed INV-4199. |
| 6.2 | "Reminders stop for a disputed invoice until the dispute is settled. Other invoices on the same account are still chased." | Yes — relied on for disputed INV-4199. |

I opened the policy and read each of these sentences at the section cited. All match. The memo cites nothing that is not in the policy, and makes no recommendation beyond sections 4, 5 and 6.2. ✓

## Corrections made

None. The figures matched the expected answer key on the first run (total still open 36,878.25; overdue 17,765.64; unallocated 2,413.22), and all three deliverables show the same figures.
