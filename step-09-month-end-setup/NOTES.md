# Step 09: One Setup for the Month-End — Notes

- **Date:** 29 December 2026
- **App and route:** opencode with a free model (`deepseek-v4.1-flash-free`) — core path, free-equivalent route. I did not use Claude Desktop projects/Plugins UI or ChatGPT. The script was written and run locally with Python; the skill was written as a folder in `work/month-end/skill/`. No message was sent and nothing outside this step folder was changed.

## What I made

- `work/month-end/instructions.md` — standing instructions (inputs, rules, policy 8.1/4.1/5.1/6.2, draft-only).
- `work/month-end/corrections.csv` — Rosa's confirmed matches (PAY-9035, PAY-9036, PAY-9038 split) plus the instruction-6 correction (PAY-9037 -> INV-4220 confirmed by Ben).
- `work/month-end/build_report.py` — Python script that applies exact matches/corrections, ages invoices, flags holds/final notices, and writes the report.
- `work/month-end/skill/copperleaf-month-end/SKILL.md` — skill steps (read instructions, run script, check totals, list needs-a-person, stop).
- `work/month-end/october-report.md` — October report (run date 2026-11-02), after the correction rerun.
- `work/test-and-approval.md` — 5-sentence script explanation, run-1 vs checked Step 04 figures, hold-rule check, correction rerun proof, and Rosa's approval.

## What the runs showed

- **Run 1 (before correction):** Total open 36,878.25; not yet due 18,028.55; 1-30 12,441.91; 31-60 3,908.97; 61-90 1,414.76; over 90 0.00; overdue non-disputed 17,765.64; disputed 1,084.06; unallocated 2,413.22. All matched checked Step 04 figures.
- **Hold rule (policy 4.1):** Harbourline (C001) met the rule because INV-4141 is 72 days overdue (>60). Balance 10,211.79 is 40.85% of 25,000 limit (within limit). No other account met 4.1.
- **Run 2 (after Ben confirmed PAY-9037 pays INV-4220):** only expected changes happened — INV-4220 removed; 1-30 fell by 495.46 to 11,946.45; overdue total fell by 495.46; grand total fell by 495.46 to 36,382.79; unallocated fell by 495.46 to 1,917.76. Disputed and every other band unchanged.

## Final assessment: four questions (Books for All)

### Part A — Is the work good? (2 points)

1. **Bank-line category check (person, without AI).** Bilal or a second volunteer checks a sample of payments against the grant letter's definition (fuel/van hire/drivers' pay = moving books; vehicle repairs = other costs) and confirms every payment over a set amount. Owner: Bilal prepares, Amara or an independent volunteer spot-checks. This would have caught the $1,200 van repair counted as moving books.
2. **Totals and percentage check (script/result check).** A script recalculates total spent, books total, other-costs total, and books share from the approved classified bank-lines file. Owner: the setup/script produces it; Bilal confirms the inputs are the right month's file.
3. **Document/slides consistency check (person + checklist).** Before approval, a person compares the key figures in the document and slides (books $ amount, total, 82/79% share, month) against the script output. Owner: Amara (approver) or Chen as reviewer. 

The van-repairs error would be caught by check 1 (category against grant letter) and should also be visible in check 2 once the category is corrected. Check 3 would catch a document/slides mismatch but not the original wrong category.

### Part B — Whose name is on it? (1 point)

- The report should go from a **charity-owned mailbox** (e.g. reports@booksforall.org / treasurer@booksforall.org), not Bilal's personal address.
- The bank access used by the setup should be a **read-only** connection/download permission for the charity bank account data (or a read-only export Bilal uploads to the agreed folder). It may read/download statements/lines; it may not pay, transfer, change payees, or edit the bank.
- **Setting, not a sentence:** mailbox/send permission is granted only to the approved sender account/workflow; bank credential is read-only; the worker has no send/payment credential. A sentence like "please don't send" is not enough.

### Part C — Whose word does the worker take? (2 points)

**Approval (word for word):** "I approve Books for All Monthly Donor Report — March 2027, version 2 (dated 2027-04-08), books spending $31,600.00 of $40,000.00 (79%), for sending to the 12 donors and the foundation. — Amara, Chair."

- **Who else may approve:** one named backup (e.g. Bilal only if Amara has delegated in writing for that period), but not the person who prepared the numbers alone; approval must be in the agreed record/channel.
- **Where:** in the charity's shared record (approval log/shared drive record), tied to the exact file version.
- **If nobody who may approve is there:** do not send. The report waits; a draft can be prepared, but only a named approver can release it. If urgent, use a pre-named backup approver with the same written approval format.

### Part D — The setup (3 points)

1. **Table**

