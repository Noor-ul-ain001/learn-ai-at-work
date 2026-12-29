# October month-end receivables report (draft)

- **Run date:** 2026-11-02 (Monday 2 November 2026)
- **Prepared by:** `step-09-month-end-setup/work/month-end/build_report.py` (Copperleaf month-end setup)
- **Policy:** Credit and Collections Policy, Version 4.0 (effective 1 March 2026)
- **Inputs used:**
  - `copperleaf/invoices.csv`
  - `copperleaf/payments-week-44.csv`
  - `copperleaf/customers.csv`
  - `copperleaf/policies/credit-and-collections-policy.md`
  - `step-09-month-end-setup/work/month-end/corrections.csv`
- **Rule:** apply a payment only when payer, reference and amount match one open invoice exactly, or when `corrections.csv` confirms it (policy 8.1). No payment applied by guesswork. Draft only; nothing sent.

## Summary

- **Total open (all money still owed, including disputed):** 36382.79
- **Disputed total (shown separately, not aged):** 1084.06
- **Unallocated payments total:** 1917.76

## Totals by age band (non-disputed open invoices)

| Age band | Total |
| --- | ---: |
| not yet due | 18028.55 |
| 1-30 | 11946.45 |
| 31-60 | 3908.97 |
| 61-90 | 1414.76 |
| over 90 | 0.00 |
| **Overdue total (1-90+ days, non-disputed)** | **17270.18** |
| **Disputed (separate)** | **1084.06** |
| **Grand total open** | **36382.79** |

## Unallocated payments (held; not applied by guesswork)

| Payment | Date | Payer | Amount | Reference | Unallocated amount | Reason |
| --- | --- | --- | ---: | --- | ---: | --- |
| PAY-9036 | 2026-10-28 | Station Square Kiosks | 401.05 | INV-4242 | 120.00 | Confirmed part payment remainder held as unallocated (policy 8.1) |
| PAY-9040 | 2026-10-26 | Quarry Lane Café | 152.91 | INV-4122 | 152.91 | Invoice INV-4122 is Paid, not Open |
| PAY-9041 | 2026-10-27 | KESTREL EVENTS LTD | 640.00 | KESTREL 2211 | 640.00 | Reference does not match one open invoice (KESTREL 2211) |
| PAY-9042 | 2026-10-29 | Little Fern Café | 212.40 | INV-9999 | 212.40 | Reference does not match one open invoice (INV-9999) |
| PAY-9039 | 2026-10-30 | Sunny Side Diner | 792.45 | INV-4215 | 792.45 | Amount does not exactly match open amount (0.00) |
| **Total** | | | | | **1917.76** | |

## Five largest customer balances (against credit limit)

| Customer | Balance | Credit limit | % of limit | Within limit? |
| --- | ---: | ---: | ---: | --- |
| Harbourline Hotels Group (C001) | 10211.79 | 25000.00 | 40.85% | Yes |
| The Lantern Room (C015) | 6484.91 | 7000.00 | 92.64% | Yes |
| Westgate College Catering (C019) | 4699.53 | 15000.00 | 31.33% | Yes |
| Maple Court Care Home (C024) | 2417.84 | 7000.00 | 34.54% | Yes |
| Saltmarsh Inn (C007) | 2157.01 | 10000.00 | 21.57% | Yes |

## Accounts meeting hold rule (policy 4.1)

| Customer | Balance | Credit limit | Reason |
| --- | ---: | ---: | --- |
| Harbourline Hotels Group (C001) | 10211.79 | 25000.00 | invoice INV-4141 is 72 days overdue (>60) |

## Invoices at 45-day final-notice stage (policy 5.1)

| Invoice | Customer | Due date | Days overdue | Amount open |
| --- | --- | --- | ---: | ---: |
| INV-4141 | Harbourline Hotels Group (C001) | 2026-08-22 | 72 | 1414.76 |
| INV-4161 | Harbourline Hotels Group (C001) | 2026-09-05 | 58 | 1115.12 |

## Needs a person

- Review every unallocated payment before any action (policy 8.1/8.2).
- Hold/credit decisions need Finance Manager approval (policy 4.3, 11). Final notices must be signed by the Finance Manager (policy 5.1/11).
- Disputed invoices need dispute handling; no reminder (policy 6.2).
- This is a draft report. Nothing was sent.

