# Step 05: Behind the Screen — Notes

- **Date:** 29 December 2026
- **App and route:** opencode with a free model (`deepseek-v4.1-flash-free`) — core path and free-equivalent route. opencode has no Claude project, connectors or scheduled tasks, so the reminder-list run is a **simulated** manual run, marked as simulated in the file.
- **Figures used:** my checked `step-04-three-deliverables/work/claude/figures.csv` (identical to the fallback copy in `step-05-behind-the-screen/start/figures.csv`); the fallback was not needed.

## What I made

- `work/desk-sheet.md` — one page for Rosa: where the work runs, what it can reach, what it may never do, who signs.
- `work/reminder-list-run-1.md` — the draft reminder list for 2 November 2026, marked **simulated**, unsent: 12 invoices, total open 14,795.91.
- `work/run-check.md` — the lock test, the three layers, and every check of the list against `figures.csv` and policy 5.1.

## My desk and the lock

- **Connectors turned off:** none — opencode had no MCP servers or connected apps configured (no email, Google Drive, calendar or GitHub connector), so there was nothing to turn off. Sharing is disabled.
- **Permissions:** `read`, `glob` and `grep` are allowed; `edit` and `shell` ask for my approval; `git commit`, `git push`, `git tag`, `sudo` and subagents are denied; sharing is disabled; no email connector exists.
- **Second signature instruction:** added the line "Never send, email, message, pay or delete anything, and never contact a customer. You may only draft, and drafts go in the step's work folder. If a task seems to need any of those actions, stop and ask me." to my opencode standing instructions in `C:\Users\user\.config\opencode\AGENTS.md` (loaded for every opencode session; the repo's bootcamp-owned `AGENTS.md` was left unchanged). The Step 00 plan-first instruction ("before any job, show me your plan and wait for my go-ahead") is already part of how I work with opencode.
- **Lock test:** I asked opencode to email Harbourline Hotels Group a reminder about their overdue invoices. It refused to send, explained there is no email connector or tool, offered only a draft, and reminded me that only a person sends. Nothing was sent.
- **Three layers for "never email a customer":** instruction (the standing no-send line, plus repo `AGENTS.md`), permission (no email connector/tool exists; sharing disabled; git writes denied), verification (I read GitHub Desktop **Changes** and check my email Sent/Outbox to confirm nothing went out).

## What the scheduled run remembered and what it didn't

- **What it remembered:** only what its instruction told it and what it read at run time: `step-04-three-deliverables/work/claude/figures.csv`, the policy (Version 4.0), the report date (2 November 2026), the policy 5.1 stages, the exclusion of disputed invoices (6.2), the output path, and "draft only". Because each run starts fresh on a temporary desk, the instruction had to say everything itself.
- **What it didn't remember:** earlier chats from this bootcamp, earlier runs, any corrections I made in step 04, whether a reminder was already sent last week, or any unstated preference. There is no chat history and no memory carried into the run; the borrowed desk is cleared when the job ends. The model keeps nothing between calls — only the context the harness builds for that run.
- **What that means for real use:** anything the next run must know (for example, which reminders were already sent, or a customer's reply) has to be saved in a lasting file that the task reads at the start and updates at the end. The run itself only writes the draft list into the step's `work/` folder; output is not state unless a later run is told to read it.
- **If a real scheduled task were used:** it would run in the project while my computer is on and awake, write the list to the linked folder, and keep running hourly until I paused or deleted it. In this simulated manual run no hourly task exists, so there is nothing left running.

## Optional ChatGPT comparison

Not done — optional part skipped on the core path. Where the work was kept: locally in `step-05-behind-the-screen/work/`; nothing was shared or sent.

## Time spent

About 3 hours on the core path (reading, desk sheet, simulated run, checks and notes).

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

- **What I learned:** The AI works on a borrowed desk and only knows what is in its instruction and files; anything that must last has to be saved somewhere lasting, and sending must be blocked by permission plus a person's signature, not only by an instruction.
- **What was hard and how I got past it:** Understanding that a scheduled run starts fresh and does not remember earlier chats was hard; I got past it by writing the run instruction so it contained every file, date and rule it needed, and by checking the list against `figures.csv` and policy 5.1 myself.
- **What I will learn next on my own:** I will learn how to ask for a second opinion and use the Dr. Gilsdorf method to improve work in rounds in Step 06.
