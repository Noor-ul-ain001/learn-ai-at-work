My guess (before seeing split proposal): Start 1,4,5 first (independent). Wait for 2 until 1 is done. Wait for 3 until 2 is done.

# Step 15: The 10-80-10 Operating Rhythm — Notes

- **Date:** 29 December 2026
- **App and route:** opencode (free model) — core path. No Claude coordinator/Overview pane, no ChatGPT. Instruction 8 split was simulated as a proposal + my check + local draft outputs; marked simulated where needed.

## One prompt I changed (and why)

I changed instruction 4 by adding "Use only the files named in first-10.md and do not use any other source."  
**Why:** the first 10 percent set scope; repeating it in the run prompt reduces the chance the worker guesses or pulls extra files.

## Before and after (same one line)

- **Before (one-line run, no policy/project setup):** `work/one-line-run.md` — generic reminder draft, included disputed INV-4199, no stages, no DRAFT/NOT SENT, no policy checks. Failure = **skipped first 10 percent**.
- **After (with first-10 + contract + named sources):** `work/rhythm-run/reminder-list.md` — staged reminders, disputed excluded, unconfirmed payment flagged, DRAFT/NOT SENT, sources named. The project/setup supplied scope, authority, review contract, and policy/file context.

## Split plan (instruction 8)

- My guess was mostly right. The coordinator proposal also made 1,4,5 first wave and 2->3 dependent. I corrected Job 4 to note balances should include payment/correction effects when available.
- See `work/split-plan.md` and `work/split-run/`.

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

- **What I learned:** Good AI work comes from a rhythm: clear first 10, hands-off middle, evidence-based final 10.
- **What was hard and how I got past it:** The hardest part was spotting hidden dependencies in the Monday split. I got past it by asking "which job needs another job's result?" before approving.
- **What I will learn next on my own:** How to see the full AI Worker architecture as one picture (instructions, tools, knowledge, approvals, logs).

## Time spent

About 4 to 5 hours (core path, opencode route, simulated split).