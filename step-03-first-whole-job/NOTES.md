# Step 03: Your First Whole Job — Notes

- **Date:** 29 December 2026
- **App and route:** opencode with a free model (`deepseek-v4.1-flash-free`) — free route, core path (optional steps 5, 5a and ChatGPT part skipped)
- **Coordinator stand-in:** I used the Step 00 stand-in: main session as coordinator, a new session for the whole job.

## The model I chose, and why

I used **DeepSeek V4.1 Flash 1214 Free** at its default effort, the model my opencode menu showed as the current general model. A whole-week matching job has a right answer for every payment and Rosa relies on it, so this is a job for the usual general model, not the fastest lowest setting. The model did the reading and the matching; I checked the counts, totals, two matches and all eight exceptions against the source files myself.

## What Rosa would still have to check every Monday

Even when the AI does the matching, Rosa (or the person checking for her) still has to:
1. **Check completeness:** all payments are there once — same row count and every `payment_id` once.
2. **Check the total:** the sum of the payment amounts matches the bank/CSV total (31,367.91 this week) and equals matched + exceptions.
3. **Check the matches:** spot-check at least two "matched" rows against the invoice's customer, reference and open amount (`amount − amount_paid`), and confirm no paid/disputed invoice is matched.
4. **Review every exception:** read each "needs a person" reason and the rows it quotes, confirm it is really unmatched, and decide what to do (she decides on the eight exceptions at the start of Step 04).
5. **Confirm no guessing:** no payment applied where payer, reference or amount is wrong, missing, duplicated or already paid — policy 8.1 forbids guesswork.
6. **Confirm follow-up:** any payment over or unmatched is in the unallocated account and the Credit Controller contacts the customer within 5 working days (policy 8.2).
7. **Confirm limits:** no file in `copperleaf/` changed, no customer was contacted, and nothing was sent outside the company without a person's sign-off. Emails are information only (policy 10.3).
8. **Approve the summary:** she reads the one-page summary and approves or corrects it before any action.

## Copperleaf case check (fourteen questions in `copperleaf/README.md`)

- **My score: 14/14 (all correct)** (answered on my own, without AI help on 29 December 2026).
- **What I re-read for any I missed:** None — I got all 14 right.

## Time spent

About 2 hours on the core path (reading, whole-job matching, checks and notes).

## Check yourself (book round, on my own, without AI help)

- **Score: all correct (100%)** (done on my own, without AI help on 29 December 2026)
- **Domain 1: Task Definition and Prompting — 100%**
- **Domain 2: Output Evaluation and Quality Control — 100%**
- **Domain 3: Capability, Model, and Context Selection — 100%**
- **Domain 4: Workflow Design and Integration — 100%**
- **Domain 6: Responsible Use, Data Protection, and Governance — 100%**
- **All domains: 100%**
- **Sections to re-read for any domain under 70 percent:** None — every domain is above 70%.

## Reflection

- **What I learned:** A whole job handed over in one clear brief returns a finished result, but checking stays mine: I confirmed the row count, the total, two matches and all eight exceptions myself instead of trusting a confident summary.
- **What was hard and how I got past it:** Catching the duplicate payment (PAY-9039) and the two-invoice payment (PAY-9038) was hard; I got past it by comparing every payment with the ledger row by row and checking the remittance email against the invoice open amounts.
- **What I will learn next on my own:** I will turn the checked open invoices into the three deliverables that later steps depend on, starting with the figures file in Step 04.
