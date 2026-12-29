# Step 18: The Review Contract — Notes

- **Date:** 29 December 2026
- **App and route:** opencode (free model) — core path. No Claude coordinator. No web search (402 error), so research check used directly opened public UK sources (GOV.UK + legislation.gov.uk) as a limited example; not legal advice.

## Important commit-order rule (manual)

`work/review-contract.md` must be committed **before** `work/run/` files. I cannot commit/push. You should commit `review-contract.md` first (summary: `step-18: review contract, before the run`), then after review commit remaining Step 18 files (summary: `step-18: run, review and research check`).

## One prompt I changed (and why)

I changed instruction 6 by adding "Also confirm the run did not use `copperleaf/archive/` and did not send anything."  
**Why:** the review contract's stop/success rules include source boundaries and no-send; making that explicit in the check catches governance failures, not just number errors.

## What each check caught

- **Recompute:** confirmed totals matched (42 payments, 36,878.25 open, 17,765.64 overdue, 1,084.06 disputed). Also confirmed Rosa's case: PAY-9040/INV-4122 already paid would be caught (needs-person, no reminder).
- **Trace:** confirmed key claims/figures against source files and policy sections; no unsourced claims found.
- **Match:** every payment appeared once; disputed/unconfirmed items excluded or flagged.
- **Compare:** totals/figures consistent across outputs.

## Research check

Opened 3 source pages (5 confirmed claims). No claim marked confirmed without opening the page. UK example only; local law needs local advice.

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

- **What I learned:** A review contract works only if it is written before the run and checked in order (recompute, trace, match, compare).
- **What was hard and how I got past it:** It was tempting to trust a clean-looking result. I got past it by recomputing totals myself and checking the paid-invoice case (Rosa's risk).
- **What I will learn next on my own:** How to set an authority envelope so the worker knows what it may do, must ask about, and must never do.

## Time spent

About 4 to 5 hours (core path, opencode route).