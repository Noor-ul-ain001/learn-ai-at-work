# Step 16: Move test — if Copperleaf moved vendors tomorrow

_Date: 29 December 2026._

## The test (chapter 4.6)

If Copperleaf moved the Receivables Worker from this app/runtime to another vendor's app tomorrow, what happens?

| Item | Keep / Lose / Set up again | Why |
| --- | --- | --- |
| `copperleaf/` source files (invoices, payments, customers, policy, emails) | **Keep** | Owned files in the repo/folder. |
| Role contracts (`step-*/work/role-contract.md`) | **Keep** | Owned Markdown files; portable. |
| Skills (`SKILL.md` files), instructions, corrections.csv, reports, NOTES | **Keep** | Owned files in repo. |
| Git history / tags / approvals in commits | **Keep** | Owned record in GitHub repo (if pushed). |
| Draft outputs in `work/` folders | **Keep** | Owned files. |
| opencode/Claude chat history | **Lose** (unless exported) | Rented/runtime/channel history. Not the system of record. |
| Vendor memory/personalization | **Lose / not relied on** | Rented. Also should not be the final word anyway. |
| Project setup, connectors, schedules, permissions in the old app | **Set up again** | Rented/runtime configuration. Must be recreated in new app. |
| Any send/payment connector or DSoR integration | **Set up again** | Rented/external system wiring; rules stay owned. |
| Model behaviour/style | **May change** | Rented model/runtime. Contract and checks keep the role stable. |

## Checked "keep" items (all are repo files)

All "keep" items above are files in this Git repo/workspace (`copperleaf/`, `step-*/work/`, `NOTES.md`, skills, role contracts). Copperleaf owns them by keeping them in its own folder/repo.

## What Copperleaf would lose in practice

It would lose convenience/setup: the old chats, app-specific project settings, any vendor memory, and any scheduled-task wiring. It would **not** lose the policy, contracts, corrections, reports, or evidence if those are saved in owned files.

## What would have to be set up again

- New project/workspace and instructions.
- Reconnect approved files/sources.
- Recreate schedules/triggers.
- Recreate any read-only connectors (and keep no-send/no-payment unless explicitly approved).
- Re-test the worker against the contract/checks.

## What changes when Ben and Rosa (not only I) use the worker? (chapter 4.10)

- **Access/identity:** each person needs their own access; actions should be attributable (who asked, who approved). No shared "magic" login.
- **Authority stays by role/policy:** Ben can draft/check; Rosa approves holds/final notices/credits/refunds as policy 11 states. The worker must not treat "Ben said" as approval for Rosa-only actions.
- **Channels/shared workspace risk:** more people can see/change instructions/files (see Step 08). Need clear permissions and approval records.
- **SSoR becomes more important:** case files must show who did what and when, not just chat text.
- **DSoR/governance matters more:** before real actions exist, the door must check the person's authority and keep evidence.
- **Training/process:** Rosa/Ben need the same review rhythm (10-80-10) and must know the worker drafts only.

## One-page answer (for Amira)

If the AI company changes its product, Copperleaf loses the rented parts: the chat/app, model/runtime behaviour, and any setup inside that vendor (projects, schedules, connectors). Copperleaf keeps what it owns in its own files: the policy, contracts, corrections, reports, skills, approvals, and work records. So the real risk is not "losing the AI" — it is leaving rules and records trapped in vendor chats. Keep owned records in the repo/folder, and a vendor change becomes setup work, not memory loss.