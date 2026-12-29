# Step 06: A Second Opinion and the Human Check — Notes

- **Date:** 29 December 2026
- **App and route:** opencode with a free model (`deepseek-v4.1-flash-free`) — core path, free-equivalent route. There are no Claude project threads or ChatGPT on this route, so the writer and reviewer rounds ran as separate passes in opencode, and the second opinion was a fresh, role-separated reviewer pass (saved in `work/chatgpt-review.md` with its first line naming the app). No separate AI vendor reviewed it.

## What I made

- `work/goal.md` — the goal and five-criterion grading guide, written before the first draft.
- `work/bank-summary.md` — the final one-page summary for Copperleaf's bank, as of Monday 2 November 2026.
- `work/rounds.md` — the grades, quoted lines and changes from Round 1 and Round 2 (two rounds; stopped when every criterion was at least 2).
- `work/chatgpt-review.md` — the second-opinion review, with each point marked accepted, rejected or checked.
- `work/fact-check.md` — all 43 figures and claims traced to their sources and confirmed, ending "Checked by Noor-ul-ain001, 29 December 2026".
- `work/Bank summary.docx` — the local Word doc made word for word from the checked summary, and `work/bank-summary.pdf` — its one-page PDF copy for the bank (checked: 1 page, same figures as the summary and fact-check).

**Final figures in the bank summary:** total still open **36,878.25** across **40** invoices; overdue (1 to 90 days) **17,765.64**; not yet due **18,028.55**; bands **12,441.91** (1–30), **3,908.97** (31–60), **1,414.76** (61–90), **0.00** (over 90); disputed **1,084.06** on its own line; largest exposure **Harbourline Hotels Group 10,211.79** against a **25,000.00** limit (**40.85%**).

## What each reviewer caught that the others didn't

- **First reviewer (Claude side, Round 1):** the age-band table did not add up to the stated total (35,794.19 instead of 36,878.25) because the disputed **1,084.06** was missing from it; it also caught the missing credit-limit comparison, the incomplete policy description and the vague sources.
- **Second reviewer (fresh opencode pass):** the summary described the policy in general but did not apply it to the date. It caught that **INV-4141 (72 days)** meets the section 4.1 hold trigger and that a **final notice is due for INV-4141 and INV-4161 (58 days)** under section 5.1. Only this reviewer raised that.
- **Human check (me):** caught that the derived percentage was written **40.8%** (one decimal) while the goal requires every figure to two decimal places; changed it to **40.85%**. I also confirmed the total and overdue total by addition, verified Harbourline's balance and limit, and checked every policy claim against the policy sections.

## Answers to the case's questions for discussion

### Core questions

1. **What problem was Nisha really trying to solve: money, her career or the fear of AI? Can one book solve all three?** All three were mixed together. She earned well but spent more than she earned, she wanted to move from IFRS to US GAAP work with international firms, and she was worried that AI would replace accountants. Writing the book was a way to learn US GAAP and prove she had learned it. One book cannot solve all three by itself: at the end she had a 25-chapter plan and 15 sources, not a finished book, and no income yet. It could help her career and confidence, but it is not a reliable fix for her spending or the AI fear on its own.

2. **Claude gave its own work 9.5. ChatGPT gave the same work 8 and 7. Which score would you trust, and why?** I would not trust either score as a fact. A grade is an opinion, and the two AI reviewers saw the work differently: Claude was marking its own draft, while ChatGPT read version 3 without seeing Claude's grades and used a different judgment. The lower, independent score is more useful as a warning to look closer, but what settles the question is a person checking each factual claim against an official source. In our Copperleaf summary the same rule applied: the round 2 grades did not stop me finding that the number needed two decimals.

3. **Which decisions in this case did Nisha make herself? Which made the biggest difference?** She set the direction (IFRS to US GAAP), cut the scope to a preface and table of contents, added her personal reason and plain-English reader need, corrected the "inventory/stock" mistake, accepted Claude's correction about principles and rules, required official sources, chose the title, set the rules for Claude's solo rounds (no new chapters, two or three standards, only checkable accuracy), filtered ChatGPT's 27 points (20 accepted, 3 with changes, 4 not now), made her own final edits, checked 11 facts plus one judgment call, and declared the work final. The biggest difference came from her human checks, especially **cutting the scope before grading** and **filtering the second opinion and checking the facts herself**. Those kept the work true and on the direction she wanted; the AI only wrote and suggested.

