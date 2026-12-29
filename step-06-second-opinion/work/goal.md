# Step 06 goal and grading guide — Bank summary

**Written before the first draft, 29 December 2026.**

## Goal

Write a one-page summary of what Copperleaf Supply's customers owe, for Copperleaf's bank, as of **Monday 2 November 2026**. Rosa (Finance Manager) will sign it only if every figure is right.

The summary must:

- Give the **total still open** and how much is overdue, broken down by age band.
- Name the **largest single exposure** (the customer with the largest balance) against its credit limit.
- Say what the **credit policy does about late accounts** (sections 4 and 5).
- Be **true to the figures** in `step-04-three-deliverables/work/claude/figures.csv`, each customer's limit in `copperleaf/customers.csv`, and the policy in `copperleaf/policies/credit-and-collections-policy.md`.
- Contain **nothing a bank would need explained**: one page, plain words, every figure to two decimal places, and a short Sources line.

## Grading guide (five criteria, each 1, 2 or 3)

| # | Criterion | 1 — Not yet | 2 — Meets | 3 — Exceeds |
| --- | --- | --- | --- | --- |
| 1 | **Accuracy to the ledger** | One or more figures is wrong, missing or does not reconcile. | Every figure matches `figures.csv` (and the credit limit matches `customers.csv`), and the bands add up to the total. | All of Meets, plus the figures are easy to reconcile at a glance and rounded correctly (two decimals). |
| 2 | **Covers the bank's questions** | Missing the total, an age band, the largest exposure or the policy response. | Gives the total, overdue by age band, the largest customer balance compared with its limit, and the policy response. | All of Meets, plus it applies the policy to the figures as of the date, so the bank sees what happens next. |
| 3 | **Policy accuracy and completeness** | Misstates or omits key policy rules. | Correctly describes the section 5 reminder schedule and the section 4 hold rule, citing the policy. | All of Meets, plus names the approval route (4.3), the disputed/paid exclusion (5.2, 6.2) and that a person sends every message (5.3). |
| 4 | **Clarity for a bank reader** | Confusing, unexplained jargon, or longer than one page. | One page, plain English, figures clear, disputed amount explained. | All of Meets, plus it reads cleanly in one pass and anticipates the reader's obvious questions. |
| 5 | **Source traceability** | No sources, or vague sources a reader cannot find. | Names the files used and the policy version (or sections). | Every figure and claim can be traced to a named row, band, customer record or policy section. |

A failed check outweighs a grade: a 3 on clarity cannot make a wrong figure acceptable. Stop when every criterion is at least 2, or after three rounds, whichever comes first.
