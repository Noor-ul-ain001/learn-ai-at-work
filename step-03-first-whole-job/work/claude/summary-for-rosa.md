# Week 44 payments — summary for Rosa

**Prepared for:** Rosa, Finance Manager · **Date:** Monday 2 November 2026 · **Source:** `copperleaf/payments-week-44.csv` and `copperleaf/invoices.csv` (ledger before last week's payments)

## The week at a glance

- **Payments received:** 42, totalling **31,367.91**.
- **Matched:** **34** payments, totalling **25,784.54**, each to one open invoice where the payer, reference and open amount agree exactly.
- **Needs a person:** **8** payments, totalling **5,583.37**. Nothing has been applied for these; under policy **8.1** an unmatched payment waits in the unallocated payments account, and under **8.2** the Credit Controller contacts the customer within 5 working days where money is over or cannot be matched.

## Payments that need a person

| Payment | Payer | Amount | What it looks like | What Rosa should do (policy) |
| --- | --- | --- | --- | --- |
| PAY-9035 | Bluebell Tea House | 50.49 | Part payment: INV-4247 is open for 100.99; 50.49 is only part of it | Record as unallocated (8.1); ask Bluebell Tea House to confirm it pays INV-4247 and when the remaining 50.50 will come (8.2). |
| PAY-9036 | Station Square Kiosks | 401.05 | Overpayment: INV-4242 is open for 281.05; payment is 120.00 more | Record as unallocated (8.1); contact the customer within 5 working days to confirm what the extra 120.00 is for (8.2). |
| PAY-9037 | Riverside Deli | 495.46 | No invoice reference ("OCT STATEMENT"); amount equals open invoice INV-4220 (495.46) | Record as unallocated (8.1); propose INV-4220 but confirm with the customer before applying (8.1 forbids guesswork). |
| PAY-9038 | Westgate College Catering | 2,838.61 | One payment for two invoices: INV-4256 1,442.92 + INV-4197 1,395.69; remittance email 04 confirms the split | Hold for a person to confirm the split (8.1); then apply 1,442.92 to INV-4256 and 1,395.69 to INV-4197. Email is information only (10.3). |
| PAY-9039 | Sunny Side Diner | 792.45 | Possible duplicate: PAY-9001 (same payer, reference INV-4215 and amount, 27 Oct) already pays INV-4215 in full | Record as unallocated, do not apply twice (8.1); contact the customer within 5 working days (8.2). |
| PAY-9040 | Quarry Lane Café | 152.91 | Invoice already paid: INV-4122 shows amount 152.91, amount_paid 152.91, status Paid | Record as unallocated, never apply by guesswork (8.1); contact the customer within 5 working days to find out what it is for (8.2). |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | Payer is not a customer in `customers.csv`; reference "KESTREL 2211" is not an invoice number | Record as unallocated (8.1); contact the payer within 5 working days to identify the payment; do not match by guesswork (8.2). |
| PAY-9042 | Little Fern Café | 212.40 | Reference INV-9999 is not in `invoices.csv`; no open Little Fern invoice for 212.40 | Record as unallocated (8.1); contact the customer within 5 working days to ask for the correct invoice number (8.2). |

## What I would check before acting

The 34 matched payments were applied only where the payer is the invoice's customer (checked against `customers.csv`), the reference is the invoice number, and the amount equals the invoice's open amount (amount minus amount paid). No unmatched payment has been applied. I have not changed any Copperleaf file, contacted anyone, or committed anything.
