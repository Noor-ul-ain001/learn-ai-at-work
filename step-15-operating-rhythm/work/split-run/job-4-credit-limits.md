# Split run — Job 4: Check every customer against their credit limit

**Draft. Simulated first-wave run (local). No message sent.**

**Sources:** `copperleaf/customers.csv`, `copperleaf/invoices.csv` (open/disputed balances = amount - amount_paid). Note: this is a raw balance check from invoice file; week-44 allocations/corrections may reduce some balances (draft check).

## Result

No customer is over their credit limit or more than 10% over limit based on current invoice-file open balances.

| Customer | Open balance | Credit limit | % of limit | Flag |
| --- | ---: | ---: | ---: | --- |
| Harbourline Hotels Group (C001) | 10,211.79 | 25,000.00 | 40.85% | Within limit (but hold rule met by overdue days — see Job 2/policy 4.1) |
| Westgate College Catering (C019) | 7,538.14 | 15,000.00 | 50.25% | Within |
| The Lantern Room (C015) | 6,484.91 | 7,000.00 | 92.64% | Within (close to limit) |
| Brickyard Bistro (C004) | 4,470.24 | 6,000.00 | 74.50% | Within (includes disputed INV-4199) |
| Maple Court Care Home (C024) | 3,954.23 | 7,000.00 | 56.49% | Within |
| Tall Pines Lodge (C012) | 2,620.04 | 9,000.00 | 29.11% | Within |
| Greenway Office Cafés (C029) | 2,410.64 | 9,000.00 | 26.78% | Within |
| Hilltop Golf Club (C021) | 2,181.73 | 6,000.00 | 36.36% | Within |
| Saltmarsh Inn (C007) | 2,157.01 | 10,000.00 | 21.57% | Within |
| Station Square Kiosks (C018) | 2,059.68 | 6,000.00 | 34.33% | Within |
| Olive & Thyme Kitchen (C006) | 1,997.47 | 8,000.00 | 24.97% | Within |
| Peppercorn Noodle Bar (C028) | 1,969.33 | 4,000.00 | 49.23% | Within |
| Morning Tide Coffee (C005) | 1,961.51 | 2,500.00 | 78.46% | Within (watch) |
| Northfield Canteen Services (C008) | 1,946.95 | 12,000.00 | 16.22% | Within |
| Ember Grill House (C017) | 1,938.36 | 8,000.00 | 24.23% | Within |
| Sunny Side Diner (C022) | 1,557.72 | 4,000.00 | 38.94% | Within |
| Riverside Deli (C010) | 1,551.95 | 3,000.00 | 51.73% | Within |
| Fig & Honey Patisserie (C025) | 1,316.03 | 3,000.00 | 43.87% | Within |
| Corner Cup Coffee Co. (C026) | 1,286.03 | 10,000.00 | 12.86% | Within |
| Lakeview Conference Centre (C027) | 1,075.65 | 12,000.00 | 8.96% | Within |
| Seven Bridges Hostel (C030) | 1,037.68 | 4,000.00 | 25.94% | Within |
| Golden Crust Bakery (C011) | 875.59 | 4,000.00 | 21.89% | Within |
| Driftwood Beach Café (C020) | 656.11 | 3,000.00 | 21.87% | Within |
| Quarry Lane Café (C014) | 601.29 | 2,000.00 | 30.06% | Within |
| Little Fern Café (C002) | 588.36 | 2,500.00 | 23.53% | Within |
| Mango Street Eatery (C013) | 542.52 | 5,000.00 | 10.85% | Within |
| Bluebell Tea House (C016) | 502.76 | 2,000.00 | 25.14% | Within |
| Pocket Espresso Bar (C009) | 339.22 | 1,500.00 | 22.61% | Within |

**Needs a person:** confirm with live ledger after Job 1 corrections applied. No account breached policy 4.1 limit trigger (>10% over limit) on this raw check.