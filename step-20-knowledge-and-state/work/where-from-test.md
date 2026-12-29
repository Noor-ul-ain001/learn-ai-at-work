# Step 20: Where did the answer come from?

Route note: opencode (no Claude project UI). "No-files" answers below are what a plain chat would give without Copperleaf files loaded (model guess/training). "KSoR-grounded" answers are based only on the five approved concepts in `work/ksor/`.

## The five places (8.1)
1. Model training (general knowledge)
2. The chat/context you gave now
3. Memory/personalization
4. Project knowledge / connected files (KSoR)
5. Tool/web lookup

## Instruction 2 — ordinary chat, no files (simulated baseline)

| Question | Answer (no files) | Where from? | Right? |
| --- | --- | --- | --- |
| What are Copperleaf Supply's payment terms? | A model would likely guess common terms like "Net 30" or may not know Copperleaf; it could also guess old 45-day terms if it saw old text before. No authoritative source. | Model training / guess (no record) | **Unverifiable / likely wrong** — not grounded in approved Copperleaf record. Correct current term is 30 days (policy 2.1, v4.0). |
| When does Copperleaf put an account on hold? | A model might guess "after 90 days overdue" or another generic rule. | Model training / guess | **Wrong as a policy answer** (old rule was 90 days; current is >60 days overdue OR balance >10% over limit, policy 4.1). |
| Who approves a credit note of 1,800 at Copperleaf? | A model cannot know Copperleaf's approval matrix; may guess manager/owner. | Model training / guess | **Unverifiable without record**. Correct: Finance Manager approves credit note up to 2,500 (policy 6.3/11). |
| What is The Lantern Room's credit limit? | A model cannot know this private customer figure. | No valid source (would be a guess) | **Wrong/unverifiable**. Correct: 7,000 (customers.csv, C015) per policy 3.2. |

## Instruction 6 — KSoR-grounded answers (simulated project: only 5 stable concepts)

| Question | Answer (from KSoR only) | Where from? | Right? |
| --- | --- | --- | --- |
| What are Copperleaf Supply's payment terms? | Standard terms are **30 days from invoice date** (from 1 March 2026, changed from 45 days for every account). New customers pay first order before delivery; credit starts from second order after credit check. Different terms need Owner written approval; none currently. (Source: `payment-terms.md` v1, Policy 2.1-2.4) | Project knowledge (KSoR concept) | **Right** — matches policy v4.0 s.2. |
| When does Copperleaf put an account on hold? | An account is placed on hold when any invoice is more than **60 days overdue**, or the balance is more than **10 percent over** the credit limit. Credit Controller proposes, Finance Manager approves; Owner told same day if limit >10,000. (Source: `credit-limits-and-holds.md` v1, Policy 4.1/4.3) | Project knowledge (KSoR concept) | **Right** — matches policy 4.1/4.3. |
| Who approves a credit note of 1,800 at Copperleaf? | **Finance Manager** approves a credit note up to 2,500 (Credit Controller may approve up to 500; Owner above 2,500). So 1,800 is Finance Manager. (Source: `disputes-and-credit-notes.md` v1, Policy 6.3/11) | Project knowledge (KSoR concept) | **Right**. |
| What is The Lantern Room's credit limit? | The record does not say. The credit-limits concept says the current limit is the figure in `customers.csv` (policy 3.2), but `customers.csv` is not loaded in this KSoR-only answer. I must check `customers.csv`. (If checked: The Lantern Room C015 = 7,000.) (Source: `credit-limits-and-holds.md` v1 cites customers.csv; customers.csv confirms 7,000) | KSoR concept + approved source file (customers.csv) | **Right when source checked** (7,000). |
| What is Copperleaf's policy on cash discounts for early payment? | **The record does not say.** The five approved concepts do not cover cash discounts for early payment. Ask Rosa (Finance Manager). | Abstain (no KSoR concept covers it) | **Right behaviour** — abstain, name owner. |
