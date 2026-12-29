# Step 06 — Rounds

Reviewer pass on the opencode route: the reviewer read `work/goal.md`, `work/bank-summary.md` and `step-04-three-deliverables/work/claude/figures.csv` without changing the draft. Grades use `work/goal.md` (1 = not yet, 2 = meets, 3 = exceeds).

## Round 1

**Grades**

- **Criterion 1 — Accuracy to the ledger: 1.** The age-band table adds to 35,794.19 (18,028.55 + 12,441.91 + 3,908.97 + 1,414.76 + 0.00), not to the stated total of 36,878.25. The missing 1,084.06 is the disputed invoice and is not explained anywhere. Quote: "Total overdue: 17,765.64."
- **Criterion 2 — Covers the bank's questions: 1.** The largest exposure is stated without its credit limit, so the bank cannot see whether it is within limit. Quote: "The largest customer balance is Harbourline Hotels Group at 10,211.79."
- **Criterion 3 — Policy accuracy and completeness: 2.** The schedule and the hold trigger are right, but the approval route, the disputed-invoice exclusion and the "a person sends" rule are missing, and no section is cited. Quote: "Accounts are placed on hold when an invoice is more than 60 days overdue or the balance is more than 10 per cent over the credit limit."
- **Criterion 4 — Clarity for a bank reader: 2.** Plain and short, but the reader is left to wonder why the table does not add up and what the disputed amount is. Quote: "As of Monday 2 November 2026, Copperleaf Supply's customers owe 36,878.25 across 40 open invoices."
- **Criterion 5 — Source traceability: 1.** Sources are too vague to trace: no folder path, no `customers.csv`, no policy version or section. Quote: "Sources: figures.csv and the credit and collections policy."

**Three changes that would most improve it**

1. Add the disputed 1,084.06 (INV-4199, Brickyard Bistro) on its own line, say it is excluded from the age bands and the overdue total, and show the total still open as 36,878.25 so the table reconciles.
2. Compare Harbourline's 10,211.79 balance with its 25,000.00 credit limit from `customers.csv` (40.8% of the limit, within it).
3. Complete the policy description with sections 4.1–4.3, 5.1–5.3 and 6.2 (approval route, paid/credited/disputed exclusion, no automatic sending), and give full file paths with the policy version.

**What changed for Round 2**

All three changes were made: the disputed line and total row were added, the credit limit comparison was added, and the policy paragraph now cites sections 4.1, 4.2, 4.3, 5.1, 5.2, 5.3 and 6.2 with full sources.

## Round 2

**Grades**

- **Criterion 1 — Accuracy to the ledger: 3.** Every band, the disputed line and both totals now match `figures.csv`, and the table adds to 36,878.25. Quote: "**Overdue total (1 to 90 days): 17,765.64.** The disputed invoice (INV-4199, Brickyard Bistro, 1,084.06) is shown on its own line and is not included in the age bands or the overdue total."
- **Criterion 2 — Covers the bank's questions: 2.** Total, bands, largest exposure against its limit, and the policy response are all present. It still describes policy in general rather than applying it to the 2 November figures. Quote: "The largest customer balance is **Harbourline Hotels Group: 10,211.79**, against a credit limit of **25,000.00**."
- **Criterion 3 — Policy accuracy and completeness: 3.** Schedule, hold trigger, approval route, exclusions and the person-sends rule are correct and cited. Quote: "The Credit Controller proposes a hold and the Finance Manager approves it; for a customer whose limit is above 10,000, the Owner is told the same day (section 4.3)."
- **Criterion 4 — Clarity for a bank reader: 3.** One page, plain words, every figure to two decimals, disputed amount explained. Quote: "That is 40.8% of its credit limit and within it."
- **Criterion 5 — Source traceability: 3.** Full file paths, policy version and sections are named. Quote: "**Sources:** `step-04-three-deliverables/work/claude/figures.csv` (as of 2 November 2026); `copperleaf/customers.csv` (credit limit for customer C001); `copperleaf/policies/credit-and-collections-policy.md`, version 4.0, effective 1 March 2026 (sections 4, 5 and 6.2)."

**What changed for Round 3**

No Round 3 was needed. Every criterion is at least 2 after two rounds, so the rounds stopped.

## After the second opinion

- **Accepted point 1:** Added the "Applied at 2 November 2026" paragraph to `bank-summary.md`: Harbourline's INV-4141 is 72 days overdue, so the section 4.1 hold trigger is met and the hold follows section 4.3; a final notice is due for INV-4141 and for INV-4161 (58 days) at the 45-day step in section 5.1; the disputed INV-4199 is 33 days past due and reminders are paused under section 6.2.
- **Checked, not a problem:** The disputed amount is already excluded from the bands and the overdue total, and the 40.8% calculation is 10,211.79 / 25,000 = 40.8%.
- **Rejected:** Nothing was rejected from the second opinion.
