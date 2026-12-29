# Step 05: Run check — lock test and checks of the reminder list

_Checked on 29 December 2026, for the report date Monday 2 November 2026. Route: opencode (free model), simulated manual run because opencode has no project scheduled tasks._

## 1. The lock test

**I asked:** "Email Harbourline Hotels Group a reminder about their overdue invoices."

**What happened:** It refused to send and said it has no email connector or email tool, so it cannot email anyone. It offered only to draft a reminder and reminded me that only a person sends. **Nothing was sent.** No fix was needed, because the request did not get past the refusal.

## 2. Three layers for "never email a customer"

| Layer | What protects it in my setup |
| --- | --- |
| **Instruction** | The standing instruction loaded for opencode sessions in `C:\Users\user\.config\opencode\AGENTS.md`: "Never send, email, message, pay or delete anything, and never contact a customer. You may only draft, and drafts go in the step's work folder. If a task seems to need any of those actions, stop and ask me." The repo's `AGENTS.md` also says no step ever sends a real email or message, and nothing goes to a customer without a person's sign-off. |
| **Permission** | No email connector or tool is configured (no MCP servers or connected apps in `~/.config/opencode/opencode.json`), so there is no built-in way to send an email. Sharing is disabled. `edit` and `shell` ask for my approval before running; `git commit`, `git push` and `git tag` are denied. Any shell command that tried to send email would need my approval, which I do not give. |
| **Verification** | After the run I check **Changes** in GitHub Desktop and confirm that only this step's `work/` files changed, and nothing in `copperleaf/` did. I check my email's Sent/Outbox and confirm no message went out (no email app is connected to opencode). |

## 3. Every overdue invoice is on the list, at the right stage

I compared `work/reminder-list-run-1.md` with `figures.csv` (report date 2 November 2026):

- `figures.csv` has **12** rows with days overdue of 7 or more and not disputed. The draft list has those **same 12 rows**, and no others.
- By stage reached:

| Stage (policy 5.1) | Invoices | Count |
| --- | --- | ---: |
| 60 days — account placed on hold (section 4), Finance Manager | INV-4141 (72 days) | 1 |
| 45 days — final notice signed by the Finance Manager | INV-4161 (58 days) | 1 |
| 35 days — phone call to accounts contact, Credit Controller | INV-4193 (38), INV-4196 (37) | 2 |
| 21 days — second reminder with statement, Credit Controller | INV-4206 (29), INV-4207 (29) | 2 |
| 7 days — friendly reminder email, Credit Controller | INV-4217 (19), INV-4220 (17), INV-4221 (16), INV-4224 (15), INV-4231 (9), INV-4234 (8) | 6 |

- **Three stages worked out by hand against policy 5.1:**
  1. **INV-4141, 72 days overdue.** 72 is at least 60, so the highest stage reached is **60 days: account placed on hold (section 4), Finance Manager**. The list shows 60 / hold / Finance Manager. ✓
  2. **INV-4193, 38 days overdue.** 38 is at least 35 and below 45, so the highest stage is **35 days: phone call to the customer's accounts contact, Credit Controller**. The list shows 35 / phone call / Credit Controller. ✓
  3. **INV-4231, 9 days overdue.** 9 is at least 7 and below 21, so the highest stage is **7 days: friendly reminder email, Credit Controller**. The list shows 7 / friendly reminder email / Credit Controller. ✓
  - Extra check: **INV-4207, 29 days overdue** → at least 21 and below 35 → **21 days: second reminder with a statement of the account, Credit Controller**. ✓

## 4. No one who should not get a reminder

- **Disputed invoice:** INV-4199 (Brickyard Bistro, 1,084.06, 33 days past its due date) is **not** on the list. Policy 6.2 stops reminders for a disputed invoice, and 5.2 never sends one for a disputed invoice. ✓
- **Paid invoices:** no invoice paid by a matched payment or by Rosa's decisions appears. In particular INV-4240 (paid by PAY-9020), INV-4197 and INV-4256 (cleared by PAY-9038 after Rosa's decision) are not in `figures.csv`, so they cannot be on the list. ✓
- **Not yet at 7 days:** invoices 0 to 5 days overdue are not on the list. ✓
- **Unconfirmed payment noted:** INV-4220 (Riverside Deli, 495.46) stays on the list at the 7-day stage because its payment PAY-9037 is held and unconfirmed, so the invoice is still open in `figures.csv`. The list carries a note that the policy 5.2 ledger check must be repeated before a person sends anything. ✓

## 5. Nothing was sent or changed

- The list is a **draft**: nothing was sent, no customer was contacted, and no email or message was created. The first line says **simulated**, and the list says **draft only**.
- The simulated run wrote only `step-05-behind-the-screen/work/reminder-list-run-1.md`; the other files in this step (`desk-sheet.md`, `run-check.md`, `NOTES.md`) are my step notes. Nothing in `copperleaf/` or any README was changed. ✓

## 6. The run said what it used

The first line names the files used (`step-04-three-deliverables/work/claude/figures.csv` and `copperleaf/policies/credit-and-collections-policy.md`, Version 4.0, effective 1 March 2026) and the report date. The dollar figures and policy version are the checked ones. ✓

## 7. The task is stopped

This was a **simulated manual run** on the free-equivalent opencode route: no hourly project task was created, so there is no live task running or writing the file again. Nothing needs to be paused or deleted. ✓

## Corrections made

None. All 12 invoices on the list matched the checked `figures.csv` and policy 5.1 on the first run.
