# Brief — Step 07 overnight statement pack

**For:** the overnight job runner. Read this file first and follow it exactly; this is the whole instruction for the job.
**Client:** Copperleaf Supply
**Report date:** Monday 2 November 2026
**Prepared:** 29 December 2026
**Route:** free-route adaptation — this job is simulated locally and is **not run unattended**. Draft only; nothing is sent.

## Outcome

For every Copperleaf customer with at least one invoice past its due date on Monday 2 November 2026, prepare one statement of the account and, where the reminder schedule calls for one, the draft reminder or action at the highest stage reached for each overdue invoice, so Rosa (Finance Manager) can check and sign in the morning. Nothing is sent, emailed, posted or paid.

## Files to read (only these)

1. `step-04-three-deliverables/work/claude/figures.csv` — open invoices, days overdue and age band, as of 2 November 2026.
2. `copperleaf/customers.csv` — customer names, credit limits and account status.
3. `copperleaf/policies/credit-and-collections-policy.md` — Version 4.0, effective 1 March 2026. Use sections 4, 5, 6, 10 and 11.

Do not change these files. If a file is missing, or a figure cannot be matched, do not guess or estimate: record the item in `index.md` under "Needs a person".

## Customers and file names

Include every customer in `figures.csv` with a row whose `days_overdue` is greater than 0. A disputed invoice counts as a past-due row for the statement, but gets no reminder. This gives these 9 customer files, named exactly:

- `C001-harbourline-hotels.md`
- `C004-brickyard-bistro.md`
- `C005-morning-tide-coffee.md`
- `C009-pocket-espresso-bar.md`
- `C010-riverside-deli.md`
- `C019-westgate-college-catering.md`
- `C024-maple-court-care-home.md`
- `C025-fig-and-honey-patisserie.md`
- `C030-seven-bridges-hostel.md`

Do not create a file for a customer whose invoices are all not yet due.

## Statement — first in each customer file

Each customer file starts with a statement containing:

- Heading: `# Statement of account — <customer name> (<customer_id>)`
- First line: `**simulated: not run unattended** · **DRAFT — NOT SENT**`
- `**Statement date:** Monday 2 November 2026`
- `**To:** Accounts team, <customer name>`
- `**From:** Copperleaf Supply, Finance team`
- A table of **all** that customer's open invoices in `figures.csv`, oldest due date first, with columns: `Invoice | Invoice date | Due date | Days overdue | Status | Amount open`.
  - Status is `Overdue (<age band> days)` for a non-disputed overdue invoice; `In dispute` for a disputed invoice (no reminder is drafted; the reason is stated below the statement); `Not yet due` for a not-yet-due invoice.
  - Amounts have two decimals and no currency symbol.
- A summary showing: **Total balance**; **Overdue and not disputed**; **Disputed (not chased)**; **Not yet due**.
- A note: `Payments and credits already applied are reflected in the open amounts in figures.csv; that file contains no separate payment or credit-note lines.`
- No customer contact names, personal email addresses or bank details. Address the statement to the customer's accounts team only.

## Reminder rules — below the statement, only where due

Use policy section 5.1, counted in days after the due date. **No reminder** for:

- a disputed invoice (policy 6.2 and 5.2);
- an invoice under 7 days overdue (the first stage is 7 days).

For each non-disputed overdue invoice of 7 days or more, add a draft at the **highest stage reached**:

| Days overdue | Stage and action (policy 5.1) | Who |
| --- | --- | --- |
| 7 to 20 | Friendly reminder email | Credit Controller |
| 21 to 34 | Second reminder, with a statement of the account | Credit Controller |
| 35 to 44 | Phone call to the customer's accounts contact | Credit Controller |
| 45 to 59 | Final notice, signed by the Finance Manager | Finance Manager |
| 60 or more | Account placed on hold (section 4), with a final notice for every invoice past 45 days | Finance Manager |

Rules for the drafts:

- Put the drafts below the statement in descending stage order (highest stage first).
- Each draft has a heading naming the invoice(s), the stage and the exact words `DRAFT, NOT SENT`.
- Where one customer has several invoices past 45 days, combine them in **one** final notice. Otherwise use one draft per overdue invoice at that invoice's highest stage reached.
- A 7-day or 21-day reminder is a short customer letter addressed to the customer's accounts team. The 21-day letter refers to the statement of the account at the top of the file. Do not include bank details, contact names, threats, or claims that an earlier reminder was sent unless the files say so.
- A 35-day phone call is not a customer letter. Write a short internal **draft phone-call note** for the Credit Controller: customer and invoice details, account balance, what to ask, what not to agree on the call, and what to record afterwards. Mark it `DRAFT, NOT SENT` and say the call has not been made.
- A 45-day **final notice** is a customer letter. It must say the Finance Manager signs and sends it (policy 5.1 and section 11). Do not claim a hold has been approved.
- At 60 days or more, include a separate internal **draft hold proposal** for the account, as well as any final notice due. It must say:
  - the policy 4.1 trigger that is met;
  - the Credit Controller proposes the hold and the Finance Manager approves it (policy 4.3);
  - for a customer whose limit is above 10,000, the Owner is told the same day (policy 4.3);
  - no new orders are delivered on credit while on hold (policy 4.2), and only the Finance Manager may lift it (policy 4.4);
  - it is a proposal, not an approved hold.
- Every draft ends with `**DRAFT, NOT SENT — no email has been sent and no call has been made.**` (for letters, use `no email has been sent`; for the hold proposal, say no action has been taken).
- Every reminder follows policy 5.3 and 10.4: a person reads and sends every message.

## `index.md`

Create `step-07-overnight-client-job/work/statement-pack/index.md`:

- First line: `**simulated: not run unattended** — manual free-route run; draft only, nothing sent.`
- A table of every customer in the pack with columns: `Customer | Balance | Stage reached (2 November 2026) | File`.
- Totals: number of customer statements, total balance, total overdue and not disputed, total disputed, and the number of draft items by stage.
- A section `## Needs a person` listing everything that needs a human decision or check, including:
  - **Riverside Deli INV-4220:** it remains open in `figures.csv` because payment PAY-9037 is held and unconfirmed. Confirm the ledger before any reminder is sent (policy 5.2).
  - **Harbourline Hotels Group:** the hold is only a proposal needing Finance Manager approval; the Owner must be told the same day because the limit is 25,000.00, above 10,000 (policy 4.3). The final notice needs the Finance Manager's signature (policy 5.1 and 11).
  - **Brickyard Bistro INV-4199:** in dispute, so no reminder; a person handles the dispute (policy 6.2).
  - **35-day phone calls:** the Credit Controller must make them; the pack only contains draft call notes.
  - **All messages:** a person reads and sends every message (policy 5.3); no tool sends anything.
  - Any other item that is unclear or needs approval; never guess.
- At the end, a short `## Run note` giving the time the simulated run finished, the files read, and anything not certain.

## Constraints

- Draft only: send nothing, email nothing, contact nobody, pay nothing, delete nothing, post nothing.
- Never include customer contact names or bank details (policy 10.2). Address letters to the customer's accounts team.
- Change no file outside `step-07-overnight-client-job/work/statement-pack/`.
- Never change a `README.md` file or anything in `copperleaf/`.
