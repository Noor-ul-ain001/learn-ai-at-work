# Case file — Receivables Worker (SSoR)

**Purpose:** Read this first on every run. It shows the latest known state with date, not the truth now. Update only with evidence and named confirmation.

## Last updated
- 2026-12-29 (Step 21 setup)

## Open / unresolved items

| Case | Status | Latest known (with date) | Evidence/source | Next owner | Next action |
| --- | --- | --- | --- | --- | --- |
| PAY-9037 (Riverside Deli, 495.46, 2026-10-28, ref "OCT STATEMENT") | Confirmed match pending ledger application | Rosa confirmed 2026-11-02: apply 495.46 to INV-4220. | `step-09-month-end-setup/work/month-end/corrections.csv`; `step-04-three-deliverables/start/rosas-decisions.md` | Ben/Rosa | Apply only after normal confirmation record; keep evidence. |
| PAY-9039 (Sunny Side Diner, 792.45, 2026-10-30, INV-4215) | Unallocated / possible duplicate | 2026-11-02: same payer/ref/amount as PAY-9001 for INV-4215 (already paid). Hold unallocated; do not double-apply. | payments-week-44; invoices; Step 17/18 run | Ben | Confirm with customer/bank trace before any action. |
| PAY-9040 (Quarry Lane Café, 152.91, 2026-10-26, INV-4122) | Unallocated / already-paid invoice reference | 2026-11-02: INV-4122 is Paid. Do not apply. | payments-week-44; invoices | Ben | Contact customer to clarify what payment was for (policy 8.2). |
| PAY-9041 (KESTREL EVENTS LTD, 640.00, 2026-10-27, KESTREL 2211) | Unallocated / unknown payer | 2026-11-02: no open invoice match. | payments-week-44 | Ben | Contact payer/remitter within 5 working days (8.2). |
| PAY-9042 (Little Fern Café, 212.40, 2026-10-29, INV-9999) | Unallocated / reference not found | 2026-11-02: INV-9999 not in invoices. | payments-week-44; invoices | Ben | Contact customer; hold unallocated (8.2). |
| PAY-9036 remainder (Station Square Kiosks, 120.00) | Unallocated remainder | 2026-11-02: 281.05 applied to INV-4242 by Rosa confirmation; 120.00 remains unallocated. | Rosa decisions; Step 9 correction context | Ben/Rosa | Do not refund without verification; follow policy 8.3/9.1-9.4. |
| INV-4199 (Brickyard Bistro, 1,084.06) | Disputed | 2026-10-02 dispute raised; reminder paused until settled. | `copperleaf/emails/02-brickyard-dispute.md`; policy 6.1-6.3 | Ben/Rosa | Investigate; credit note only with approval. No reminder. |
| INV-4141 (Harbourline Hotels Group, 1,414.76, 72 days overdue) | Hold trigger met | 2026-11-02: >60 days overdue; balance 10,211.79 within 25,000 limit. | figures.csv; policy 4.1 | Rosa (Amira told same day) | Propose hold; do not place hold without approval. |

## Notes
- This file is not the live ledger. Always check current source files before acting.
- Never write bank details here. Keep only references/IDs needed for the case.