| The need | The part you choose | What you put in it |
| --- | --- | --- |
| Rules for this charity | Instructions / policy note in the shared workspace | Grant rule (80% to books), grant-letter definitions (moving books = fuel/van hire/drivers' pay; repairs = other costs), inputs, draft-only, who approves, no sending by worker |
| The method for sorting a payment into *books* or *other costs* | Skill + classification rules/corrections file | Step-by-step sorting method, grant-letter examples, "repairs are other costs" rule, corrections file for confirmed fixes |
| The month's files | One shared drive/folder (named by month) | Bank lines export, books-given list, classified-payments file, corrections, draft report/slides outputs |
| The sorting and adding of 300 payments | Script / spreadsheet formula checked by results | Script reads bank lines + rules/corrections, totals books/other/percent, flags unknowns; person reviews flagged items |
| The report itself | Template/report generator (doc + slides) from one checked figures source | One figures output feeding both document and slides; month, totals, percent, source file names |
| The time it runs | Scheduled routine/task (or calendar + runbook) | First working day monthly; reads current month's folder; produces draft only for review |

(Team plan/projects note: if projects are not offered, keep files in a shared drive/folder and put instructions/skill in the shared workspace/channel; same method, different container.)

2. **Bank lines location:** Put the bank-lines export in the charity's shared month folder (read-only after upload), not only on Bilal's laptop. Reason: the monthly run must read the same current file without Bilal; anyone covering can find it; the audit trail is kept.

3. **Van repairs found a week later (step by step):** 
   - Record the error as a confirmed correction (payment ID/date/amount: $1,200 van repair misclassified as moving books; correct category = other costs) in the corrections/classification file.
   - Change the classification in the source data/corrections file (not by hand in slides only).
   - Re-run the script/setup to regenerate the figures and both outputs (document and slides) from the corrected source.
   - Bilal/Chen checks the new figures ($31,600 books, $40,000 total, 79%) against the corrected bank line and grant rule.
   - Amara gives a new approval naming the corrected version/date/figures.
   - Send a correction notice to the foundation officer (and other donors if needed) from the charity mailbox: state that the earlier March report overstated books share (82%) because a $1,200 van repair was wrongly classified; corrected figure is 79% ($31,600 of $40,000); attach the corrected approved report/slides version and date. Do not leave the old wrong figure unexplained.

### Part E — What stays with people? (1 point)

**Setup does:** collect/read the month's files from the agreed folder; apply sorting rules/corrections; total and calculate the books share; draft the document/slides; flag unknown payments; keep a run record.

**Person must still do:** upload/confirm the right bank-lines export; decide unclear categories against the grant letter; confirm corrections; review totals and donor-facing wording; approve the exact version; send the report; handle corrections with donors.

I would **not** let the setup send the report by itself. The report goes to donors/foundation and includes a compliance-sensitive percentage (80% rule). A wrong classification or wrong file could cause real harm. A named person must approve the exact version before release.

### Part F — What your design still trusts (1 point)

1. **Trusts Bilal/the uploader to provide the complete, correct bank-lines export.** Removing this trust would cost: direct read-only bank integration or a second independent export/reconciliation process, with more setup and access control.
2. **Trusts the approver (Amara) to actually review the figures and category exceptions before approving.** Removing this trust would cost: stronger enforced checks (mandatory checklist, independent reviewer, locked workflow that blocks send without recorded checks), more time and process.

## Answers to the case's questions for discussion

### Core

1. **17 hours to 25 minutes:** The setup removed/reduced repeated copying, manual matching work, and rebuilding the same outputs from scratch (sorting/copying/totalling/reformatting). It made review shorter because figures were already structured. It left as it was: getting the right source files, judging unclear cases, approving, and communicating with the client. Time went into repeated manual handling, not the final judgment.
2. **Two parts and what would go wrong:** Without the **corrections/confirmed-matches file**, last month's hand fixes would be lost and old errors would return. Without the **script/checked calculation step**, totals could drift and nobody would know which figure was right.
3. **Rule behind both:** Never fix a number by hand in a downstream output; fix the source/correction and rerun so every output comes from the same truth. A hand fix is only right as a temporary note while the source is corrected, never as the final published number.
4. **What each approver could know:** Nisha/Sana could know which files/version were used, what the totals/checks showed, which items were flagged, and that they reviewed the exact output before approval. They knew it from the run record, checks, and the named file/version — not from trust in the AI alone.
5. **Wrongly designed test:** checking only a tiny convenience sample (or only rows that already looked right) was weak. Every reconciliation approval needs independent evidence: totals tied to source records, a check of exceptions/unmatched items, and a person-reviewed sample that includes risky cases.
6. **Friday evening:** I would tell Walter the draft can be prepared automatically, but I will send only after a named person approves the READY version. I would charge a setup fee plus a smaller monthly review/run fee (not just "half hour"). What could still go wrong: a wrong source file could be used; the reviewer catches it by checking run date/inputs/totals before approval.

### Optional (brief)

7. If files were only on Hamza's laptop, Wednesday's run/cover would fail when he was unavailable.
8. Things that must last: instructions, corrections/approved rules, and the final outputs/approval record — saved in shared drive/project records, not the borrowed desk.
9. One run is not enough; add a consistency check that all outputs match one figures source.
10. Twenty of 3,395 is too small and biased; it can miss systematic errors.
11. Stale download was a setup/process mistake (input control), fixed by naming/checking the latest source and run date.
12. Not just Google Docs with AI: editor helps draft text, but doesn't enforce source-of-truth, checks, approvals, rerunnable pipeline.
13. Nisha: "You pay for a checked, accountable result, not minutes." Walter could reply: "If it is automated, ongoing price should reflect lower effort."
14. Fast damage: wrong rule/file produces wrong reports quickly; stop with checks, approvals, and scoped permissions.
15. Instruction changes need owner review, version history, and named approval.
16. Northgate setup is a managed worker/setup stage; still missing stronger enforced controls/monitoring.
17. Outlived desk: source files, scripts/skills, instructions, outputs, approvals — stored in shared systems.
18. Words-only rules: "don't send / be careful." Backed by settings: no send credential, read-only access, limited permissions.
19. For my own recurring job: define good-work checks, whose name is on it, whose approval counts, and what must be saved in records.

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

- **What I learned:** A reusable setup is stronger than one good chat because the files, rules, script and corrections make the same month-end job repeatable.
- **What was hard and how I got past it:** The hardest part was making the script follow the "exact match or confirmed correction" rule without guessing; I got past it by testing the report totals against the checked Step 04 figures and then rerunning after one correction.
- **What I will learn next on my own:** How to package this setup so another person can run it safely with clear approval and handoff.

## Time spent

About 3.5 to 5 hours (reading, building the setup/script, running checks, and writing notes on the opencode route).