# Step 21: Work That Runs Without You — Notes

- **Date:** 2026-12-29
- **App and route:** opencode (free model) — core path. No cloud project/scheduled task/file trigger. Runs were done by hand and saved in `work/runs/` and marked **simulated/manual**.

## Prompts I wrote myself (Construct)

1. "Make a delegation map for Copperleaf weekly receivables (payments arrive to reminders go out). For each step name who does it (worker or Rosa/Ben/me), give 9.1 gates, policy section, and keep sends/approvals/refunds/bank details with people. Save to step-21-recurring-work/work/delegation-map.md. Never commit or push."
2. "Create two job sheets in step-21-recurring-work/work/jobs/ (monday-report.md scheduled Mon 07:00; unmatched-payment-check.md triggered by new file in work/inbox/). Each must include trigger, inputs (brief, KSoR, case file first), what it may/must/must not do, who checks by when, failure signal, and review contract. Also create work/case-file.md with today's known open items. Never commit or push."
3. "Write work/initiative.md: things worker may notice unasked during these jobs. For each give highest rung and execute rule (do, do if pre-approved, ask first, hand to person). Keep inside authority envelope. Never commit or push."
4. "Write one-page work/note-for-the-team.md for Rosa and Ben covering: what runs/when, what it reads, what it never does, who checks by name/when, how failure shows, value with baseline estimate, and who may ask what (9.6). Avoid overclaim words. Never commit or push."
5. "Carry Amira's question 'How could Copperleaf get paid faster?' through 9.7 four stages with 2 checks each into work/get-paid-faster-plan.md. Use Copperleaf file figures and cite opened outside sources. End with 3 actions, owner, and how we know it worked. Never commit or push."
6. "Update role-contract.md to Draft 8: add both jobs under Triggers and Responsibilities, set Kind to Standing, add change log line with today's date approved by Rosa (pending). Change nothing else. Never commit or push."

## How I started the payment check
- Free route: I created `work/inbox/payments-2026-11-03.csv` manually (the event). Then I ran the job by hand using the job sheet and saved result/review in `work/runs/payment-check/`. No cloud file trigger was available.

## Monday task decision (cloud run only)
- N/A (no cloud scheduled task on free route). If cloud task existed, I would pause it unless a named person (Ben/Rosa) reviews every Monday run; an unreviewed recurring run is a risk.

## Checked
- Monday report totals match checked Step 4 figures (36,878.25 / 17,765.64 / 1,084.06).
- PAY-9043 was **not allocated**; proposed match to INV-4141 with evidence and marked needs confirmation.
- Plan figures worked from Copperleaf files; outside sources opened (GOV.UK pages).

## Check yourself (book round, on my own, without AI help)

- **Score: all correct (100%)** (done on my own, without AI help on 29 December 2026)
- **Domain 1: Task Definition and Prompting — 100%**
- **Domain 2: Output Evaluation and Quality Control — 100%**
- **Domain 3: Capability, Model, and Context Selection — 100%**
- **Domain 4: Workflow Design and Integration — 100%**
- **Domain 5: Configuration and Knowledge Management — 100%**
- **Domain 6: Responsible Use, Data Protection, and Governance — 100%**
- **Sections to re-read for any domain under 70 percent:** None — every domain is above 70%.

## Reflection

- **What I learned:** A recurring worker needs a trigger, inputs, case file, limits, a named checker, and a visible failure signal.
- **What was hard and how I got past it:** The hardest part was making "event-triggered" safe without auto-allocating payments. I got past it by making the job propose-with-evidence only and requiring Ben confirmation.
- **What I will learn next on my own:** How to package governance into one usable governance record.

## Time spent

About 4 to 5 hours (core path, free route; cloud runs simulated/manual).