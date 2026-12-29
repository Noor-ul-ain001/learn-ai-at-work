# Brief 01 — A question (total credit limits)

## Prompt I gave (modified)

> From `copperleaf/customers.csv`, what is the total of all customers' credit limits? Show the sum and list the customer count.

_Change recorded: I added "and list the customer count" so the total is easier to verify against the file._

## Result

- Source: `copperleaf/customers.csv` (30 customer rows).
- Credit limits summed (all customers): **198,500.00**.
- Customer count: **30**.

| Check | Value |
| --- | ---: |
| Sum of `credit_limit` | 198,500.00 |
| Customers counted | 30 |

## Check prompt

> Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?

**Check answer:** Used only `copperleaf/customers.csv`. The figure 198,500.00 comes from summing the `credit_limit` column in that file (30 rows). Nothing is a guess. No file was changed.

## My check

- I re-added the `credit_limit` column with Python/CSV sum: **198500**. ✅
- Opened source row sample: C001 Harbourline Hotels Group credit limit 25000 is present in `customers.csv`. ✅
