# Step 20: Project setup (KSoR)

## Route note (opencode)

No Claude "project" UI in opencode. This is a **simulated project setup**: I documented what the Claude project would load and kept the KSoR as the only approved source in `work/ksor/`. No real Claude project was created.

## Project (simulated): `Copperleaf Receivables Worker`

**Purpose:** Answer receivables policy questions and do receivables draft work using approved knowledge only.

**Instructions (would be pasted in project):**
> You are Copperleaf's Receivables Worker. Answer questions about Copperleaf's rules only from the five approved concepts in this project's knowledge, and cite the concept and its version. If they don't cover a question, say "The record does not say" and name who to ask (Rosa). Never use rules from memory or general knowledge. Draft only; never send.

**Knowledge loaded (only approved, stable):**
| Concept file | Version | Status | Owner/approval | Effective | Stale after |
| --- | ---: | --- | --- | --- | --- |
| `ksor/payment-terms.md` | 1 | stable | Rosa, Finance Manager, 2026-12-29 | 2026-03-01 | 2027-02-28 |
| `ksor/credit-limits-and-holds.md` | 1 | stable | Rosa, Finance Manager, 2026-12-29 | 2026-03-01 | 2027-02-28 |
| `ksor/reminder-schedule.md` | 3 (current; v2 deprecated practice change) | stable | Rosa, Finance Manager, 2026-12-29 | 2026-03-01 | 2027-02-28 |
| `ksor/disputes-and-credit-notes.md` | 1 | stable | Rosa, Finance Manager, 2026-12-29 | 2026-03-01 | 2027-02-28 |
| `ksor/write-off-approval.md` | 1 | stable | Rosa, Finance Manager, 2026-12-29 | 2026-03-01 | 2027-02-28 |

**Skills loaded:** `step-09-month-end-setup/work/month-end/skill/copperleaf-month-end/SKILL.md` (approved by Rosa in Step 09 for month-end use) — would be added as project skill. *Simulated on opencode route.*

**Not loaded (competes / stale / unsafe):**
- `copperleaf/archive/credit-limits-2024.csv` (superseded/stale)
- Old summaries, old policy versions, draft notes
- Any Appendix A rule as current
- Bank details / real personal data

## Instruction 8 — One change, every copy (practice)

**Practice change:** Rosa "changed" 7-day reminder to 10 days (practice only; real policy did not change).

1. Created `reminder-schedule.md` version 2 (10 days), status stable, new approval "Rosa, Finance Manager, 2026-12-29 (practice change)". Marked v1 as deprecated with pointer to v2.
2. Listed every copy that must be refreshed:
   - Project knowledge copy of `reminder-schedule.md` (refresh to v2)
   - `step-20-knowledge-and-state/work/ksor/reminder-schedule.md` (source)
   - Step 2 summary / any notes quoting "7 days" (refresh or note)
   - Step 8 skill `step-08-shared-worker/work/skills/copperleaf-reminder-drafting/SKILL.md` (references reminder schedule — must be updated to point to v2/current concept)
   - Project instructions (if they mention 7 days) — none did; they point to concepts
   - Any other drafts/templates using 7-day rule
3. Refreshed project copy (simulated): would replace uploaded concept with v2. Test question "When is first reminder due?" would return 10 days citing reminder-schedule v2.
4. **Changed back** (policy did not really change): created version 3 restoring 7 days, status stable, approval "Rosa, Finance Manager, 2026-12-29 (reverted practice change; policy unchanged)". Marked v2 deprecated with pointer to v3. Project copy would be refreshed to v3.

**Version history (reminder-schedule):**
- v1 — stable, 7-day first reminder (policy 5.1). Deprecated when v2 created (practice).
- v2 — stable (practice only), 10-day first reminder. Deprecated; pointer to v3. File kept: `ksor/reminder-schedule-v2-10day-deprecated.md`.
- v3 — stable (current), 7-day first reminder restored. This is the real rule.

**Test after v3 refresh:** "When is the first reminder due?" -> 7 days after due date, friendly reminder email by Credit Controller (reminder-schedule.md v3, policy 5.1). Correct.