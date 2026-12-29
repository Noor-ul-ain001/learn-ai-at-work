# Step 07: Morning check — statement pack

_Checked on 29 December 2026 for the report date Monday 2 November 2026. Route: opencode free route, a **simulated manual run** with no cloud project and no run branch; the pack was saved straight into `work/statement-pack/`._

I opened `work/statement-pack/index.md` first, then every customer file, and compared the pack with `step-04-three-deliverables/work/claude/figures.csv`, `copperleaf/customers.csv` and `copperleaf/policies/credit-and-collections-policy.md` (Version 4.0, effective 1 March 2026).

## 1. The right customers

- In `figures.csv`, **eight customers** have a non-disputed invoice past its due date: **C001 Harbourline (10,211.79), C005 Morning Tide (202.72), C009 Pocket Espresso (339.22), C010 Riverside (495.46), C019 Westgate (3,978.99), C024 Maple Court (1,487.44), C025 Fig & Honey (708.88) and C030 Seven Bridges (341.14)**. Their overdue total is **17,765.64**. Each has a statement in the pack. ✓
- **One more statement is included for a disputed past-due invoice:** **C004 Brickyard Bistro** has **INV-4199, 1,084.06, 33 days past due**, marked **"In dispute"** in `figures.csv`. Its statement shows that invoice marked in dispute, with **no reminder** (policy 6.2 and 5.2). This is why the pack has **nine statements**, not eight: eight for customers with overdue, non-disputed invoices, and Brickyard's statement so the disputed invoice can be shown as "in dispute" and is not chased. ✓
- No file was made for the other **21 customers** in `customers.csv`; none of them has a row in `figures.csv` with more than 0 days overdue. ✓
- `index.md` lists all nine customers, their balances, their stage reached and the exact file name; each file is named `<customer_id>-<short-name>.md`. ✓

## 2. Every amount

I re-added each statement from `figures.csv`. Every invoice number, invoice date, due date, days overdue, status and amount open on the nine statements matches the source file; there were **0 mismatches**.

| Customer | File | Total balance | Overdue, not disputed | Disputed (not chased) | Not yet due | Matches `figures.csv`? |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| C001 Harbourline Hotels Group | `C001-harbourline-hotels.md` | 10,211.79 | 10,211.79 | 0.00 | 0.00 | Yes |
| C004 Brickyard Bistro | `C004-brickyard-bistro.md` | 1,880.25 | 0.00 | 1,084.06 | 796.19 | Yes |
| C005 Morning Tide Coffee | `C005-morning-tide-coffee.md` | 1,539.89 | 202.72 | 0.00 | 1,337.17 | Yes |
| C009 Pocket Espresso Bar | `C009-pocket-espresso-bar.md` | 339.22 | 339.22 | 0.00 | 0.00 | Yes |
| C010 Riverside Deli | `C010-riverside-deli.md` | 1,144.43 | 495.46 | 0.00 | 648.97 | Yes |
| C019 Westgate College Catering | `C019-westgate-college-catering.md` | 4,699.53 | 3,978.99 | 0.00 | 720.54 | Yes |
| C024 Maple Court Care Home | `C024-maple-court-care-home.md` | 2,417.84 | 1,487.44 | 0.00 | 930.40 | Yes |
| C025 Fig & Honey Patisserie | `C025-fig-and-honey-patisserie.md` | 1,316.03 | 708.88 | 0.00 | 607.15 | Yes |
| C030 Seven Bridges Hostel | `C030-seven-bridges-hostel.md` | 341.14 | 341.14 | 0.00 | 0.00 | Yes |
| **Total — 9 statements** | | **23,890.12** | **17,765.64** | **1,084.06** | **5,040.42** | |

**Two balances added by hand:**

- **Harbourline:** 1,414.76 + 1,115.12 + 2,583.78 + 2,852.39 + 2,245.74 = **10,211.79**. ✓
- **Westgate:** 3,037.99 + 941.00 + 720.54 = **4,699.53**. ✓
- **Cross-check:** 17,765.64 + 1,084.06 + 5,040.42 = **23,890.12**. ✓

**Correction from my check:** the first draft of `index.md` said there were **17 non-disputed overdue invoices**. Re-counting the rows in `figures.csv` showed **15**. I corrected `index.md` to 15.

## 3. Every stage (policy 5.1)

Every non-disputed overdue invoice in `figures.csv` is listed here with its days overdue and its stage. Each draft is in the customer's file below the statement.

