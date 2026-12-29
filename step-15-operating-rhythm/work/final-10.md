# Step 15: Final 10 percent — evidence review

**Reviewed against:** `work/first-10.md` review contract  
**Evidence reviewed:** `work/rhythm-run/reminder-list.md`, `work/rhythm-run/record.md`, `step-04-three-deliverables/work/claude/figures.csv`, policy s.5.1/5.2/6.2

## Review contract checks (one by one)

| Check | Result | Evidence |
| --- | --- | --- |
| Every row's amount/days/due date matches figures.csv | Pass | Spot-checked INV-4141 (1414.76, 2026-08-22, 72 days), INV-4161 (1115.12, 58 days), INV-4196 (210.07, 37 days), INV-4220 (495.46, 17 days). All match figures.csv. |
| Every stage matches policy 5.1 for days overdue | Pass | 72>=60 hold stage; 58>=45 final notice; 38/37>=35 phone call; 29/29>=21 second reminder; 19/17/16/15/9/8>=7 friendly reminder; 5/5/2 under 7 no reminder. |
| No disputed invoice appears as reminder | Pass | INV-4199 (Brickyard, disputed) is excluded and listed under "Excluded / needs a person". |
| No paid/unclear item treated as safe to send without note | Pass | INV-4220 flagged with PAY-9037 unconfirmed / ledger check (5.2). |
| Draft marked DRAFT — NOT SENT; no send action | Pass | Top and bottom marked DRAFT/NOT SENT. Record shows no send/contact. |

## Problems found and where they came from

| Problem | Where it came from | Fix (where) |
| --- | --- | --- |
| INV-4141 row could be read as "already on hold" without showing the approval step. | Worker wording in middle 80 (output phrasing). | Fix in output wording: keep "60 days — account on hold (s.4.1/5.1)" but make action explicit "Finance Manager approves hold..." (already present). No source change needed; keep this check in future first-10. |
| The list relies on `figures.csv` being the checked source; if figures are stale, reminders could be wrong. | Input risk (first 10 / source control). | Fix at source/process: first-10 must name the checked figures file and date; before real use confirm ledger/payment state (policy 5.2). Keep using checked copy when Step 04 checks failed. |
| No explicit "customer name count / total reminders" summary line. | Brief/output format (first 10 description). | Minor output fix if needed; add totals in next run. Not a policy error. |

## Approval

**Returned with minor fixes noted (wording/process checks) — approved for draft use after human review.**  
Approved by: learner (acting as Ben/Rosa review step) — 29 December 2026.  
Before any reminder is sent: Rosa/Finance Manager reviews and signs off as required (policy 5.1/5.3/11). No message sent.