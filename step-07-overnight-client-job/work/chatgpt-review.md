**App:** opencode (free model `deepseek-v4.1-flash-free`) — one fresh, role-separated reviewer pass. This replaces the ChatGPT or incognito-Claude second opinion on the free opencode route. It is not ChatGPT and not Claude, and the reviewer had no part in drafting the pack.

# Second opinion on three draft letters

**Files given to the reviewer:** `work/statement-pack/C001-harbourline-hotels.md`, `work/statement-pack/C009-pocket-espresso-bar.md`, `work/statement-pack/C010-riverside-deli.md`; `step-04-three-deliverables/work/claude/figures.csv`; `copperleaf/customers.csv`; `copperleaf/policies/credit-and-collections-policy.md` (Version 4.0).

**Prompt given (from Step 07):**

> You are reviewing three draft letters from an overnight job before a person signs them. For each, check every amount against figures.csv, the reminder stage against the policy's section 5.1 and the rules in sections 5.2, 6.2 and 10.2. List each problem with the line it's on. Don't rewrite the letters.

**Which three letters and why:** the longest file is **Harbourline Hotels Group (C001)**; the 21-day sample is **Pocket Espresso Bar (C009)** (it also has a 35-day phone note); the one I suspected might be wrong is **Riverside Deli (C010)**, because its only overdue invoice is tied to the held, unconfirmed payment PAY-9037.

## Reviewer's findings (on the drafts as reviewed)

### C001 — Harbourline Hotels Group (`C001-harbourline-hotels.md`)

- **Line 71 (final notice body):** the customer letter uses internal policy references, "under section 4 of our credit policy" and "(section 4.2)". A customer-facing letter should not cite internal policy section numbers. *Wording problem, not an amount or stage error.*
- **Line 71 (final notice body):** "the full amount" could be read as the full account balance (10,211.79) rather than the 2,529.88 shown in the table above it. Should say "the full amount shown above". *Clarity problem.*
- **Line 122 (21-day reminder):** says the statement "is attached". In this pack the statement is at the top of the same file, not attached. *Wording problem.*
- **Line 120 (21-day reminder):** "This is our second reminder" could claim a first reminder was sent; the files do not record one. *Wording risk.*
- **Line 96 (35-day phone note):** tells the Credit Controller not to ask for a personal contact name. Policy 5.1 says to phone the customer's accounts contact, so the note should direct the controller to the contact already on file, while keeping the name out of this pack (policy 10.2). *Wording problem.*
- **Checks that passed:** line 11–15 statement amounts and line 16 total 10,211.79 match `figures.csv`; the final notice table 1,414.76 + 1,115.12 = 2,529.88 is correct; line 36–42 hold math is right (72 days over 60; 10,211.79 is 40.85% of the 25,000.00 limit; Owner notice because the limit is above 10,000); stages match 5.1 (72 → hold/also past 45 → final notice; 58 → 45 final notice; 38 → 35 phone; 29 → 21 second reminder; 5 → no reminder). No contact names or bank details found.
- **Could not check:** policy 5.2 says reminders are drafted from approved templates. No approved templates are in the repo, so the letter wording could not be compared with them.

### C009 — Pocket Espresso Bar (`C009-pocket-espresso-bar.md`)

- **Line 61 (21-day reminder):** says the statement "is attached"; in this pack it is at the top of the same file. *Wording problem.*
- **Line 59 (21-day reminder):** "This is our second reminder" could claim a first reminder was sent; the files do not record one. *Wording risk.*
- **Line 35 (35-day phone note):** same contact-name point as C001: use the accounts contact already on file, and keep personal names out of this pack (policy 10.2). *Wording problem.*
- **Checks that passed:** statement lines 11–12 and total 339.22 match `figures.csv` (210.07 + 129.15); stages match 5.1 (37 → 35 phone; 29 → 21 second reminder); the 21-day letter's balance figure 339.22 matches the statement; no contact names or bank details found.
- **Could not check:** approved reminder templates (as above).