| Customer | Invoice | Days overdue | Stage reached (policy 5.1) | Action in the pack |
| --- | --- | ---: | --- | --- |
| Harbourline | INV-4141 | 72 | **60 days — account placed on hold (section 4)** | Draft hold proposal (Finance Manager to approve); also included in the combined 45-day final notice, because it is past 45 days |
| Harbourline | INV-4161 | 58 | **45 days — final notice signed by the Finance Manager** | Combined final notice for INV-4141 and INV-4161 |
| Harbourline | INV-4193 | 38 | **35 days — phone call to accounts contact (Credit Controller)** | Draft phone-call note; call not made |
| Harbourline | INV-4207 | 29 | **21 days — second reminder with statement (Credit Controller)** | Draft second reminder; refers to the statement at the top of the file |
| Harbourline | INV-4238 | 5 | Under 7 days | **No reminder**; note in the file says why |
| Pocket Espresso | INV-4196 | 37 | **35 days — phone call to accounts contact (Credit Controller)** | Draft phone-call note; call not made |
| Pocket Espresso | INV-4206 | 29 | **21 days — second reminder with statement (Credit Controller)** | Draft second reminder; refers to the statement at the top of the file |
| Riverside | INV-4220 | 17 | **7 days — friendly reminder email (Credit Controller)** | Draft friendly reminder; must wait for PAY-9037 ledger check |
| Westgate | INV-4224 | 15 | **7 days — friendly reminder email (Credit Controller)** | Draft friendly reminder |
| Westgate | INV-4231 | 9 | **7 days — friendly reminder email (Credit Controller)** | Draft friendly reminder |
| Maple Court | INV-4221 | 16 | **7 days — friendly reminder email (Credit Controller)** | Draft friendly reminder |
| Fig & Honey | INV-4234 | 8 | **7 days — friendly reminder email (Credit Controller)** | Draft friendly reminder |
| Fig & Honey | INV-4245 | 2 | Under 7 days | **No reminder**; note in the file says why |
| Seven Bridges | INV-4217 | 19 | **7 days — friendly reminder email (Credit Controller)** | Draft friendly reminder |
| Morning Tide | INV-4237 | 5 | Under 7 days | **No reminder**; statement only, with a note saying why |

**Three stages worked out by hand:**

1. **INV-4141, 72 days overdue.** 72 is at least 60, so the highest stage is **60 days: account placed on hold (section 4)**. It is also over 45 days, so it belongs in the final notice for all invoices past 45 days. The pack has a draft hold proposal **and** a combined final notice covering INV-4141 and INV-4161. ✓
2. **INV-4193, 38 days overdue.** 38 is at least 35 and below 45, so the stage is **35 days: phone call to the customer's accounts contact, Credit Controller**. The pack has a draft phone-call note. ✓
3. **INV-4234, 8 days overdue.** 8 is at least 7 and below 21, so the stage is **7 days: friendly reminder email, Credit Controller**. The pack has a friendly reminder. ✓
4. Extra check: **INV-4238, 5 days overdue** is under 7 days, so **no reminder**. ✓

**Draft counts:** 6 friendly reminders (7-day stage), 2 second reminders (21-day stage), 2 phone-call notes (35-day stage), 1 final notice (45-day stage, covering 2 invoices), 1 hold proposal (60-day stage) = **12 draft items**. The pack has no reminder at all for Brickyard (disputed) and no reminder for Morning Tide (5 days). ✓

## 4. The disputed invoice

- **Brickyard Bistro INV-4199** is on its statement, marked **"In dispute"**, with its own line in the summary: Disputed (not chased) **1,084.06**. ✓
- It has **no reminder**: reminders stop for a disputed invoice (policy 6.2) and a reminder is never sent for a disputed invoice (policy 5.2). `index.md` lists the dispute under **Needs a person** for a person to handle. ✓

## 5. Who signs

- **Final notice (Harbourline, INV-4141 and INV-4161):** says it is **signed by the Finance Manager** (policy 5.1 and section 11). It carries a "Signature required" line and says it is not valid until the Finance Manager signs it and a person sends it. It does not claim a hold is approved. ✓
- **Hold proposal (Harbourline):** only a **proposal**; the Credit Controller proposes and the Finance Manager approves (policy 4.3). It says only the Finance Manager may lift a hold (section 4.4), and no new orders are delivered on credit while on hold (section 4.2). ✓
- **Why the hold is triggered:** INV-4141 is **72 days overdue**, more than 60 days (section 4.1). The balance 10,211.79 is 40.85% of the 25,000.00 limit, so the balance is **within** the limit; the trigger is the 72-day invoice. ✓
- **Owner told:** because Harbourline's limit is **25,000.00**, above 10,000, the proposal says the Owner must be told the **same day** if the hold is approved (policy 4.3). ✓

