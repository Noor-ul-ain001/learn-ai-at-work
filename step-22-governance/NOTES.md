# Step 22: Governance and Responsible Use — Notes

- **Date:** 2026-12-29
- **App and route:** opencode (free model) — core path. Second opinion saved as `work/chatgpt-policy-review.md` with first line naming opencode independent pass (no ChatGPT). Settings check is opencode/local plus Claude settings checklist.

## Prompts I wrote myself (Construct)

1. "Rate these 6 receivables uses (reminder list, decide holds, score creditworthiness for limits, summarise emails, reply directly to customers, rank overdue customers) as appropriate / with review / inappropriate. For each give deciding factor, human check when needed, and who is affected including left-out people. Use 10.1 and vendor policy check. Save in work/governance-record.md. Never commit or push."
2. "Add Data section using 10.2 and policy 10: what weekly run needs, what it doesn't, what must never go in (bank details), contact handling, and approve/reject each route (upload, connector, paste) with who approves. Never commit or push."
3. "Make work/de-identified/customers-for-analysis.csv from copperleaf/customers.csv keeping only customer_id,type,credit_limit,payment_terms_days,account_status; remove name/contact_role/contact_email. Write work/de-identify-check.md explaining removals (policy 10.2). Never change original. Never commit or push."
4. "Add Knowledge owners and Before it leaves sections: owners/approvers/takedown for 5 KSoR concepts and signer/opener for every outward output (policy 5.1/11). Never commit or push."
5. "Add The first hour section for bank details pasted into AI chat by mistake: 5 steps, who told, policy/training/lapse. Never commit or push."
6. "Write one-page work/ai-policy-for-the-bank.md from Amira in plain words. Every statement must match governance-record and policy section 10. Claim nothing we haven't done. Never commit or push."
7. "Update role-contract.md to Draft 9: add Governance Record under What bounds it and change log line (today, Rosa pending). Change nothing else. Never commit or push."

## Checked
- De-identified CSV opened: no names, no emails, no bank details. Original unchanged.
- Bank policy statements checked against governance record and policy 10.
- Vendor policies checked (Anthropic AUP, OpenAI Usage Policies) for credit/access decisions.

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

- **What I learned:** Governance is practical: rate the use, limit data, name owners/signers, and have a first-hour plan.
- **What was hard and how I got past it:** The creditworthiness scoring case looked useful but was high-stakes. I got past it by using the five screens and vendor-policy risk and rating it inappropriate.
- **What I will learn next on my own:** How to diagnose a real worker failure and choose the right layer to fix.

## Time spent

About 4 hours (core path, opencode route).