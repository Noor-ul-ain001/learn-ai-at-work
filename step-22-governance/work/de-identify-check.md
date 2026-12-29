# De-identify check

**Source:** `copperleaf/customers.csv` (unchanged)  
**Output:** `work/de-identified/customers-for-analysis.csv`

## What was removed and why (policy 10.2)

| Column removed | Why |
| --- | --- |
| `name` | Customer name is identifying business/contact context; not needed for payment-behaviour analysis. Minimised under 10.2. |
| `contact_role` | Personal/role detail not needed for analysis; keep minimum data. |
| `contact_email` | Contact detail/confidential; policy 10.1 says contact names/phone numbers/bank details confidential. Email must be removed/replaced before sharing unless approved tool/need (10.2). |

## What was kept
- `customer_id` (pseudonym key), `type`, `credit_limit`, `payment_terms_days`, `account_status` — enough for aggregate/payment-behaviour analysis.

## Can analysis still be done with customer_id alone?
Yes. Analysis of overdue patterns, limits, terms, and status can use `customer_id` as the key. Real names/emails are not needed. If a specific customer must be contacted later, Rosa/Ben map `customer_id` back using the original approved source.

## Check
- Opened output file: no names, no email addresses, no bank details. Original `copperleaf/customers.csv` unchanged.