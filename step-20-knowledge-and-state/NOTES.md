# Step 20: Context, Memory, Knowledge and State — Notes

- **Date:** 2026-12-29
- **App and route:** opencode (free model) — core path. No Claude project UI, no connector UI, no Claude Memory settings UI. Project setup, connector test (7a), and memory review are recorded honestly as **simulated** for this route. No ChatGPT.

## One prompt I changed (and why)

I changed instruction 3 by adding "Do not use Appendix A as a current rule; include Appendix A only as 'do not apply' history if needed, and cite current section numbers."  
**Why:** this prevents the old 45-day/90-day rules from leaking into the KSoR concepts.

## What I checked myself

- Compared each concept line by line against `copperleaf/policies/credit-and-collections-policy.md` v4.0 (sections 2-7, 11). No Appendix A rule used as current.
- Confirmed The Lantern Room limit = 7,000 in `copperleaf/customers.csv` (C015).
- Confirmed only stable concepts are marked stable with owner/approval/date.
- Reminder-schedule version history: v1 deprecated (practice), v2 practice 10-day deprecated, v3 restored to real 7-day rule.

## Simulated parts (opencode route)

- Claude project creation / project knowledge upload: simulated in `work/project-setup.md`.
- Connector (Google Drive/OneDrive) setup: simulated in `work/memory-and-sources.md`.
- Claude Memory settings review and incognito test: simulated/route-appropriate note in `work/memory-and-sources.md`.

## How the apps compared

ChatGPT not used (optional). N/A.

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

- **What I learned:** A worker needs one approved source of truth (KSoR) with owner/version/approval, not mixed old files or memory.
- **What was hard and how I got past it:** It was easy to let old rules (45 days / 90 days) slip in. I got past it by checking every concept against policy v4.0 sections and keeping Appendix A as "do not apply".
- **What I will learn next on my own:** How to make recurring work run safely on a schedule with a clear stop condition.

## Time spent

About 4 to 5 hours (core path, opencode route; connector/memory/project UI simulated).