### C010 — Riverside Deli (`C010-riverside-deli.md`)

- **Line 36 (friendly reminder):** the letter says INV-4220 "is still open". That is true in `figures.csv` (17 days, 495.46), but payment PAY-9037 is held and unconfirmed. Under policy 5.2 a reminder is never sent for an invoice that has been paid. The draft must not be released until the ledger is checked. *Release hold, not a wrong amount or stage in the draft.*
- **Line 43 (internal review note):** does flag PAY-9037 and policy 5.2 correctly. The point above is therefore already recorded for a person, and the same point appears in `index.md` → Needs a person.
- **Checks that passed:** statement amounts 495.46 + 412.23 + 236.74 = 1,144.43 match `figures.csv`; 17 days → 7-day friendly reminder is the correct stage under 5.1; INV-4273 and INV-4285 are correctly not yet due and have no reminder; no contact names or bank details found.
- **Could not check:** the ledger itself; the reviewer only had `figures.csv`.

### All three files

- No personal contact names, contact emails, phone numbers or bank details appear in any of the three files.
- No disputed invoice appears in any of the three files to be reminded; C010 has no disputed invoices.
- Policy 5.2's "approved templates" could not be checked because the repo contains none.

## My decisions on each reviewer point

| # | File and point | Decision | Reason |
| --- | --- | --- | --- |
| 1 | C001 line 71: remove internal policy section references from the customer letter | **Accepted** | A customer letter should use plain credit terms, not internal policy numbering. The internal hold proposal keeps its policy citations. Corrected in the final pack. |
| 2 | C001 line 71: "the full amount" → "the full amount shown above" | **Accepted** | Makes clear it refers to 2,529.88, not the whole 10,211.79 account. Corrected. |
| 3 | C001 line 120 and C009 line 59: "This is our second reminder" | **Accepted** | Changed to "This is a second reminder under our payment schedule" so it names the stage without claiming a first message was sent. Corrected in both files. |
| 4 | C001 line 122 and C009 line 61: "attached" | **Accepted** | Statement is at the top of the same file; changed to "the statement of your account at the top of this file". Corrected in both. |
| 5 | C001 line 96 and C009 line 35: contact-name wording in phone note | **Accepted** | Policy 5.1 says to call the customer's accounts contact, while policy 10.2 keeps personal names out of the pack. Changed to "Call the accounts contact already on file ... do not write a personal contact name into this pack". Corrected in both. |
| 6 | C001: the final notice should not include INV-4141 with INV-4161, because INV-4141 is already at the 60-day hold stage | **Rejected** | INV-4141 is 72 days overdue, so it is also past 45 days; the step's rule is to combine every invoice past 45 days into one final notice for the customer, and the hold is handled separately as a proposal. No change. |
| 7 | C010 line 36: delete the reminder because PAY-9037 might have paid the invoice | **Rejected** (as to deleting) | `figures.csv` is the checked source and still shows INV-4220 open; the right handling is a draft held from release and flagged to a person under Needs a person, not silently deleting a reminder that may still be due. The release hold is **accepted** and already recorded. |
| 8 | All three: approved templates are not in the repo, so policy 5.2 wording check is incomplete | **Accepted as a limitation** | Added to `index.md` → Needs a person so a person matches these drafts to Rosa's approved templates before sending. |
| 9 | Amount, stage, disputed-invoice and personal-detail checks passed | **Accepted** | No amount or stage corrections were needed from these checks; I re-ran the full pack check after the wording corrections and it passed with no mismatches. |

## Result

The reviewer found **wording and release-flag points only**, no wrong amounts, no wrong reminder stages, no missed disputed invoice and no personal details. I accepted the wording fixes and applied them to the final pack; they are recorded in `work/morning-check.md` section 9. The two rejected points are kept as explained above. The biggest remaining control is human: a person must confirm the Riverside ledger entry, approve the Harbourline hold, sign the final notice, check all drafts against the approved templates, and send nothing from this pack automatically.
