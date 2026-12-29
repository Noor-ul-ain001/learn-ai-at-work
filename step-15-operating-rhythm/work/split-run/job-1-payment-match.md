# Split run — Job 1: Match last week's payments to invoices

**Draft. Simulated first-wave run (local). No message sent.**

**Sources:** `copperleaf/payments-week-44.csv`, `copperleaf/invoices.csv`, `copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md` (s.8), `step-04-three-deliverables/start/rosas-decisions.md` (confirmed matches).

## Matched / confirmed

| Payment | Payer | Amount | Match | Action |
| --- | --- | ---: | --- | --- |
| PAY-9020..PAY-9034 (19 payments) | Various | (per file) | Exact payer+reference+amount match to one open invoice | Apply to named invoice (policy 8.1). |
| PAY-9035 | Bluebell Tea House | 50.49 | Confirmed by Rosa | Apply 50.49 to INV-4247; 50.50 remains open (part payment). |
| PAY-9036 | Station Square Kiosks | 401.05 | Confirmed by Rosa | Apply 281.05 to INV-4242; hold 120.00 unallocated (8.1). |
| PAY-9038 | Westgate College Catering | 2,838.61 | Confirmed by Rosa/remittance | Apply 1,395.69 to INV-4197 and 1,442.92 to INV-4256. |

## Needs a person / unallocated

| Payment | Payer | Amount | Reference | Reason |
| --- | --- | ---: | --- | --- |
| PAY-9037 | Riverside Deli | 495.46 | INV-4268 | No clear open-invoice match; hold unallocated until customer confirms (8.1/8.2). |
| PAY-9039 | The Lantern Room | 2,374.50 | (none) | Duplicate/unclear; confirm before applying (8.2). |
| PAY-9040 | Quarry Lane Café | 152.91 | INV-4122 | Invoice already paid/old; do not guess (8.2). |
| PAY-9041 | Unknown | 500.00 | (none) | Unknown payer/reference; unallocated until identified (8.2). |
| PAY-9042 | Morning Tide Coffee | 297.15 | (none) | No reference; hold unallocated (8.1). |
| PAY-9036 remainder | Station Square Kiosks | 120.00 | INV-4242 | Overpayment remainder unallocated (8.1). |

**No payments applied by guesswork.** Draft only.