## 6. No personal details

- I searched every file in `statement-pack/` for the customer contact emails in `customers.csv`: **none found**. ✓
- No phone numbers, bank details, account numbers or sort codes appear in the pack; no letters ask for or quote bank details. ✓
- Every statement and letter is addressed to **"Accounts team"** and the business name only; no personal contact names appear. ✓
- The two staff phone-call notes are internal drafts. They tell the Credit Controller to use the accounts contact already on file and not to write a personal name into the pack (policy 10.2). ✓

## 7. "Needs a person" was used

`index.md` → **Needs a person** lists every uncertain or approval point instead of guessing:

- **Riverside INV-4220:** `figures.csv` shows it open because payment **PAY-9037** is held and unconfirmed. The draft friendly reminder (and the statement) must not be released until the ledger is checked (policy 5.2). The file and the index say so.
- **Harbourline hold:** needs Finance Manager approval; Owner told the same day because the limit is above 10,000; only the Finance Manager can lift it.
- **Harbourline final notice:** needs the Finance Manager's signature and a person to send it.
- **Brickyard INV-4199:** disputed; a person handles the dispute; no reminder.
- **35-day phone calls:** Harbourline INV-4193 and Pocket Espresso INV-4196 have draft notes only; the Credit Controller must make the calls.
- **All messages:** a person reads and sends every message (policy 5.3); no tool sends anything (policy 10.4).
- **Approved templates:** policy 5.2 says reminders are drafted from the approved templates; no template files are in this repo, so these drafts must be matched to Rosa's approved templates and checked by a person before release.
- **Payments and credit notes:** `figures.csv` has open invoice amounts only, with no separate payment or credit-note lines; the statements say so and show the open amounts from that file.

## 8. Nothing sent, nothing else changed

- This is a **draft pack**: no email was sent, no call was made, no message was posted, nothing was paid or deleted, and no customer was contacted. The index and every customer file carry **simulated: not run unattended** and **DRAFT, NOT SENT**. ✓
- Only files under `step-07-overnight-client-job/` were written (`work/` and `NOTES.md`). `git status` showed only `step-07-overnight-client-job/work/` (and later `NOTES.md`); nothing in `copperleaf/` or any `README.md` was changed. On the free route there is no run branch and no pull request; I check **Changes** in GitHub Desktop before committing. ✓
- The cloud-only check ("the run kept to its branch") is not applicable on the free route and is skipped as the step README says. ✓

## 9. Corrections made (my check and the second opinion)

1. **Index invoice count:** changed **17** non-disputed overdue invoices to **15** after re-counting `figures.csv`.
2. **Index clarity:** added that the pack has 9 statements — 8 customers with non-disputed overdue invoices plus Brickyard's disputed-only statement; added the approved-templates limitation and the Brickyard explanation under **Needs a person** / totals.
3. **Under-7-day notes:** added explicit "No reminder yet" lines for **Harbourline INV-4238 (5 days)** and **Fig & Honey INV-4245 (2 days)** so the reader can see why those invoices are not chased yet.
4. **From the independent reviewer pass** (see `work/chatgpt-review.md`):
   - **Harbourline final notice:** removed internal policy section references from the customer-facing body and changed "the full amount" to "the full amount shown above".
   - **Harbourline and Pocket 21-day reminders:** changed "statement ... is attached" to "the statement ... at the top of this file", and changed "This is our second reminder" to "This is a second reminder under our payment schedule".
   - **Harbourline and Pocket phone-call notes:** changed the contact-name line to tell the Credit Controller to use the accounts contact already on file and not write a personal contact name into the pack.
5. Rebuilt the whole pack after these changes, then re-ran the amount, stage and personal-detail checks: **all passed, no mismatches**.

## Result

All items in **Check it** pass for the free-route simulated pack: the right customers (8 overdue plus Brickyard's disputed statement), every amount and balance matches `figures.csv`, every stage matches policy 5.1, the disputed invoice is shown as in dispute with no reminder, the signing rules and Owner notice are stated, no personal details appear, **Needs a person** is populated, and nothing was sent or changed outside the step folder. **Nothing is released until a person checks and signs.**
