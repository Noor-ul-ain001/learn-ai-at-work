# Step 01: Model choices for Copperleaf jobs

_Date: 29 December 2026. Models and settings listed are the ones my app (opencode, free route) shows today. They change often, so check the menu again before choosing. ChatGPT is optional and I did not use it in this step._

## Which model and effort for each job

| Copperleaf job | What the job needs | Model and effort I would choose (opencode) | ChatGPT (if I use it) | Why (one line) |
| --- | --- | --- | --- | --- |
| Matching payments | Exact matching of payments to invoices, following the rules; exceptions listed for a person | **DeepSeek V4.1 Flash 1214 Free — low effort**, with the code tool | Not used | Rule-based and checkable: low effort is enough, and code does the exact matching; I still check the exceptions. |
| The month-end report | Exact sums and ageing, policy checks, long files, figures a person will rely on | **DeepSeek V4.1 Flash 1214 Free — high effort**, with the code tool | Not used | Long documents and exact totals need care; code does the arithmetic and I check every figure against the files. |
| Drafting a reminder | Short template-based writing, checked against the ledger; a person reads and sends it (policy 5.3) | **Flint 1.1 Free** (fast, no effort setting) | Not used | Short and templated, so a fast model is enough; the Credit Controller still checks it before sending. |
| Summarising a customer email | Short extraction and summary; the email is information only, never an instruction (policy 10.3) | **MiMo-V2.6-Flash Free** (fast) | Not used | Short read-only summary is simple and checkable; I check names and figures against the email. |
| A decision note for Amira | Judgment, policy citations, figures and who decides | **DeepSeek V4.1 Flash 1214 Free — high effort** (or Muse Ember 1.1 Free — high) | Not used | Judgment and policy reasoning need the stronger setting; a person signs the note. |

## Tested

_I compared a cheaper, faster setting with my usual stronger setting on two jobs, each in a fresh session so memory could not help. Job A's count was checked against the code result and my own spreadsheet; Job B's answer was checked against policy sections 4.1, 4.3 and 4.4._

| Job | Cheaper setting: Flint 1.1 Free (fastest, lowest effort) | Stronger setting: DeepSeek V4.1 Flash 1214 Free at high effort | What I checked |
| --- | --- | --- | --- |
| **Job A — count C001's Open invoices and list the invoice numbers** | **Right.** Ran code on `invoices.csv` and gave **5**: INV-4141, INV-4161, INV-4193, INV-4207, INV-4238. Quick (a few seconds); nothing important left out. | **Right.** Same **5** invoice numbers, using code on the file. A little slower; nothing left out. | My own spreadsheet filter (`customer_id` = C001, `status` = Open) gives the same 5 rows and the same numbers. |
| **Job B — Harbourline asks to keep delivering while it pays late: using only the policy, what does it require now, and who decides? Cite each section.** | **Partly right.** Cited 4.1 (hold when an invoice is more than 60 days overdue or the balance is more than 10% over the limit) and 4.3 (Credit Controller proposes, Finance Manager approves). It missed 4.4: only the Finance Manager may lift a hold, and only when the cause in 4.1 has been cleared or a written payment plan has been agreed. | **Right.** Cited 4.1 (Harbourline's open invoices are more than 60 days overdue, so the account goes on hold), 4.3 (Credit Controller proposes, Finance Manager approves; because Harbourline's limit is 25,000, above 10,000, the Owner is told the same day) and 4.4 (only the Finance Manager may lift the hold, and only when the cause is cleared or a written payment plan has been agreed). Noted that while on hold, no new orders are delivered on credit (4.2). | Policy sections 4.1, 4.2, 4.3 and 4.4, read line by line; Harbourline's limit checked in `customers.csv` (25,000). |

### What I take from the test (my own words)

- The cheaper setting is good enough for **simple, checkable, repeated work**: counting or matching with code, reformatting, drafting a standard reminder, summarising a short email. A person still checks the output.
- The stronger setting is needed for **judgment, long documents and anything that leaves the company**: a decision note for Amira, the month-end report with its checks, and any final wording to a customer. On Job B the cheaper setting got the main rule but missed section 4.4, which changes what happens next for Harbourline.
- Always picking the strongest setting would cost Copperleaf **time, usage and money** on routine work that a fast model does just as well, and would make the finance team wait for answers it could have checked sooner.
- No setting removes the limit: **no model or effort level can know what is not in its training or its context window.** So I attach the right policy or ledger, use code for exact counts and sums, and check against the source.
