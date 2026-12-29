# Step 02: Markdown: One Page, Checked — Notes

- **Date:** 29 December 2026
- **App and route:** opencode with a free model (`deepseek-v4.1-flash-free`) — free route, core path
- **Optional ChatGPT part:** not done

## What I learned about Markdown

- Markdown is plain text with a few marks for shape: `#` for a heading, `-` for a bullet, `**bold**`, and `|` for a table. The app **renders** those marks as a neat page, but the same text in a plain text box (like Notepad) shows the marks themselves.
- A Markdown file is easy for an AI to read and quote back, because its headings and numbered rules show the structure. A policy written as Markdown with clear section numbers is easier for a model to follow than a vague wall of text.
- The marks can look right while a line is wrong: a clean page can drop a condition, change a number or pull in an old rule. So I checked every bullet of the summary against the policy, one line at a time, and put the policy section next to each bullet so anyone can trace it.
- The trap in this policy was Appendix A: it lists superseded rules (45-day terms, 90-day hold, the 2025 credit-limit sheet, the old 1,000 credit-note limit). A summary must use only the current version 4.0 rules and leave the old ones out.

## Files made

- `work/credit-policy-summary.md`: the one-page summary with version, effective date, owner, headings for each topic, one rule per bullet, and the policy section in brackets at the end of every bullet.
- `work/policy-check.md`: one row for every bullet, with the section cited, the policy's own words quoted, and my Match? check. All bullets matched; no corrections were needed and nothing comes from Appendix A.

## New-chat test (instruction 7)

I gave a fresh chat only `credit-policy-summary.md` and asked three questions. Results checked against the full policy:

1. **When is an account put on hold?** → More than **60 days overdue**, or the balance more than **10 percent over** the credit limit (policy 4.1). **Right.** Both halves of the rule are there; the old 90-day rule is not.
2. **Who can approve a credit note of 1,800?** → The **Finance Manager**, because the Credit Controller can approve only up to 500 and the Finance Manager up to 2,500 (policy 6.3). **Right.** 1,800 is above 500 and up to 2,500.
3. **What are the payment terms?** → **30 days from the invoice date** (policy 2.1). **Right** — not the old 45 days from Appendix A.

The summary alone was enough for the new chat to answer all three correctly, because each rule carries its section and no superseded rule is in the file.

## Time spent

About 1.5 hours on the core path (reading, summary, line-by-line check and new-chat test).

## Check yourself (book round, on my own, without AI help)

- **Score: all correct (100%)** (done on my own, without AI help on 29 December 2026)
- **Domain 1: Task Definition and Prompting — 100%**
- **Domain 2: Output Evaluation and Quality Control — 100%**
- **Domain 3: Capability, Model, and Context Selection — 100%**
- **Domain 5: Configuration and Knowledge Management — 100%**
- **Sections to re-read for any domain under 70 percent:** None — every domain is above 70%.

## Reflection

- **What I learned:** Markdown is plain text with simple marks for headings, bullets and tables, and a neat summary is only trustworthy when every line is checked against the source and carries its section number.
- **What was hard and how I got past it:** Keeping the summary to one page without dropping conditions like "or 10 percent over the limit" was hard; I got past it by checking each bullet against the policy line by line and confirming that no old Appendix A rule slipped in.
- **What I will learn next on my own:** I will learn how to hand an AI a whole job with a clear brief and check the result, in Step 03.
