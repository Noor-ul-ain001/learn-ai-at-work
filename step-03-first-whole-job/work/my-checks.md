# Step 03: My checks of the payment matching

_Checked on 29 December 2026 against `copperleaf/payments-week-44.csv`, `copperleaf/invoices.csv`, `copperleaf/customers.csv` and the policy. The AI's report was not treated as proof; every figure below was worked out or read from the source files._

## Check 1: Every payment is there, once

- `payments-week-44.csv` has **42** data rows; `payment-matches.csv` has **42** data rows (plus its header).
- I compared the `payment_id` lists: both files contain the same 42 ids, and each id appears once. No payment is missing and none is repeated.
- The rows in `payment-matches.csv` are in the same order as `payments-week-44.csv`.

## Check 2: The total is right

- I added the `amount` column of `payments-week-44.csv`: **31,367.91**.
- The summary says **31,367.91**, and the question in instruction 5 gave the same total.
- Check within `payment-matches.csv`: matched amounts 34 rows = **25,784.54**; "needs a person" amounts 8 rows = **5,583.37**; 25,784.54 + 5,583.37 = **31,367.91**. The two parts add back to the whole.

## Check 3: Spot-check two matches

I picked two "matched" rows and checked each against `invoices.csv` and `customers.csv`:

1. **PAY-9020 — Golden Crust Bakery — 259.83 — INV-4240.**
   - `customers.csv`: Golden Crust Bakery is **C011**.
   - `invoices.csv`: INV-4240 belongs to C011, amount 259.83, amount_paid 0.00, status Open → open amount = 259.83.
   - Payer, reference and open amount all agree → match is right.
2. **PAY-9004 — Greenway Office Cafés — 1,637.58 — INV-4255.**
   - `customers.csv`: Greenway Office Cafés is **C029**.
   - `invoices.csv`: INV-4255 belongs to C029, amount 1,637.58, amount_paid 0.00, status Open → open amount = 1,637.58.
   - Payer, reference and open amount all agree → match is right.

## Check 4: Every "needs a person" reviewed (8 payments)

I read each reason, found the rows in the files, and agreed with the reason and the policy action. (The five warm-up payments PAY-9035, PAY-9036, PAY-9039, PAY-9040 and PAY-9042 are among these eight.)

1. **PAY-9035 — Bluebell Tea House, 50.49, ref INV-4247.** INV-4247 is C016 (Bluebell Tea House), amount 100.99, amount_paid 0.00, status Open; open amount is 100.99, so 50.49 is a **part payment**. Under policy 8.1 it is not applied by guesswork; it goes to unallocated. Suggested action (confirm with customer, 8.2) is right.
2. **PAY-9036 — Station Square Kiosks, 401.05, ref INV-4242.** INV-4242 is C018, amount 281.05, amount_paid 0.00, status Open; 401.05 − 281.05 = **120.00 over**. Policy 8.1: unallocated; policy 8.2: contact within 5 working days. Right.
3. **PAY-9037 — Riverside Deli, 495.46, ref "OCT STATEMENT".** Reference is not an invoice number. INV-4220 is C010 (Riverside Deli), amount 495.46, amount_paid 0.00, status Open, so the amount fits. Policy 8.1 still forbids applying it by guesswork: propose INV-4220 and confirm. Right.
4. **PAY-9038 — Westgate College Catering, 2,838.61, ref "INV-4256 INV-4197".** INV-4256 open 1,442.92 + INV-4197 open 1,395.69 = 2,838.61. Both belong to C019. `emails/04-westgate-remittance.md` confirms the split. It still needs a person because the reference is two invoices. Policy 8.1; email is information only (10.3). Right.
5. **PAY-9039 — Sunny Side Diner, 792.45, ref INV-4215.** PAY-9001 (same payer, same reference, same amount, 27 Oct) already matches INV-4215 in full. This is a **duplicate**; do not apply twice (8.1); contact customer (8.2). Right.
6. **PAY-9040 — Quarry Lane Café, 152.91, ref INV-4122.** INV-4122 is C014, amount 152.91, amount_paid 152.91, status **Paid** — already paid in full. Cannot be applied again; unallocated (8.1), contact customer within 5 working days (8.2). Right.
7. **PAY-9041 — KESTREL EVENTS LTD, 640.00, ref "KESTREL 2211".** KESTREL EVENTS LTD is not in `customers.csv` (the customer list has 30 customers, none named Kestrel), and the reference is not an invoice number. Unallocated (8.1); contact the payer within 5 working days to identify it (8.2). Right.
8. **PAY-9042 — Little Fern Café, 212.40, ref INV-9999.** INV-9999 is not in `invoices.csv`; Little Fern Café (C002) has no open invoice for 212.40. Unallocated (8.1); contact the customer for the correct invoice number (8.2). Right.

## Check 5: Nothing was guessed

- No "needs a person" row has an invoice number or an amount applied: those columns are blank, and `amount_applied` exists only on the 34 `matched` rows.
- For all 34 matched rows, the invoice's customer name equals the payment's payer name, the invoice number equals the reference, and the payment amount equals `amount − amount_paid` on an `Open` invoice. No paid or disputed invoice is marked as matched. No payment is applied to an invoice its payer, reference or amount does not support.
- PAY-9039 was specifically caught as a second payment for the same invoice, so INV-4215 is paid only once.

## Check 6: Nothing changed that shouldn't

- Only files inside `step-03-first-whole-job/` were created or changed: `work/claude/payment-matches.csv`, `work/claude/summary-for-rosa.md`, `work/my-checks.md` and `NOTES.md`.
- Nothing in `copperleaf/` and no README was changed.

## Corrections made

None. All 34 matches and 8 exceptions came out right on the first run; every check above passed without a change.
