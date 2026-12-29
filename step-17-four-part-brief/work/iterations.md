# Step 17: Iterations

## Before the brief

Ben's one line: "Do the Monday receivables run. Everything's in the copperleaf folder."

### What a worker would have to guess (by four parts)

| Part | What the worker would guess |
| --- | --- |
| **Outcome** | What "receivables run" means (match payments? age invoices? send reminders? make report?); what files to produce; what "done" looks like. |
| **Context** | Who it is for (Rosa? Ben? Amira?); which files are current; which source wins if files disagree (policy vs archive vs memory); whether to use corrections; what date "Monday" means. |
| **Format** | Table, memo, spreadsheet, email? Which columns? Where to save files? How to name them? |
| **Constraints** | Can it send reminders or only draft? Can it guess unmatched payments? Must it exclude disputed invoices? Which policy rules are controls? What to do with uncertain cases? |

### Steps Ben might add that are method (not controls)

- "Open the CSV, sort by date, then match row by row..." (method; worker can choose how)
- "Make it neat and professional." (vague style, not control)
- "Use your best judgment." (not a control)
- "Check everything carefully." (too vague; real controls are specific: e.g. policy 8.1 exact match)

Controls that *must* stay: exact match/unallocated rule (8.1/8.2), no disputed reminders (5.2/6.2), reminder stages (5.1), draft only/no send (5.3), hold approval (4.3/11).

## Iteration 1 (during run review)

| Weak spot | Which part caused it (or worker?) | One change made |
| --- | --- | --- |
| A first draft could list reminders without saying "DRAFT — NOT SENT" at top and bottom. | **Format/Constraints** — brief did not state the marker strongly enough in format. | Added explicit format rule: "Mark file top/bottom `DRAFT — NOT SENT`" in Format and repeated in Constraints. |
| Risk of using stale/archive files because "everything's in the folder". | **Context** — source boundaries missing. | Added "Do NOT use: old/superseded files in `copperleaf/archive/`..." and named governed sources. |

## Iteration 2 (check)

| Weak spot | Which part caused it (or worker?) | One change made |
| --- | --- | --- |
| Unmatched payment reasons can be vague ("could not match"). | **Format/Outcome** — "reason" not defined. | Required reason to cite rows/fields used (e.g., payer/reference/amount mismatch) in Outcome and Format. |

No third iteration needed for the draft brief; the fresh run should follow the same structure.

## Generic prompt test (instruction 7)

**Prompt (ordinary chat, no context):** "Write a reminder to a customer about an overdue invoice."

**Why generic:** missing Outcome (which customer? which invoice? what done?), missing Context (no files, no policy, no amounts/dates, no source of truth), missing Format (email? note? table?), missing Constraints (no "DRAFT — NOT SENT", no policy stage, no "don't send", no disputed check).

**Rewritten with four parts (better):**
> **Outcome:** Draft a friendly reminder email for Harbourline Hotels Group (C001) about INV-4141 (1,414.76, due 2026-08-22, 72 days overdue as of 2026-11-02). Done when the draft includes invoice number, amount, due date, days overdue, and is marked DRAFT — NOT SENT.  
> **Context:** Use `step-04-three-deliverables/work/claude/figures.csv` and `copperleaf/policies/credit-and-collections-policy.md` s.5.1. Audience: Rosa/Ben review.  
> **Format:** Email draft with subject, greeting, one table row, plain closing.  
> **Constraints:** Do not send. Do not guess bank details or personal contact names. Do not remind if disputed/paid (s.5.2/6.2). Cite policy stage.

The rewritten prompt gives a usable, checkable draft because the four parts remove guessing.