# Step 06 fact-check — every figure and claim in `work/bank-summary.md`

The report date is Monday 2 November 2026. All figures were traced to the named source and confirmed by me on 29 December 2026.

| # | Figure or claim in `bank-summary.md` | Where it comes from | Confirmed by me |
| --- | --- | --- | --- |
| 1 | Report date: Monday 2 November 2026 | `step-06-second-opinion/README.md`, Facts for this step; all ages in `figures.csv` are counted to this date | Yes |
| 2 | Total still open: **36,878.25** | `step-04-three-deliverables/work/claude/figures.csv`, sum of `amount_open` over all 40 rows; same as `aged-receivables.xlsx` `Summary!B11` | Yes — added the 40 values: 36,878.25 |
| 3 | **40** open invoices | `figures.csv`, row count (rows 2–41) | Yes |
| 4 | Not yet due: **18,028.55** | `figures.csv`, `age_band = not yet due` (24 rows) | Yes |
| 5 | 1 to 30 days overdue: **12,441.91** | `figures.csv`, `age_band = 1-30` (11 rows) | Yes |
| 6 | 31 to 60 days overdue: **3,908.97** | `figures.csv`, `age_band = 31-60` (3 rows: INV-4161, INV-4193, INV-4196) | Yes |
| 7 | 61 to 90 days overdue: **1,414.76** | `figures.csv`, `age_band = 61-90` (1 row: INV-4141) | Yes |
| 8 | Over 90 days overdue: **0.00** | `figures.csv`, `age_band = over 90` (0 rows) | Yes |
| 9 | Disputed — shown separately: **1,084.06** | `figures.csv`, `age_band = disputed` (1 row: INV-4199, Brickyard Bistro) | Yes |
| 10 | Table reconciles to **Total still open 36,878.25** | Sum of lines 4–9: 18,028.55 + 12,441.91 + 3,908.97 + 1,414.76 + 0.00 + 1,084.06 = 36,878.25 | Yes |
| 11 | **Overdue total (1 to 90 days): 17,765.64** | `figures.csv`, sum of `amount_open` for bands 1-30, 31-60 and 61-90 (12,441.91 + 3,908.97 + 1,414.76); excludes disputed | Yes — added the three bands: 17,765.64 |
| 12 | Disputed invoice is **INV-4199, Brickyard Bistro, 1,084.06** | `figures.csv`, row INV-4199 (`customer_name` Brickyard Bistro, `amount_open` 1,084.06, `age_band` disputed) | Yes |
| 13 | Disputed amount is not included in the age bands or overdue total | Checked against the band sums in lines 4–11: the disputed row is its own band and is absent from the 1–90 total | Yes |
| 14 | Reminders are paused while the dispute is open | `copperleaf/policies/credit-and-collections-policy.md` section 6.2: "Reminders stop for a disputed invoice until the dispute is settled." | Yes — read section 6.2 |
| 15 | Largest customer balance: **Harbourline Hotels Group, 10,211.79** | `figures.csv`, sum of `amount_open` for `customer_id = C001` (INV-4141 1,414.76 + INV-4161 1,115.12 + INV-4193 2,583.78 + INV-4207 2,852.39 + INV-4238 2,245.74); highest of all 19 customers | Yes — added the five invoices: 10,211.79 |
| 16 | Harbourline credit limit: **25,000.00** | `copperleaf/customers.csv`, row `C001`, `credit_limit` = 25000 | Yes |
| 17 | **40.85%** of its credit limit | Derived: 10,211.79 / 25,000.00 = 0.4084716 = 40.84716%, which rounds to 40.85% to two decimals | Yes — divided: 40.84716%, rounded to 40.85% |
| 18 | The balance is **within** the credit limit | Derived: 10,211.79 is less than 25,000.00 | Yes |
| 19 | Policy sections 4 and 5 cover holds and reminders | Policy headings: "## 4. Credit holds" and "## 5. Reminder schedule" | Yes |
| 20 | Reminder at **7 days: friendly reminder** | Policy section 5.1 table, row "7 | Friendly reminder email | Credit Controller" | Yes |
| 21 | Reminder at **21 days: second reminder with a statement of the account** | Policy section 5.1 table, row "21 | Second reminder, with a statement of the account | Credit Controller" | Yes |
| 22 | Reminder at **35 days: phone call to the customer's accounts contact** | Policy section 5.1 table, row "35 | Phone call to the customer's accounts contact | Credit Controller" | Yes |
| 23 | Reminder at **45 days: final notice signed by the Finance Manager** | Policy section 5.1 table, row "45 | Final notice, signed by the Finance Manager | Finance Manager"; section 11 table row "Final notice (45 days)" | Yes |
| 24 | **60 days: account placed on hold** | Policy section 5.1 table, row "60 | Account placed on hold (section 4) | Finance Manager" | Yes |
| 25 | Schedule is counted **in days after the due date** | Policy section 5.1 opening sentence: "Overdue invoices are chased on this schedule, counted in days after the due date" | Yes |
| 26 | Hold when **any invoice is more than 60 days overdue** | Policy section 4.1 first bullet: "any invoice is more than 60 days overdue" | Yes |
| 27 | Hold when **balance is more than 10% over the credit limit** | Policy section 4.1 second bullet: "the balance is more than 10 percent over the credit limit" | Yes |
| 28 | While on hold, **no new orders are delivered on credit** | Policy section 4.2: "While an account is on hold, no new orders are delivered on credit." | Yes |
| 29 | **Credit Controller proposes** a hold and **Finance Manager approves** it | Policy section 4.3: "The Credit Controller proposes a hold. The Finance Manager approves it." | Yes |
| 30 | For a customer whose limit is above 10,000, the **Owner is told the same day** | Policy section 4.3: "For a customer whose limit is above 10,000, the Owner is told the same day." | Yes |
| 31 | No reminder for an invoice that has been **paid, credited or disputed** | Policy section 5.2: "A reminder is never sent for an invoice that has been paid, credited or disputed." | Yes |
| 32 | Reminders stop for a **disputed invoice until the dispute is settled** | Policy section 6.2: "Reminders stop for a disputed invoice until the dispute is settled." | Yes |
| 33 | No tool sends reminders automatically; **a person reads and sends every customer message** | Policy section 5.3: "No reminder may be sent by any tool automatically. A person reads and sends every customer message." | Yes |
| 34 | **INV-4141, 1,414.76, 72 days overdue** | `figures.csv`, row INV-4141 (`amount_open` 1414.76, `days_overdue` 72, `age_band` 61-90) | Yes |
| 35 | **Hold trigger met** for Harbourline (INV-4141 is 72 days overdue, more than 60) | Policy section 4.1 (line 26) applied to `figures.csv` row INV-4141 (`days_overdue` 72) | Yes |
| 36 | Harbourline's limit is **above 10,000** | `customers.csv` row C001, `credit_limit` 25000 (line 16) | Yes |
| 37 | **INV-4161, 1,115.12, 58 days overdue** | `figures.csv`, row INV-4161 (`amount_open` 1115.12, `days_overdue` 58, `age_band` 31-60) | Yes |
| 38 | A **final notice is due** for INV-4141 and INV-4161, both past the 45-day step | Policy section 5.1 row 45 days applied to `days_overdue` 72 and 58 (both ≥ 45) | Yes |
| 39 | Final notice is **signed and sent by the Finance Manager** | Policy section 5.1 row 45 days ("Final notice, signed by the Finance Manager | Finance Manager"); section 11 table ("Final notice (45 days): Sign and send — Finance Manager") | Yes |
| 40 | Disputed **INV-4199, 1,084.06, 33 days past due** | `figures.csv`, row INV-4199 (`amount_open` 1084.06, `days_overdue` 33, `age_band` disputed) | Yes |
| 41 | Reminders paused for INV-4199 (dispute open) | Policy section 6.2 (line 32) applied to `figures.csv` row INV-4199 (`age_band` disputed) | Yes |
| 42 | Policy **version 4.0, effective 1 March 2026** | Policy header table: "Version | 4.0" and "Effective from | 1 March 2026" | Yes |
| 43 | Source files exist at the paths named | Checked in the repo: `step-04-three-deliverables/work/claude/figures.csv` (40 data rows), `copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md` | Yes |

**Nothing in `bank-summary.md` is untraced.** Every figure and every policy claim is on this list with a source that exists and matches.

**Checked by Noor-ul-ain001, 29 December 2026**