4. **The AI tools kept adding more than Nisha asked for. Why might this happen? How did Nisha keep control?** AI models tend to be helpful and expansive: they add related sections, more examples, more sources and more detail. Claude's first answer was 2,470 words with 25 chapters and appendices; later ChatGPT also suggested adding content and new facts. Nisha kept control by reading before grading, cutting back to two parts, giving explicit rules before the solo rounds (no new chapters, a small list of standards), filtering every review point instead of pasting it through, setting four rules for the review, requiring new facts to be checked, and making the final edits herself. She still had to watch length and scope repeatedly.

5. **What should Nisha do next: write the whole book with the same method, change the method, or start the company? Use evidence from the case, and name the risks.** I would **start the company with one small paid piece of work first, and change the method before scaling it**. The evening showed the method can produce a solid plan quickly (1 hour 40 minutes for six versions, 15 sources), but it never reached 9.5 in every area, the draft grew from 1,531 to 2,599 words, and she ended with a plan, not a book or income. A small client job (for example, helping one foreign client move accounts from IFRS to US GAAP) would test whether the market will pay, earn money toward her bills and prove her skill. Risks to name: money (subscriptions of about Rs 60,000 a month plus her time), accuracy (AI text still had unverified standards and two true facts were left out), quality drift when simplifying, scope creep, client confidentiality and data care, and the risk that the book or service does not sell. If she returns to the book, she should use stricter limits on length and rounds and keep the human fact check.

### Optional questions (brief)

6. Going straight to step 2 would have made her grade a draft she did not ask for: wrong scope, the "inventory/stock" mistake and missing plain-English needs would have been treated as the baseline.
7. "Simple" matters more for a general reader who has to act (customer instructions, safety notes); "precise" matters more where technical accuracy carries legal or financial consequences. Usually precise terms can be kept with a short plain explanation.
8. Better to leave out a true fact than include an unchecked one: the summary stays true, but less complete. If the fact matters, someone must check it at the source.
9. A book planned with AI does not prove expertise by itself. An employer would also want to see her explain the standards without AI, solve real client problems, show verifiable work and references, and take responsibility for the judgment.
10. Managing AI helpers is not the same as being a CEO. She still needs to win clients, price work, manage cash flow, handle legal and confidential data risks, make strategy and people decisions, and be accountable for the result.
11. I agree. In receivables work, the point is not building an app; it is solving a problem such as matching payments, ageing debt or drafting reminders accurately, with a person checking the output.
12. Nisha's rules were words in a chat, not locks enforced by the tools. Claude stopped at 9.3 even though told to repeat to 9.5, and she had to re-prompt to stop extra content. This is why Step 05's three layers matter: instructions ask, permissions prevent, and verification checks afterwards.
13. The lasting work lived in saved files — the six version files, ChatGPT's review file, the practical log and sources; the chats themselves lived only in the apps. If a chat had been lost, she could rebuild from the saved versions, notes and sources, but not from memory of an unrecorded chat.
14. A writer thread and a separate reviewer thread would make independence cleaner and easier to track, because the reviewer would not see the writer's drafts or grades. Nisha would still have to write the goal, decide scope, filter the review, check facts and say when the work is finished.

## Time spent

About 3 hours on the core path (reading, goal and rounds, second-opinion pass, fact-check, Word/PDF copy and notes).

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

- **What I learned:** A good grade from one AI is only an opinion; a fixed goal, an independent review and my own fact check against the source are what make a summary for a bank trustworthy.
- **What was hard and how I got past it:** Keeping every figure both right and clearly reconciled was hard; I got past it by recording the round changes and building a 43-line fact-check table that traced every figure and policy claim to its source.
- **What I will learn next on my own:** I will learn how to run a longer client job overnight, so the work is drafted while I am away and checked before anything is sent, in Step 07.
