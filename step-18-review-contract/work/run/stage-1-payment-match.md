# Stage 1 — Payment match (draft)

**Report date:** Monday 2 November 2026  
**Sources:** `copperleaf/payments-week-44.csv`, `copperleaf/invoices.csv`, `copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md` (s.8.1, 8.2), `step-09-month-end-setup/work/month-end/corrections.csv` / Rosa decisions.  
**Policy:** v4.0. No payment applied by guesswork.

| payment_id | date_received | payer_name | amount | reference | result | invoice_no(s) | reason | source |
| --- | --- | --- | ---: | --- | --- | --- | --- | --- |
| PAY-9020 | 2026-10-26 | Golden Crust Bakery | 259.83 | INV-4240 | matched | INV-4240 | Payer+reference+amount match one open invoice (259.83). | payments-week-44.csv; invoices.csv |
| PAY-9023 | 2026-10-26 | Driftwood Beach Café | 186.25 | INV-4227 | matched | INV-4227 | Exact match. | payments; invoices |
| PAY-9024 | 2026-10-26 | Quarry Lane Café | 174.97 | INV-4239 | matched | INV-4239 | Exact match. | payments; invoices |
| PAY-9028 | 2026-10-26 | Brickyard Bistro | 1318.72 | INV-4264 | matched | INV-4264 | Exact match. | payments; invoices |
| PAY-9034 | 2026-10-26 | Riverside Deli | 221.09 | INV-4181 | matched | INV-4181 | Exact match. | payments; invoices |
| PAY-9040 | 2026-10-26 | Quarry Lane Café | 152.91 | INV-4122 | needs person | INV-4122 | Reference matches INV-4122 but invoice is Paid (0.00 open). Do not guess/duplicate apply (s.8.2). | payments; invoices |
| PAY-9001 | 2026-10-27 | Sunny Side Diner | 792.45 | INV-4215 | matched | INV-4215 | Exact match. | payments; invoices |
| PAY-9002 | 2026-10-27 | Bluebell Tea House | 401.77 | INV-4258 | matched | INV-4258 | Exact match. | payments; invoices |
| PAY-9003 | 2026-10-27 | Peppercorn Noodle Bar | 520.91 | INV-4216 | matched | INV-4216 | Exact match. | payments; invoices |
| PAY-9004 | 2026-10-27 | Greenway Office Cafés | 1637.58 | INV-4255 | matched | INV-4255 | Exact match. | payments; invoices |
| PAY-9006 | 2026-10-27 | Corner Cup Coffee Co. | 467.51 | INV-4260 | matched | INV-4260 | Exact match. | payments; invoices |
| PAY-9008 | 2026-10-27 | Lakeview Conference Centre | 1075.65 | INV-4252 | matched | INV-4252 | Exact match. | payments; invoices |
| PAY-9014 | 2026-10-27 | Peppercorn Noodle Bar | 852.14 | INV-4243 | matched | INV-4243 | Exact match. | payments; invoices |
| PAY-9021 | 2026-10-27 | Olive & Thyme Kitchen | 1224.34 | INV-4257 | matched | INV-4257 | Exact match. | payments; invoices |
| PAY-9022 | 2026-10-27 | Brickyard Bistro | 1271.27 | INV-4200 | matched | INV-4200 | Exact match. | payments; invoices |
| PAY-9027 | 2026-10-27 | Ember Grill House | 1467.27 | INV-4187 | matched | INV-4187 | Exact match. | payments; invoices |
| PAY-9029 | 2026-10-27 | Golden Crust Bakery | 615.76 | INV-4244 | matched | INV-4244 | Exact match. | payments; invoices |
| PAY-9030 | 2026-10-27 | Hilltop Golf Club | 734.17 | INV-4254 | matched | INV-4254 | Exact match. | payments; invoices |
| PAY-9032 | 2026-10-27 | Little Fern Café | 156.56 | INV-4228 | matched | INV-4228 | Exact match. | payments; invoices |
| PAY-9035 | 2026-10-27 | Bluebell Tea House | 50.49 | INV-4247 | matched (confirmed part) | INV-4247 | Rosa confirmed: apply 50.49 to INV-4247; 50.50 remains open (s.8.1). | corrections/Rosa decision |
| PAY-9041 | 2026-10-27 | KESTREL EVENTS LTD | 640.00 | KESTREL 2211 | needs person | — | Unknown payer/reference; no open invoice match. Hold unallocated (s.8.2). | payments; invoices |
| PAY-9007 | 2026-10-28 | Station Square Kiosks | 270.69 | INV-4235 | matched | INV-4235 | Exact match. | payments; invoices |
| PAY-9013 | 2026-10-28 | Riverside Deli | 186.43 | INV-4210 | matched | INV-4210 | Exact match. | payments; invoices |
| PAY-9015 | 2026-10-28 | Quarry Lane Café | 218.28 | INV-4232 | matched | INV-4232 | Exact match. | payments; invoices |
| PAY-9025 | 2026-10-28 | Greenway Office Cafés | 773.06 | INV-4236 | matched | INV-4236 | Exact match. | payments; invoices |
| PAY-9036 | 2026-10-28 | Station Square Kiosks | 401.05 | INV-4242 | matched (confirmed split) | INV-4242 | Rosa confirmed: apply 281.05 to INV-4242; hold 120.00 unallocated (s.8.1). | corrections/Rosa decision |
| PAY-9037 | 2026-10-28 | Riverside Deli | 495.46 | OCT STATEMENT | needs person | — | Reference "OCT STATEMENT" does not identify one open invoice; hold unallocated until confirmed (s.8.1/8.2). | payments; invoices |
| PAY-9005 | 2026-10-29 | Tall Pines Lodge | 1678.28 | INV-4259 | matched | INV-4259 | Exact match. | payments; invoices |
| PAY-9010 | 2026-10-29 | Maple Court Care Home | 1536.39 | INV-4226 | matched | INV-4226 | Exact match. | payments; invoices |
| PAY-9011 | 2026-10-29 | Northfield Canteen Services | 1946.95 | INV-4248 | matched | INV-4248 | Exact match. | payments; invoices |
| PAY-9012 | 2026-10-29 | Tall Pines Lodge | 941.76 | INV-4253 | matched | INV-4253 | Exact match. | payments; invoices |
| PAY-9016 | 2026-10-29 | Station Square Kiosks | 511.09 | INV-4118 | matched | INV-4118 | Exact match. | payments; invoices |
| PAY-9019 | 2026-10-29 | Sunny Side Diner | 765.27 | INV-4246 | matched | INV-4246 | Exact match. | payments; invoices |
| PAY-9031 | 2026-10-29 | Hilltop Golf Club | 566.42 | INV-4230 | matched | INV-4230 | Exact match. | payments; invoices |
| PAY-9033 | 2026-10-29 | Mango Street Eatery | 542.52 | INV-4267 | matched | INV-4267 | Exact match. | payments; invoices |
| PAY-9038 | 2026-10-29 | Westgate College Catering | 2838.61 | INV-4256 INV-4197 | matched (confirmed split) | INV-4197, INV-4256 | Rosa/remittance confirmed: 1,395.69 to INV-4197 + 1,442.92 to INV-4256 = 2,838.61 (s.8.1). | corrections/remittance |
| PAY-9042 | 2026-10-29 | Little Fern Café | 212.40 | INV-9999 | needs person | — | Reference INV-9999 not found in invoices. Hold unallocated (s.8.2). | payments; invoices |
| PAY-9009 | 2026-10-30 | Hilltop Golf Club | 881.14 | INV-4241 | matched | INV-4241 | Exact match. | payments; invoices |
| PAY-9017 | 2026-10-30 | Driftwood Beach Café | 469.86 | INV-4229 | matched | INV-4229 | Exact match. | payments; invoices |
| PAY-9018 | 2026-10-30 | Seven Bridges Hostel | 696.54 | INV-4249 | matched | INV-4249 | Exact match. | payments; invoices |
| PAY-9026 | 2026-10-30 | Morning Tide Coffee | 421.62 | INV-4263 | matched | INV-4263 | Exact match. | payments; invoices |
| PAY-9039 | 2026-10-30 | Sunny Side Diner | 792.45 | INV-4215 | needs person | INV-4215 | Same payer/ref/amount as PAY-9001 for INV-4215; possible duplicate. Do not double-apply (s.8.2). Hold unallocated until confirmed. | payments; invoices |

**STOP for check:** 35 matched/confirmed rows (including splits/part payments), 5 needs-person rows (PAY-9040, 9041, 9037, 9042, 9039), plus 120.00 remainder unallocated from PAY-9036. No guessed matches.