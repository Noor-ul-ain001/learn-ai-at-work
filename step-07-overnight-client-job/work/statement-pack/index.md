**simulated: not run unattended** — manual free-route run; draft only, nothing sent.

# Statement pack — index

**Report date:** Monday 2 November 2026  
**Prepared:** 29 December 2026 (simulated manual run; opencode free route)  
**Sources:** `step-04-three-deliverables/work/claude/figures.csv`; `copperleaf/customers.csv`; `copperleaf/policies/credit-and-collections-policy.md` (Version 4.0, effective 1 March 2026).

## Customers in the pack

| Customer | Balance | Stage reached (2 November 2026) | File |
| --- | ---: | --- | --- |
| C001 — Harbourline Hotels Group | 10,211.79 | 60 days — hold proposal and final notice; 35 days — phone-call note; 21 days — second reminder; no reminder yet for INV-4238 (5 days) | `C001-harbourline-hotels.md` |
| C004 — Brickyard Bistro | 1,880.25 | None — disputed invoice, no reminder (6.2) | `C004-brickyard-bistro.md` |
| C005 — Morning Tide Coffee | 1,539.89 | None — oldest overdue invoice is 5 days (under 7-day first stage) | `C005-morning-tide-coffee.md` |
| C009 — Pocket Espresso Bar | 339.22 | 35 days — phone-call note; 21 days — second reminder | `C009-pocket-espresso-bar.md` |
| C010 — Riverside Deli | 1,144.43 | 7 days — friendly reminder | `C010-riverside-deli.md` |
| C019 — Westgate College Catering | 4,699.53 | 7 days — friendly reminder (2 invoices) | `C019-westgate-college-catering.md` |
| C024 — Maple Court Care Home | 2,417.84 | 7 days — friendly reminder | `C024-maple-court-care-home.md` |
| C025 — Fig & Honey Patisserie | 1,316.03 | 7 days — friendly reminder; no reminder yet for INV-4245 (2 days) | `C025-fig-and-honey-patisserie.md` |
| C030 — Seven Bridges Hostel | 341.14 | 7 days — friendly reminder | `C030-seven-bridges-hostel.md` |
| **Total — 9 customers** | **23,890.12** | | |

## Totals

- **Customer statements:** 9 (8 customers with a non-disputed overdue invoice, plus Brickyard Bistro whose only past-due invoice is disputed)
- **Total balance in the pack:** 23,890.12
- **Overdue and not disputed:** 17,765.64 (8 customers; 15 overdue invoices)
- **Disputed (shown on its statement, no reminder):** 1,084.06 (1 invoice: INV-4199, Brickyard Bistro)
- **Not yet due:** 5,040.42
- **Draft items in the pack:** 12 total — 6 friendly reminders (7-day stage), 2 second reminders (21-day stage), 2 phone-call notes (35-day stage), 1 final notice (45-day stage, covering 2 invoices), 1 hold proposal (60-day stage)
- **Customers with no reminder:** Brickyard Bistro (disputed invoice, policy 6.2) and Morning Tide Coffee (only overdue invoice is 5 days overdue, under the 7-day first stage).

## Needs a person

- **Riverside Deli — INV-4220 (495.46, 17 days overdue):** it remains open in `figures.csv` because payment PAY-9037 is held and unconfirmed. Confirm the ledger before any reminder is sent (policy 5.2). The draft friendly reminder is prepared but must not be sent until this is checked.
- **Harbourline Hotels Group — hold:** the hold is only a proposal. The Credit Controller proposes it and the Finance Manager approves it (policy 4.3). Because the credit limit is 25,000.00 (above 10,000), the Owner must be told the same day if it is approved. Only the Finance Manager may lift it (policy 4.4).
- **Harbourline Hotels Group — final notice:** the final notice for INV-4141 and INV-4161 must be signed and sent by the Finance Manager (policy 5.1 and section 11). It is not valid until signed.
- **Brickyard Bistro — INV-4199 (1,084.06, 33 days past due):** it is in dispute, so no reminder is drafted. Reminders stop until the dispute is settled (policy 6.2); a person handles the dispute.
- **35-day phone calls:** Harbourline (INV-4193) and Pocket Espresso Bar (INV-4196) have draft phone-call notes only. The Credit Controller must make the calls (policy 5.1); no call has been made.
- **All messages:** a person reads and sends every customer message (policy 5.3) and stays responsible for the work (policy 10.4). No tool sends anything.
- **Approved reminder templates:** policy 5.2 says reminders are drafted from the approved templates. No template files are in this repo, so these drafts follow the policy schedule and letter points but must be matched to Rosa's approved templates and checked by a person before any reminder is sent.
- **Brickyard Bistro (C004):** included because it has a past-due invoice (INV-4199), which is disputed. It is not one of the eight customers with an overdue, non-disputed invoice; its statement shows the disputed amount and gets no reminder (policy 6.2).
- **Payment and credit-note lines:** `figures.csv` gives open invoice amounts only; it contains no separate unallocated payment or credit-note lines to list, so the statements show the open invoices and balances from that file.

## Run note

- **Finished:** 29 December 2026 at 6:00 p.m. (PKT), simulated manual run on the free opencode route (not run unattended and not run on a cloud branch).
- **Files read:** `step-04-three-deliverables/work/claude/figures.csv`; `copperleaf/customers.csv`; `copperleaf/policies/credit-and-collections-policy.md` (Version 4.0); `step-07-overnight-client-job/work/brief.md`.
- **Anything not certain:** see **Needs a person** above. In particular, the status of payment PAY-9037 for Riverside Deli INV-4220 is unconfirmed, and the Harbourline hold and final notice need the Finance Manager's decision and signature.
