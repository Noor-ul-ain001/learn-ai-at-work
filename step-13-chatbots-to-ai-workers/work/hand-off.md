# Step 13: Hand-off

## What I handed off

Brief 3: "List every open invoice that falls due from Monday 2 to Friday 6 November 2026, with customer, amount and due date, and the total" (source: `step-04-three-deliverables/work/claude/figures.csv`).

## How I handed it off

- **Route:** opencode free route (no Claude cloud project / no scheduled task / no Claude GitHub App).
- I gave the complete instruction as a standalone task (named file, date range, output file, "send nothing"). 
- **Simulated: not run unattended.** I did not run it as a cloud scheduled task because the free route has no cloud project. Instead I produced the result from the same complete instruction and saved it as `work/hand-off-result.md`.
- Cloud-run-only steps skipped: no push-for-cloud-start, no run branch, no branch review/merge.

## Where it ran

Locally in the opencode workspace (same machine/session context). Not on a borrowed cloud desk.

## How long it took

A few minutes (manual/simulated run).

## Result vs Brief 3

**Matched.** Both found the same two invoices:
- INV-4247 Bluebell Tea House, 2026-11-04, 50.50
- INV-4251 Corner Cup Coffee Co., 2026-11-06, 818.52
- Total 869.02

No differences. No message sent. Only the result file was created.
