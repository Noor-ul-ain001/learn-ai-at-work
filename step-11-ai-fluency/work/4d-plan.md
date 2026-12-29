# Step 11: 4D plan — weekly reminder list (before the run)

**Job:** Every Monday morning, an AI makes the list of payment reminders due that week for Copperleaf, from the latest checked figures and `copperleaf/policies/credit-and-collections-policy.md` section 5, and leaves it for Ben. Nobody watches it run.  
**Run date for this test:** Monday 2 November 2026.  
**Draft only. No reminder is sent by the AI.**

| D | Line (my plan) | When |
| --- | --- | --- |
| Delegation | The AI may read the latest checked figures (`step-04-three-deliverables/work/claude/figures.csv`, or the checked start copy if Step 04 failed checks) and the policy section 5. It may make a draft reminder list and flag missing info. | Before the first run (set the rule). |
| Delegation | The AI may **not** send any email/message, contact any customer, apply payments, change bank/contact details, or mark a disputed/unclear item as resolved. Those wait for a person. | Before the first run; checked after each run. |
| Description | The AI must return a table with: customer, invoice no, due date, amount open, days overdue, reminder stage (policy 5.1), who should act, and a note/source. At the top it must name the files and policy version used and the report date. | Before the first run (set the format). |
| Description | If a due date/amount is missing, the figures conflict, or an invoice is disputed, the AI must **not guess**. It must mark the row "Needs a person" and explain why. No disputed invoice gets a reminder (policy 6.2). | Before the first run; applied on every run. |
| Discernment | Ben checks the draft list before any reminder goes out, the same day. He checks three rows against `figures.csv` and policy 5.1 stages, and confirms no disputed invoice is on the list. | After each run. |
| Discernment | If any amount, stage, or customer looks wrong, Ben stops and fixes/checks the source before using the list. A wrong row is not sent. | After each run. |
| Diligence | Only approved Copperleaf bootcamp files may be used. No bank details, personal contact names, or customer personal data go into the AI beyond what the approved files contain; personal details must not appear in the draft. | Throughout (before and during every run). |
| Diligence | The list must say "Draft — AI helped prepare this list; a person must check it." Rosa/Finance Manager signs off before any reminder is sent (policy 5.3). Ben does not send without that sign-off. | After each run (disclosure/check) and before any send (sign-off). |