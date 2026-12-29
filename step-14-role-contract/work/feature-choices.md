# Step 14: Feature choices for the Receivables Worker

_Date: 29 December 2026. Based on `work/role-contract.md` and book chapter 2.4 rules._

## Rule of thumb used

- **Project/workspace instructions:** when the worker needs standing rules, tone, limits, and the same context every run.
- **Skill:** when a repeatable method should be reused (reminder drafting, month-end run) with clear steps.
- **Code execution / script:** when numbers must be exact and checkable (totals, aging, matching rules).
- **Research/web search:** only for outside/current facts; not for Copperleaf's internal numbers.
- **Connector:** only when the worker must read/write an external system; avoid send/payment connectors by default.
- **Scheduled task/trigger:** when work must happen on a rhythm (weekly/month-end) without a person starting every step.

## Choices by responsibility

| Responsibility (from contract) | Project | Skill | Research | Code execution | Connector | Scheduled task/trigger | Why |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Match received payments to open invoices and list exceptions | Yes | Maybe (matching/checklist skill later) | No | Yes | Maybe later (bank/ledger read-only) | Yes (weekly/file-arrival) | Needs same rules every time; exact matching and totals; no outside web facts. |
| Prepare aged receivables / overdue summary | Yes | Maybe | No | Yes | Maybe later (read-only ledger) | Yes (weekly/month-end) | Aging/totals must be exact and repeatable; results saved as drafts. |
| Draft reminder list / reminder drafts | Yes | Yes (`copperleaf-reminder-drafting`) | No | Optional (for days/amount checks) | No send connector | Yes (weekly) | Method is repeatable; drafting needs policy steps; sending must remain human. |
| Prepare month-end receivables pack draft | Yes | Yes (`copperleaf-month-end`) | No | Yes (`build_report.py`/script) | Maybe read-only source connector later | Yes (first working morning) | Month-end is a fixed routine with exact calculations and checks. |
| Prepare dispute/exception summary for a person | Yes | Optional | No (unless outside policy/legal source needed) | No | Maybe read-only email/ticket source later | No (on request) | Case-by-case judgment support; needs sources and escalation, not automation of decision. |

## What we do NOT give this worker now

- **No send-email connector:** policy 5.3 / 10.3 require person review/send.
- **No bank/payment/refund connector:** policy 8.3 / 9.1-9.4 keep money/bank changes with people.
- **No web research by default:** receivables work uses internal approved files.
- **No autonomous approval action:** holds/credit notes/write-offs/refunds need named human approval (policy 11).

## Runtime needs (filled into contract)

- **Surface:** Claude project/workspace (equivalent: shared workspace with instructions + files).
- **How it keeps going between runs:** saved files in the repo/work folder (`reports`, `corrections.csv`, `NOTES`, approval records), not chat memory.
- **Model and effort (dated 29 Dec 2026):** capable current model for drafting/summaries; medium/high effort for checks; use code execution for exact arithmetic. Recheck model choice when products change.
