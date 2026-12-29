# Copperleaf Supply — Receivables desk sheet

**For:** Rosa, Finance Manager · **Date:** Monday 2 November 2026 · **Route:** opencode (free model), local folder on my computer

## Where the work runs

- The work runs in an **opencode** session on my Windows computer, in my local clone of the bootcamp at `C:\Users\user\OneDrive\Desktop\New folder\ai-at-work\learn-ai-at-work`. opencode is the **harness**: it reads files, uses tools and keeps track of the job.
- This is not a cloud session. On a **borrowed cloud desk**, a job runs in a temporary workspace in the cloud that is cleared when the job ends; anything worth keeping must therefore be saved to a lasting folder (my repo folder, then my fork on GitHub).
- The results I keep are written into the step's `work/` folder on my computer. They reach GitHub only when I review them in GitHub Desktop and commit, tag and push.

## What it can reach

- **Working folder:** this local clone of `learn-ai-at-work` (the path above). Reading (`read`, `glob`, `grep`) is allowed; because `read` is allowed for all paths, it could also read another path on my computer by absolute path, so reading is not locked to the folder. Every edit and every shell command asks for my approval first.
- **No connectors or MCP servers:** opencode has no connected email, calendar, Google Drive, GitHub or other apps. Sharing is disabled (`"share": "disabled"`). It has public web search/fetch tools, but those are set to ask before use. It has no email tool, so it cannot email a customer by itself.
- **Limits configured in `~/.config/opencode/opencode.json`:** `edit` and `shell` are **ask** (I approve each one); `git commit`, `git push`, `git tag`, `sudo` and subagents are **deny**; no GitHub connector, so it cannot write to my fork. A shell command that tries to send email would need my explicit approval, which I do not give.
- **What I turned off:** nothing needed turning off — no connectors were configured on this route.

## What it may never do

- **Never send, email, message, pay or delete anything, and never contact a customer.** It may only draft, and drafts go in the step's work folder. If a task seems to need any of those actions, it must stop and ask me. (Loaded for every opencode session from my standing instruction in `~/.config/opencode/AGENTS.md`.)
- Never commit, push, tag or open a pull request; I do that in GitHub Desktop.
- Never change README.md files, anything in `copperleaf/`, or other bootcamp-owned files. Never upload real personal or bank data; customer bank details are never uploaded (policy 10.2).
- Before a big job, show me the plan and wait for my go-ahead.

## Who signs

- **Rosa, the Finance Manager, signs anything that goes to a customer.** Policy **5.3**: "No reminder may be sent by any tool automatically. A person reads and sends every customer message."
- Policy **10.4**: "Every piece of work an AI tool prepares is checked by the person who uses it, who stays responsible for it."
- Policy **11** sets who may approve what: the Finance Manager signs and sends the 45-day final notice; approves credit holds, overpayment refunds and credit notes up to 2,500; the Owner approves credit limits above 10,000 and write-offs above 250 (the Finance Manager recommends those). For this desk, the second signature before anything leaves the company is always a person's — Rosa's.
