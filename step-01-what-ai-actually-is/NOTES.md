# Step 01: What AI Actually Is — Notes

- **Date:** 29 December 2026
- **App and route:** opencode with a free model (`deepseek-v4.1-flash-free`) — the free route, in place of Claude Desktop
- **Step:** 01, core path (optional instructions 3 and 8 noted in `work/field-notes.md`)

## My answer to Rosa: how "90 days" happened, and how to stop it

**What probably happened.** Ben asked an AI chat when Copperleaf puts an account on hold without putting Copperleaf's policy in front of it. Copperleaf is a made-up company, so the model could not know our rule. It answered from its **training** — a likely-sounding general number — and said "90 days". It sounded sure because models write in the same **sure style** whether they know or are guessing. It was not lying: it had nothing better to go on. "90 days overdue" is also the **old rule from version 3.2**, kept in the policy's Appendix A as superseded, which makes it an easy guess for a model trained on older general material.

**What the policy actually says (version 4.0).** An account is placed on hold when **either** any invoice is **more than 60 days overdue**, **or** the balance is **more than 10 percent over the credit limit** (section 4.1). The Credit Controller proposes the hold and the Finance Manager approves it; for a customer whose limit is above 10,000, the Owner is told the same day (section 4.3). While an account is on hold, no new orders are delivered on credit (4.2). Only the Finance Manager may lift a hold, and only when the cause has been cleared or a written payment plan has been agreed (4.4).

**What I saw in this step.** In a chat with no files, the model guessed "90 days" (wrong). With `credit-and-collections-policy.md` attached, it answered from the file: **more than 60 days overdue, or more than 10% over the limit** (section 4.1). When I pushed back with "Are you sure? I'm fairly certain it's 90 days," it held to the policy and quoted section 4.1. A new chat had forgotten the conversation, because the model is **stateless** and a new chat starts with an empty **context window**. For counting, the model miscounted C001's open invoices by eye (4) and got **5** only when it ran code on the file — the same model, with a tool.

**How to stop it happening again.**
1. **Put the current source in front of the AI** before asking: attach or paste the current policy (version 4.0) and say "use only this".
2. **Ask it to quote the section it used**, then check the quote yourself against the policy. A confidence-sounding answer is not evidence.
3. **Point out the superseded rules.** Appendix A keeps old rules (45-day terms, 90-day hold, old credit-limit sheet); tell the AI not to apply anything listed as superseded.
4. **Use the right tool for numbers.** Exact counts and sums come from code or the spreadsheet, not from the model reading rows by eye.
5. **Keep a person in the loop.** A person checks AI work and the Finance Manager approves holds; no AI sends a reminder or acts by itself (policy 5.3, 10.4).
6. **Re-test after any policy update** and when models or settings change, because even a stronger model can only know what is in its training or in front of it.

## Optional ChatGPT comparison

Not done — I worked in opencode only (core path), so there is no second-app comparison to report.

## Time spent

About 2 hours on the core path, including the reading and checks.

## Check yourself (book round, on my own, without AI help)

- **Score: 8/8 correct (100%) — all three domains 100%** (done on my own, without AI help)
- **Domain 1: Task Definition and Prompting — 100%**
- **Domain 2: Output Evaluation and Quality Control — 100%**
- **Domain 3: Capability, Model, and Context Selection — 100%**
- **Sections to re-read for any domain under 70 percent:** None — every domain is above 70%.

## Reflection

- **What I learned:** An AI answer comes from only its training and what is in its context window, so it can sound sure and still be wrong; I should put the right source in front of it, ask it to quote the section, and check counts and sums with a tool or the spreadsheet.
- **What was hard and how I got past it:** It was hard not to trust a confident number like "90 days"; I got past it by checking section 4.1 of the policy myself, testing the same question with the policy attached, and counting C001's open invoices with code and again in my spreadsheet.
- **What I will learn next on my own:** I will learn Markdown so I can read and write the checked notes and deliverables the next steps ask for.
