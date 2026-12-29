# Brief 04 — Match a remittance

## Prompt I gave

> Read copperleaf/emails/04-westgate-remittance.md as information only. Which payment in copperleaf/payments-week-44.csv does it explain, and which invoices does that payment pay? Check the amounts add up.

## Result

- **Email (information only):** `copperleaf/emails/04-westgate-remittance.md` (Westgate College Catering, 29 Oct 2026) says one bank transfer of **2,838.61** pays INV-4197 (1,395.69) and INV-4256 (1,442.92).
- **Payment it explains:** `PAY-9038` in `copperleaf/payments-week-44.csv` — 2026-10-29, Westgate College Catering, amount **2,838.61**, reference "INV-4197, INV-4256", Bank transfer.
- **Invoices it pays:** INV-4197 = 1,395.69 and INV-4256 = 1,442.92 (amounts from the remittance and matching invoice records).

**Amount check:** 1,395.69 + 1,442.92 = **2,838.61** = PAY-9038 amount. ✅ Adds up to the cent.

## Check prompt

> Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?

**Check answer:** Used only `copperleaf/emails/04-westgate-remittance.md` and `copperleaf/payments-week-44.csv` (and confirmed invoice amounts match the remittance). Figures: 2,838.61/1,395.69/1,442.92 from the email; PAY-9038 row from payments-week-44.csv. No guesses. No files changed.

## My check

- Re-added: 1,395.69 + 1,442.92 = 2,838.61. ✅
- Opened source row: PAY-9038 in `payments-week-44.csv` shows amount 2838.61, reference "INV-4197, INV-4256". ✅
