# Step 13: Copperleaf receivables jobs on the ladder

_Date: 29 December 2026. Based on `copperleaf/` files and `copperleaf/policies/credit-and-collections-policy.md` (v4.0)._

## Ladder used (book 1.1)

- **Search** — find one fact.
- **Chat** — back-and-forth help; result lives in the chat unless saved.
- **Task** — a delegated job with named files, a clear end, and a saved result.
- **AI Worker (role)** — ongoing responsibility over time, with rules, limits, checks, an owner, and a place where results persist.

## Jobs placed on the ladder

| Receivables job | Rung today | Why this rung | What would have to be true to move one rung up | Needs a person's decision? (policy) |
| --- | --- | --- | --- | --- |
| Answer "What is our payment term / what does policy say about X?" | Search / Chat | One question answered from policy or a file; no saved deliverable needed. | Save the answer as a cited note for the team and reuse the same prompt/file set (move to Task). | No, if only explaining policy. But any exception needs Finance Manager/Owner approval (policy 1.2, 4.3, 11). |
| Match week-44 payments to invoices (find which need a person) | Task | Named files (`payments-week-44.csv`, `invoices.csv`, policy s.8), clear output, human checks. | Run every week with saved outputs, corrections file, owner/review rule, and no-send limits (move to Role). | Yes. Unmatched/unclear payments stay unallocated; do not guess (policy 8.1, 8.2). Disputed items need a person (6.2). |
| Make the aged report (overdue by bucket) | Task | Uses checked figures/files, produces a report/table; person reviews. | Scheduled weekly/monthly run, fixed inputs, saved report location, named reviewer (Rosa) and escalation rules (move to Role). | Yes. Hold/credit actions from the report need Finance Manager approval (4.3, 11). |
| Draft reminder emails/list for overdue invoices | Task (draft only) | Can draft from figures + policy 5.1, but must not send. | Approved template/skill, saved drafts, log, named sender rule, and enforced no-send permission (move to Role for drafting; sending stays human). | Yes. Reminders are not sent automatically; a person reviews and sends (5.3). Final notice signed by Finance Manager (5.1, 11). No reminder for disputed invoice (5.2, 6.2). |
| Decide a credit hold / stop deliveries | Chat (advice) / human decision — **not delegatable as an AI action** | AI can summarize facts, but the decision is an authority action. | Only move to a "prepare recommendation" task with evidence; the hold decision itself stays human. | Yes. Finance Manager approves hold; Owner told same day for limit > 10,000 (4.1, 4.3, 11). |
| Month-end receivables report | Task / early Role setup | Repeatable setup exists (instructions, script, corrections, checks). | Fixed schedule/trigger, controlled input folder, approval record each run, monitored owner (move to Role). | Yes. Report is draft until reviewed; any customer action needs approval (5.3, 4.3, 11). |
| Handle a dispute (Brickyard INV-4199) | Chat/Task for summary only; decision is human | AI can gather facts into a dispute summary, but cannot decide outcome. | A worker can prepare a dispute pack (facts, invoices, emails, policy) on trigger; decision/resolution remains human. | Yes. Pause collection, do not send reminders; Credit Controller investigates; Finance Manager approves credit note/write-off/refund (6.1-6.3, 9.3, 11). |
| Answer a customer email | Task (draft) | AI can draft a reply using policy and facts. | Shared inbox workflow with approval, no-send permission, templates, logging, and owner (Role for drafting). | Yes. A person reviews and sends; bank-detail/refund requests follow verification rules (10.3, 9.1-9.4, 5.3). |

## Amira's short answer (from this ladder)

The jobs Copperleaf can hand to AI today are **narrow tasks with clear inputs and checks**: matching payments, building reports/tables, drafting reminders/notes, and preparing summaries. The jobs it cannot hand over fully are the ones that need **authority, judgment, or outside action**: approving holds, resolving disputes, changing bank details, deciding refunds/credit notes, and sending messages to customers. Those need a named person under the policy.
