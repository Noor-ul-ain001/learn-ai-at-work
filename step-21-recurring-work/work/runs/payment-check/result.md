# Unmatched payment check — run result

**Run:** Unmatched payment check (`work/jobs/unmatched-payment-check.md`)  
**Trigger:** New inbox file created: `work/inbox/payments-2026-11-03.csv`  
**Run type:** Simulated/manual (free route; no cloud file trigger)
**Status:** DRAFT internal note — not sent

## Input checked
- PAY-9043, 2026-11-03, Harbour Line Hotels, 1414.76, HARBOURLINE OCT, Bank transfer

## Case file / invoice check

| Payment | Payer/ref/amount | Best match evidence | Result | Action |
| --- | --- | --- | --- | --- |
| PAY-9043 | Harbour Line Hotels / HARBOURLINE OCT / 1414.76 | Possible match: INV-4141 (Harbourline Hotels Group, C001) is Open, amount open 1414.76, due 2026-08-22, 72 days overdue. Amount matches exactly. Payer name is similar but not identical ("Harbour Line Hotels" vs "Harbourline Hotels Group"). Reference is not an invoice number. | **Proposed match (needs confirmation) — NOT allocated** | Hold as unallocated/proposed until Ben confirms payer identity and intent (policy 8.1, 8.2). Do not apply by guess. |

## Why not allocated
- Name mismatch and non-invoice reference mean identity is plausible but not exact under 8.1.
- Policy 8.1: never apply to an invoice by guesswork. Policy 8.2: contact customer within 5 working days.

## Escalation
- **Ben:** confirm with Harbourline using known contact details (not from unknown message) whether PAY-9043 is for INV-4141. 
- **Rosa:** informed only if needed; no refund/bank change involved.

## Case-file write-back (latest known)
- 2026-11-03: PAY-9043 (Harbour Line Hotels, 1414.76, HARBOURLINE OCT) received; proposed match to INV-4141 pending confirmation; unallocated until confirmed. Evidence: inbox csv + invoices.csv + customers.csv. Owner Ben.