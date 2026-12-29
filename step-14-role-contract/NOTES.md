# Step 14: The Role Contract — Notes

- **Date:** 29 December 2026
- **App and route:** opencode (free model) — core path. Instruction 2 (➕ quiz) skipped. No ChatGPT. Second opinion was a fresh independent opencode reviewer pass saved as `work/chatgpt-contract-review.md`.

## One prompt I changed (and why)

I changed instruction 4 by adding: "For every never/escalate action, cite the policy section."  
**Why:** the Step 14 checklist requires policy-grounded limits (especially person-only actions under section 11 and no-send/bank rules), and I wanted the contract to be checkable line by line.

## Open questions for Rosa

- Who is the backup owner/approver when Rosa is away? (No informal delegation by chat/text.)
- What is the exact approval record for each run (who approved, which version/file, when)?
- Which file/source is the real ledger of record vs. weekly CSV extracts?
- What is the production trigger/schedule (weekly file arrival, first working morning, timezone)?
- Which checks/scorecard must pass before the worker goes live?
- Where will `corrections.csv` and approval records be stored and versioned?

## Check yourself (book round, on my own, without AI help)

_This round is to be done by me on my own after finishing the step, without AI help. I will fill these scores in after I do it._

- **Score:** _[to be filled after my unaided Check yourself round]_
- **Domain 1: Task Definition and Prompting — _[to be filled]_**
- **Domain 2: Output Evaluation and Quality Control — _[to be filled]_**
- **Domain 3: Capability, Model, and Context Selection — _[to be filled]_**
- **Domain 4: Workflow Design and Integration — _[to be filled]_**
- **Domain 5: Configuration and Knowledge Management — _[to be filled]_**
- **Domain 6: Responsible Use, Data Protection, and Governance — _[to be filled]_**
- **Sections to re-read for any domain under 70 percent:** _[to be filled after the round]_

## Reflection

- **What I learned:** An AI Worker needs a role contract like a job description: clear owner, clear limits, and clear checks.
- **What was hard and how I got past it:** It was hard to separate what the worker can draft from what only a person may do. I got past it by mapping every action to a rung and checking it against policy section 11 and the no-send/bank rules.
- **What I will learn next on my own:** How to run this worker on a steady 10-80-10 rhythm so human review happens at the right points.

## Time spent

About 2.5 to 3.5 hours (core path, opencode route).