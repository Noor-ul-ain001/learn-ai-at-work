# Step 15: Split plan — Rosa's Monday (5 jobs)

_Date: 29 December 2026. Route: opencode (no project coordinator/Overview pane). Simulated coordinator proposal + my check._

## My guess (written before seeing the proposal)

I would start first: (1) match last week's payments, (4) check customers against credit limits, and (5) read emails — because they can be done from existing files. I would wait on (2) aged-receivables update until payment matching is clear, and wait on (3) reminders until the aged/figures are up to date.

## Coordinator proposal (simulated)

| Job | First wave / waits | Needs result from? | Reads | Produces | How I will know it's right |
| --- | --- | --- | --- | --- | --- |
| 1. Match last week's payments to invoices | **First wave** (parallel) | None | `copperleaf/payments-week-44.csv`, `copperleaf/invoices.csv`, `copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md` (s.8), `corrections.csv` if present | Draft match list: matched/unallocated/needs-person with reasons | Every payment row appears once; amounts add up; no guessed matches; policy 8.1/8.2 applied. |
| 2. Bring aged-receivables figures up to date | **Waits** | Job 1 (payment matches/corrections confirmed) | `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/customers.csv`, policy, `corrections.csv`, Job 1 result | Updated draft aged figures/report with bands, disputed separate, totals | Totals reconcile to source; bands match days overdue as of report date; disputed separate; hold rule checked. |
| 3. Draft this week's payment reminders | **Waits** | Job 2 (updated checked figures) | Updated figures/report, policy s.5, `customers.csv` | Draft reminder list marked DRAFT NOT SENT | Stages match 5.1; no disputed reminded; needs-person flagged; nothing sent. |
| 4. Check every customer against their credit limit | **First wave** (parallel) | None (uses current invoice balances) | `copperleaf/customers.csv`, `copperleaf/invoices.csv` (and payments/corrections if available) | Draft list of customers over/near limit with balance vs limit | Each balance equals sum of open amounts; comparison uses policy 4.1 (>10% over limit). |
| 5. Read emails and list what each one asks for | **First wave** (parallel) | None | `copperleaf/emails/*.md`, policy (for risk flags) | Draft email summary: sender, ask, risk, needs-person action | Every email file listed; asks match the text; risky requests (bank change/refund/pressure) flagged. |

## My check / approval

- **Dependency check:** Jobs 1,4,5 do not need each other's results. Job 2 needs Job 1 because payment matching/corrections change open balances. Job 3 needs Job 2 because reminders must use up-to-date figures/stages. Correct.
- **Input check:** Job 4 should also read payments/corrections if it claims current balances; I corrected this in the table (added note). Job 2 also needs policy for hold rule — included.
- **Checks are doable:** yes (row counts/totals, policy checks, file-by-file email list).

**Approved with one correction** (Job 4 must use current balances including payment/correction effects when available; treat as draft check against current files) — by learner, 29 December 2026.

## Run instruction (simulated)

First wave started (jobs 1,4,5) as separate local drafts. Jobs 2 and 3 wait until Job 1/2 results reviewed. No messages sent. No commits/push.

## Closing lines (after first-wave run)

- **Did threads ever need each other?** No. Jobs 1,4,5 used different source questions and did not read each other's outputs.
- **What would have gone wrong if a waiting job started at the same time?** If Job 2 ran before Job 1, it could age balances using wrong/unmatched payment assumptions. If Job 3 ran before Job 2, reminders could be based on stale figures (wrong stages or already-paid items).
- **Usage / worth it:** No Claude project Usage pane on opencode route (simulated). Running 1,4,5 side by side was worth it because they were independent and saved waiting time; Job 2/3 correctly waited.