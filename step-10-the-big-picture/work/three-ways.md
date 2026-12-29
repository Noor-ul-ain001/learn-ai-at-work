# Step 10: One job, three ways

_Job chosen: "Find the payments that need a person" (Copperleaf, week 44)._

## The three ways

| Rung (Preface ladder) | What I typed / set up | What came back | What my job became |
| --- | --- | --- | --- |
| **Query** (chatbot era — a message/question, no files or tools attached) | In an ordinary chat with no Copperleaf files attached: "What should a finance team do with a customer payment that has no invoice reference?" | A general answer: contact the customer, check remittance advice/bank details, keep the payment unapplied until matched, document it, and follow company policy. It was sensible but generic — it did not know Copperleaf's policy, did not see week-44 payments, and could not name which actual payments were unmatched. | **Asking.** I had to supply context myself and judge whether the generic advice fit Copperleaf. |
| **Task** (agent era — a delegated task with files and a clear end) | In the working folder/thread with files available: "Using `copperleaf/payments-week-44.csv`, `copperleaf/invoices.csv` and section 8 of the policy, list last week's payments that need a person, with the reason for each. Save nothing; just show me." (This is the Step 03 job.) | A specific list from the real files: the 8 payments that need a person (PAY-9035 part payment, PAY-9036 overpayment/unallocated remainder, PAY-9037 no clear reference, PAY-9038 combined remittance, PAY-9039 duplicate/needs check, PAY-9040 already paid/duplicate, PAY-9041 unknown payer, PAY-9042 unknown reference) with reasons tied to policy 8.1/8.2. It used the actual records. | **Checking.** The AI did the matching work, but I still had to check every row against the files and policy before using it. |
| **Role** (AI Worker era — standing responsibility over time) | Not set up (described only). See description below. | A design, not a run: a worker that owns this check every week under rules, limits, and a named owner. | **Setting limits and reviewing.** I would define the rules, sources, approvals and escalation path, then review exceptions and outcomes each week instead of doing the matching myself. |

## Standing responsibility (described, not set up)

**"Find the payments that need a person" as a standing responsibility**

- **What starts it each week:** Every Monday morning after the week-44/weekly bank-payments file is added (or a scheduled weekly trigger), the worker runs for the previous week's payments.
- **What it reads:** the weekly payments CSV, `copperleaf/invoices.csv`, `copperleaf/customers.csv`, and the current Credit and Collections Policy (especially section 8), plus `corrections.csv` for person-confirmed matches.
- **What it may do:** match payments to open invoices only when payer, reference and amount match exactly or a person-confirmed correction exists; produce a draft exceptions list with reasons and policy citations; save the draft in the work folder.
- **What it may not do:** never guess a match, never apply unallocated money by itself, never change bank/contact details, never contact customers, never send messages, never mark a disputed/uncertain item resolved.
- **Who checks it:** Ben (Credit Controller) reviews the exceptions; Rosa (Finance Manager) approves any hold/refund/credit decision.
- **Who it answers to:** Rosa is the accountable owner; Amira is told when policy/limit issues arise (per policy 4.3/11). The worker drafts; people decide and act.

## Notes

- The query rung gave advice but no Copperleaf facts. The task rung gave Copperleaf facts but only when asked. The role rung would make it repeatable, but only with rules, limits, checks and a named accountable person (Preface: "Humans define intent. AI Workers execute. Humans verify outcomes.").