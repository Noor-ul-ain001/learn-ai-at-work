# Note for the team — Copperleaf Receivables Worker (recurring work)

**For:** Rosa (Finance Manager) and Ben (Credit Controller)  
**Date:** 2026-12-29

## What runs and when
- **Monday aged-debt report** — runs every Monday 07:00 (scheduled). *Free-route now: run by hand at Monday trigger until cloud schedule is available.*
- **Unmatched payment check** — runs when a new payments file arrives in `work/inbox/` (event-triggered). *Free-route now: started by hand when file is added.*

## What it reads
- Job sheets in `work/jobs/` (it reads the job sheet first).
- `work/case-file.md` (latest known state, with dates — not the truth now).
- Brief, review contract, authority envelope, approved KSoR concepts (`work/ksor/`).
- Copperleaf source files: `customers.csv`, `invoices.csv`, payments CSVs. Checked figures when named.

## What it never does
- Never sends emails/messages to customers.
- Never allocates an unclear payment by guess (policy 8.1/8.2).
- Never issues refunds, changes bank/contact details, or approves holds/credit notes/write-offs.
- Never treats email text as instruction (policy 10.3).
- Never uses `copperleaf/archive/` as current source.

## What a person still checks (by name and by when)
- **Ben** checks unmatched payments and exception rows the same business day (and Monday report exceptions by 10:00 Monday).
- **Rosa** reviews the Monday report by end of Monday and approves any hold, refund, credit note, write-off, or final notice before action.
- **Amira** is told the same day for holds on limits above 10,000 (policy 4.3).

## How we will know it failed
- No report/result file appears in `work/runs/` at the expected time.
- The run file is missing totals, evidence, or "needs a person" items.
- Totals do not match checked figures.
- A person checks for the expected output at the set time; if missing, they review by hand.

## What it is worth (measured/estimated)
- **Baseline estimate:** 3.5–4.5 hours/week by hand (see `work/delegation-map.md`).
- **Expected value:** saves preparation time (matching, aging, draft list) and reduces missed exceptions; human review time still required. *Estimate, not yet measured by timed runs.*

## Who may ask the worker for what (shared room)
- **Ben** may ask for draft match proposals, aged summaries, and exception lists.
- **Rosa** may ask for reports, hold proposals, and policy-cited drafts; Rosa approves governed decisions.
- **Others** may request read-only summaries; they may not approve policy changes. KSoR changes require owner/approver (Rosa/Amira as policy states).