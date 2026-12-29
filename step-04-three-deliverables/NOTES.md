# Step 04: One Job, Three Deliverables — Notes

- **Date:** 29 December 2026
- **App and route:** opencode with a free model (`deepseek-v4.1-flash-free`) — core path and free-equivalent route. On this route there is no Claude **Artifacts** tab, so the three deliverables were built from the same checked `figures.csv` and saved directly as files in `work/claude/`.

## The three deliverables and where they are saved

| Deliverable | Saved at | What it is |
| --- | --- | --- |
| **Copperleaf aged receivables** | `step-04-three-deliverables/work/claude/aged-receivables.xlsx` | Sheet with an **Invoices** tab (40 open invoices, filtered header, sorted by days overdue oldest first) and a **Summary** tab (age-band totals and customer totals as formulas; grand total in `Summary!B11` = 36,878.25). |
| **Overdue accounts memo** | `step-04-three-deliverables/work/claude/overdue-memo.docx` | One-page memo to Amira dated 2 November 2026: total owed, overdue total, accounts more than 30 days overdue, and the policy 4 and 5 actions; decisions needing Rosa or Amira are listed at the top. |
| **Monday meeting** | `step-04-three-deliverables/work/claude/monday-slides.pptx` | Five slides: title and date, total owed and overdue, age-band bar chart, five largest balances, decisions and actions this week; footer on slides 2-5 gives source file and date. |
| Checked figures | `step-04-three-deliverables/work/claude/figures.csv` | The one set of figures all three deliverables use: 40 open invoices as of 2 November 2026; total still open 36,878.25. |
| Checks | `step-04-three-deliverables/work/my-checks.md` | Hand-worked total and oldest age, every check result, and the policy-claim check. |

The figures settle: 2,413.22 left unallocated after applying the exact matches and Rosa's three decisions; total still open **36,878.25**; overdue (1 to 90 days) **17,765.64**; disputed **1,084.06** on its own line.

## How I improved the memo (four ways)

1. **Typed in it myself:** tightened the subject line and typed the heading **"Decisions for Rosa or Amira this week"** so the reader sees the decisions first.
2. **Selected words and used Ask Claude:** selected the opening position paragraph and asked for a shorter version; it became one tight paragraph with the same figures (36,878.25 / 17,765.64 / 18,028.55 / 1,084.06).
3. **Left a comment for Claude:** asked that the Harbourline hold paragraph cite the policy sections it depends on; it now cites **4.1** (more than 60 days overdue) and **4.3** (Credit Controller proposes, Finance Manager approves, Owner told the same day above 10,000).
4. **Asked in the chat:** asked to put the decisions that need Rosa or Amira in a short list at the top while keeping every figure exactly as in `figures.csv`; the memo now opens with the hold and final-notice decisions and no figure moved.

## How I changed the slides (three ways)

1. **Typed in them myself:** shortened the slide 2 title to **"Total owed and overdue"** and kept the report date **2 November 2026** on the title slide.
2. **Left a comment for Claude:** added the note beside the slide 3 chart that disputed **INV-4199 (1,084.06)** is shown on its own line and is excluded from the bands and the overdue total.
3. **Asked in the chat:** asked for the exact amount on every bar of the slide 3 age-band chart, with no rounding; the labels show **18,028.55, 12,441.91, 3,908.97, 1,414.76 and 0.00**.

## ChatGPT comparison and where the work was kept

- **Optional ChatGPT repeat:** not done — skipped on the core path.
- **Where work was kept:** directly in `step-04-three-deliverables/work/claude/` in the local repo (no Claude project artifacts or cloud storage on this route; nothing was shared or sent).
- **Optional ➕ work:** instructions 5a, 7a, 10 and 11 were skipped on the core path; the 6a memo improvements and the slide changes were made directly in the files because the live artifact interface is not part of this route. Privacy was checked by confirming all files stay local and nothing was shared.

## Time spent

About 3 hours on the core path (reading, settling the figures, making and checking the three deliverables, notes).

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

- **What I learned:** One checked set of figures can feed a sheet, a memo and slides, but only if all three come from the same source and the totals are checked against that source, not just against each other.
- **What was hard and how I got past it:** Keeping every figure identical across three shapes was hard; I got past it by building all three from `figures.csv` and recomputing the grand total and the oldest age by hand.
- **What I will learn next on my own:** I will look behind the screen at how the AI produced the work, and learn to check its working and keep customer data safe in Step 05.
